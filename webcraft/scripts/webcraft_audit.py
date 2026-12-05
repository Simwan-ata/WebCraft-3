#!/usr/bin/env python3
"""One-command audit: runs every applicable scanner and writes a Quality Report (templates/quality-report.md shape).

Usage: webcraft_audit.py <html-file-or-project-dir> [--out report.md] [--no-operate] [--pairs pairs.json]
Runs (when available): rtl_lint, a11y_static_check, dead_ui_scan, external_hosts_scan, contrast_check (if --pairs),
operate_ui.js (if node + jsdom are installed). Findings carry evidence (tool, file:line) and the report always lists
tests NOT executed and limitations, so a clean report is never mistaken for full verification.
Exit 1 if any High finding.
"""
import argparse, datetime, os, platform, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LINE = re.compile(r"^(ERROR|HIGH|WARN|MEDIUM|INFO)\s+(\S+?):(\d+):\s*(.*)$")
SEV = {"ERROR": "High", "HIGH": "High", "WARN": "Medium", "MEDIUM": "Medium", "INFO": "Low"}

def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return 99, str(e)

def html_files(target):
    if os.path.isfile(target): return [target]
    out = []
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build", "fixtures"}]
        out += [os.path.join(root, f) for f in files if f.lower().endswith((".html", ".htm"))]
    return sorted(out)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("target"); ap.add_argument("--out", default="quality-report.md")
    ap.add_argument("--no-operate", action="store_true"); ap.add_argument("--pairs")
    a = ap.parse_args()
    if not os.path.exists(a.target): print("target not found"); return 2
    htmls = html_files(a.target)
    tools = [("rtl_lint.py", "RTL / Persian lint", [sys.executable, f"{HERE}/rtl_lint.py", a.target]),
             ("a11y_static_check.py", "Static accessibility", [sys.executable, f"{HERE}/a11y_static_check.py"] + htmls),
             ("dead_ui_scan.py", "Dead-UI scan", [sys.executable, f"{HERE}/dead_ui_scan.py"] + htmls),
             ("external_hosts_scan.py", "External hosts", [sys.executable, f"{HERE}/external_hosts_scan.py", a.target])]
    if a.pairs: tools.append(("contrast_check.py", "Contrast pairs", [sys.executable, f"{HERE}/contrast_check.py", "--pairs", a.pairs]))
    executed, skipped, findings, evidence = [], [], [], []
    if not htmls: skipped.append("a11y/dead-UI/operate: no HTML files found in target")
    for script, title, cmd in tools:
        if script in ("a11y_static_check.py", "dead_ui_scan.py") and not htmls: continue
        rc, out = run(cmd); executed.append(f"{title} (`scripts/{script}`) - exit {rc}")
        for ln in out.splitlines():
            m = LINE.match(ln.strip())
            if m: findings.append((SEV[m.group(1)], title, m.group(2), m.group(3), m.group(4)))
            elif script == "contrast_check.py" and ln.startswith("FAIL"): findings.append(("High", title, a.pairs, "0", ln[5:].strip()))
        evidence.append(f"{title}: {len([f for f in findings if f[1] == title])} finding(s)")
    operated = False
    if not a.no_operate and htmls and shutil.which("node"):
        for h in htmls:
            rc, out = run(["node", f"{HERE}/operate_ui.js", h])
            if rc == 3: skipped.append("operate_ui.js: jsdom not installed (npm i jsdom)"); break
            operated = True
            for ln in out.splitlines():
                m = LINE.match(ln.strip())
                if m: findings.append((SEV[m.group(1)], "Operated UI (jsdom)", m.group(2), m.group(3), m.group(4)))
        if operated: executed.append("Headless operate-every-control smoke test (`scripts/operate_ui.js`, jsdom)")
    elif a.no_operate: skipped.append("operate_ui.js: disabled by --no-operate")
    else: skipped.append("operate_ui.js: node not available or no HTML")
    seen, uniq = set(), []
    for f in findings:
        if f not in seen: seen.add(f); uniq.append(f)
    order = {"High": 0, "Medium": 1, "Low": 2}; uniq.sort(key=lambda f: (order[f[0]], f[1], f[2], f[3]))
    by = {k: [f for f in uniq if f[0] == k] for k in order}
    L = ["# Quality Report (automated static + smoke audit)", "",
         f"- **Scope:** `{a.target}` ({len(htmls)} HTML file(s))",
         f"- **Environment:** Python {platform.python_version()}, {platform.system()}, {datetime.date.today().isoformat()}; WebCraft scripts v3.4",
         "- **Evidence:** tool output below (tool, file:line). Heuristic tools: absence of a finding is not proof of absence of a defect.", "",
         "## Summary", f"{len(by['High'])} High, {len(by['Medium'])} Medium, {len(by['Low'])} Low finding(s).", ""]
    for k in ("High", "Medium", "Low"):
        L.append(f"## {k} Findings")
        if not by[k]: L.append("_None detected by the executed tools._")
        for i, (_, tool, path, ln, msg) in enumerate(by[k], 1):
            L.append(f"- **{k[0]}{i}** [{tool}] `{path}:{ln}` - {msg}")
        L.append("")
    L += ["## Tests Executed"] + [f"- {x}" for x in executed] + [""]
    nex = ["Real-browser rendering and visual regression", "Keyboard-only walkthrough and focus order", "Screen-reader test (name reader + browser)",
           "Colour contrast of the real palette (unless --pairs was supplied)", "Performance (Lighthouse/field data) and throttled-network load",
           "Security review beyond XSS-probe heuristics (authN/authZ, server, dependencies)", "Calculation reconciliation against source data",
           "Behaviour on the target network / hosting", "Persian rendering of exports (Excel, PDF) in real applications"]
    if not operated: nex.insert(0, "Operating the UI (jsdom smoke test did not run)")
    L += ["## Tests Not Executed"] + [f"- {x}" for x in nex + skipped] + [""]
    L += ["## Limitations", "Regex/HTML-parser heuristics; no layout engine; jsdom is not a browser; findings need human triage. Severity mapping: tool ERROR/HIGH = High, WARN/MEDIUM = Medium, INFO = Low.", "",
          "## Recommendations", "Fix High findings first, re-run, then complete the not-executed list before claiming quality or compliance."]
    open(a.out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"wrote {a.out}: {len(by['High'])} High / {len(by['Medium'])} Medium / {len(by['Low'])} Low")
    return 1 if by["High"] else 0

if __name__ == "__main__":
    sys.exit(main())
