#!/usr/bin/env python3
"""Dead-UI scanner for single-file or multi-file HTML apps (heuristic; implements 'a button that does nothing is a defect').

Usage: dead_ui_scan.py <file.html> [more files]   (exit 1 if any HIGH finding)
Checks: onclick handlers calling undefined functions; getElementById/querySelector('#x') targets missing from the DOM;
<button>/<a> controls with no visible wiring; href="#"; placeholder/stub text (TODO, lorem, coming soon, alert stubs);
empty event handlers; inputs without labels.
An id counts as wired if it appears as a string literal in the scripts (e.g. getElementById("x") or $("x")), which can hide a button whose handler is never attached. Controls wired through event delegation or frameworks are reported as MEDIUM 'unverified', not as defects.
Confirm behaviour by actually operating the UI (Playwright or manual) before claiming it works.
"""
import re, sys
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.controls, self.inputs, self.labels_for, self.scripts = set(), [], [], set(), []
        self._in_script = False; self._buf = []; self.line_script_start = 0
        self.text_chunks = []; self._stack = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); ln = self.getpos()[0]
        if "id" in a: self.ids.add(a["id"])
        if tag == "script" and "src" not in a:
            self._in_script = True; self._buf = []; self.line_script_start = ln
        if tag in ("button", "a") or a.get("role") == "button" or "onclick" in a:
            self.controls.append((tag, a, ln))
        if tag in ("input", "select", "textarea") and a.get("type") not in ("hidden", "submit", "button"):
            self.inputs.append((tag, a, ln))
        if tag == "label" and "for" in a: self.labels_for.add(a["for"])
        self._stack.append(tag)
    def handle_endtag(self, tag):
        if tag == "script" and self._in_script:
            self._in_script = False; self.scripts.append(("".join(self._buf), self.line_script_start))
        if self._stack: self._stack.pop()
    def handle_data(self, d):
        if self._in_script: self._buf.append(d)
        else: self.text_chunks.append((d, self.getpos()[0]))

def scan(path):
    src = open(path, encoding="utf-8", errors="replace").read()
    p = P(); p.feed(src)
    js = "\n".join(s for s, _ in p.scripts)
    out = []
    defined = set(re.findall(r"function\s+([A-Za-z_$][\w$]*)", js)) | set(re.findall(r"(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:function|\([^)]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>)", js)) | set(re.findall(r"window\.([A-Za-z_$][\w$]*)\s*=", js))
    wired_ids = set(re.findall(r"getElementById\(\s*['\"]([^'\"]+)['\"]\s*\)", js)) | set(re.findall(r"querySelector(?:All)?\(\s*['\"]#([\w-]+)", js))
    wired_ids |= set(re.findall(r"""[\(\[,]\s*['\"]#?([A-Za-z][\w-]*)['\"]\s*[\)\],]""", js))   # id passed as a string literal to any helper, e.g. $("save")
    uses_dataset = bool(re.search(r"\.dataset\b|getAttribute\(\s*['\"]data-|\[data-", js))
    has_delegation = bool(re.search(r"addEventListener\(\s*['\"]click['\"]", js)) and bool(re.search(r"\.closest\(|\.matches\(|dataset|event\.target|e\.target", js))
    for tag, a, ln in p.controls:
        label = (a.get("id") or a.get("class") or tag)
        oc = a.get("onclick", "")
        if oc:
            for fn in re.findall(r"([A-Za-z_$][\w$.]*)\s*\(", oc):
                base = fn.split(".")[0]
                if base not in defined and base not in {"if","return","alert","confirm","prompt","window","document","this","event","console","history","location","setTimeout","parseInt","Number","String"}:
                    out.append(("HIGH", ln, f"onclick calls '{fn}()' which is not defined in page scripts ({label})"))
            if re.fullmatch(r"\s*(?:return\s+false\s*;?|;|)\s*", oc): out.append(("HIGH", ln, f"empty onclick handler ({label})"))
        elif tag == "a" and a.get("href", "#") in ("#", "", "javascript:void(0)", "javascript:;") and "role" not in a and not (a.get("id") in wired_ids):
            out.append(("MEDIUM", ln, f"link with href='{a.get('href','#')}' and no obvious handler ({label})"))
        elif tag == "button" and a.get("type") != "submit" and "disabled" not in a:
            idv = a.get("id")
            if idv and idv in wired_ids: continue
            if not idv and has_delegation: out.append(("MEDIUM", ln, f"button '{label}' has no id/onclick; page uses event delegation: unverified, operate it to confirm")); continue
            if "data-action" in a or any(k.startswith(("@", "v-", ":", "x-", "hx-")) for k in a): continue
            if uses_dataset and any(k.startswith("data-") for k in a) and re.search(r"addEventListener\(\s*['\"]click|onclick\s*=", js): continue
            out.append(("HIGH", ln, f"button '{label}' has no onclick, no id wired in scripts, and no data-action/framework binding"))
    for m in re.finditer(r"getElementById\(\s*['\"]([^'\"]+)['\"]\s*\)", js):
        if m.group(1) not in p.ids and not re.search(r"createElement|innerHTML|insertAdjacent|template", js):
            out.append(("HIGH", 0, f"getElementById('{m.group(1)}') target does not exist in the HTML (null dereference risk)"))
    for tag, a, ln in p.inputs:
        if not (a.get("id") in p.labels_for or a.get("aria-label") or a.get("aria-labelledby") or a.get("title")):
            out.append(("MEDIUM", ln, f"<{tag}> without an associated label/aria-label ({a.get('id') or a.get('name') or a.get('type','')})"))
    for pat, sev, msg in [(r"\bTODO\b|\bFIXME\b", "MEDIUM", "TODO/FIXME left in shipped file"), (r"lorem ipsum", "HIGH", "lorem ipsum placeholder text"),
                          (r"coming soon|به‌زودی|بزودی|در حال توسعه", "MEDIUM", "'coming soon' stub (label as non-functional or remove)"),
                          (r"alert\(\s*['\"][^'\"]*(?:todo|not implemented|coming soon|test)[^'\"]*['\"]", "HIGH", "alert() stub in handler"),
                          (r"=>\s*\{\s*\}|function\s*\([^)]*\)\s*\{\s*\}", "MEDIUM", "empty function body in scripts")]:
        for i, line in enumerate(src.splitlines(), 1):
            if re.search(pat, line, re.I): out.append((sev, i, msg + "  :: " + line.strip()[:80]))
    return out

def main(argv):
    if not argv: print(__doc__); return 2
    high = 0
    for f in argv:
        for sev, ln, msg in sorted(scan(f), key=lambda x: ({"HIGH":0,"MEDIUM":1}.get(x[0],2), x[1])):
            high += sev == "HIGH"; print(f"{sev:<6} {f}:{ln}: {msg}")
    print(f"\n{high} HIGH finding(s). Heuristic scan; it does not replace operating the UI.")
    return 1 if high else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
