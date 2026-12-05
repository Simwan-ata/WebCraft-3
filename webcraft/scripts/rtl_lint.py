#!/usr/bin/env python3
"""RTL / Persian lint for HTML, CSS, JSX/TSX/Vue/Svelte sources (heuristic, regex-based).

Usage: rtl_lint.py <file-or-dir> [...]   (exit 1 if any ERROR-level finding)
Finds: physical CSS/Tailwind properties that break RTL, missing lang/dir, letter-spacing on text
(breaks Arabic-script joining), fixed-direction icons, font stacks without an Arabic-script font.
It cannot prove RTL correctness; it finds the common, mechanical defects. Always add a visual RTL test.
"""
import os, re, sys

EXT = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next"}

CSS_PHYSICAL = re.compile(
    r"(?<![\w-])(margin-left|margin-right|padding-left|padding-right|border-left|border-right|"
    r"border-top-left-radius|border-top-right-radius|border-bottom-left-radius|border-bottom-right-radius|"
    r"float\s*:\s*(?:left|right)|clear\s*:\s*(?:left|right)|text-align\s*:\s*(?:left|right)|"
    r"(?:^|[;{\s])(?:left|right)\s*:\s*[-\d.]+)", re.I)
TW_PHYSICAL = re.compile(r"(?<![\w-])(?:-?)(?:ml|mr|pl|pr|left|right|text-left|text-right|rounded-[lr]|rounded-t[lr]|rounded-b[lr]|border-[lr]|float-(?:left|right))(?:-[\w./\[\]]+)?(?=[\s\"'`}])")
LETTER = re.compile(r"letter-spacing\s*:(?!\s*(?:0(?:px|em|rem)?(?![\w.])|normal\b|inherit\b|initial\b|unset\b))\s*[^;}\n]+", re.I)
TW_TRACK = re.compile(r"(?<![\w-])tracking-(?!normal\b)[\w\[\].-]+")
ARROW = re.compile(r"(?:arrow-?(?:left|right)|chevron-?(?:left|right)|caret-?(?:left|right)|[\u2190\u2192\u2039\u203a])", re.I)
ARABIC_FONTS = re.compile(r"vazir|estedad|sahel|shabnam|samim|iransans|yekan|noto\s*(?:sans|naskh|kufi)\s*arabic|tahoma|ibm plex sans arabic|cairo|harmattan|lalezar", re.I)

def lines_of(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read().splitlines()

def lint_file(path):
    out = []
    lines = lines_of(path)
    text = "\n".join(lines)
    ext = os.path.splitext(path)[1].lower()
    if ext in {".html", ".htm"}:
        m = re.search(r"<html\b[^>]*>", text, re.I)
        if m:
            tag = m.group(0)
            if not re.search(r"\blang\s*=", tag, re.I): out.append(("ERROR", 1, "<html> has no lang attribute"))
            if not re.search(r"\bdir\s*=", tag, re.I): out.append(("ERROR", 1, "<html> has no dir attribute (rtl/ltr/auto)"))
    has_ar_font = bool(ARABIC_FONTS.search(text))
    if re.search(r"font-family\s*:", text, re.I) and not has_ar_font:
        out.append(("WARN", 1, "font-family declared but no Arabic-script font in any stack (Persian will fall back to an arbitrary system font)"))
    for i, line in enumerate(lines, 1):
        if re.search(r"/\*.*rtl-ok.*\*/|//\s*rtl-ok", line): continue
        if ext in {".css", ".scss", ".html", ".htm", ".vue", ".svelte"} or "style" in line:
            if CSS_PHYSICAL.search(line): out.append(("ERROR", i, "physical property; use logical (margin-inline-*, padding-inline-*, inset-inline-*, text-align:start/end, float:inline-*)  :: " + line.strip()[:90]))
        if LETTER.search(line): out.append(("ERROR", i, "non-zero letter-spacing breaks Arabic-script letter joining  :: " + line.strip()[:90]))
        if TW_TRACK.search(line): out.append(("ERROR", i, "Tailwind tracking-* breaks Arabic-script joining  :: " + line.strip()[:90]))
        if ext in {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".js", ".ts"} and re.search(r"class(?:Name)?\s*=|`|\"[^\"]*\"", line):
            m = TW_PHYSICAL.search(line)
            if m and re.search(r"class(?:Name)?\s*=", line): out.append(("WARN", i, f"Tailwind physical utility '{m.group(0).strip()}'; prefer ms-/me-/ps-/pe-/start-/end-/text-start/rounded-s-/rounded-e-"))
        if ARROW.search(line) and re.search(r"icon|svg|<i |class=|›|‹|→|←", line, re.I) and "rtl" not in line.lower() and "scale-x" not in line and "scaleX" not in line:
            out.append(("INFO", i, "directional icon/arrow: confirm it mirrors in RTL (use :dir(rtl){transform:scaleX(-1)})  :: " + line.strip()[:80]))
    return out

def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        else:
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for fn in files:
                    if os.path.splitext(fn)[1].lower() in EXT:
                        yield os.path.join(root, fn)

def main(argv):
    if not argv:
        print(__doc__); return 2
    errors = 0
    for path in walk(argv):
        for sev, line, msg in lint_file(path):
            errors += sev == "ERROR"
            print(f"{sev:<5} {path}:{line}: {msg}")
    print(f"\n{errors} error-level finding(s). Heuristic scan; add '/* rtl-ok */' on a line to waive it.")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
