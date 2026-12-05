#!/usr/bin/env python3
"""Structural validator for this skill package.

Usage: package_check.py [skill_dir]   (default: parent of this script)
Checks: SKILL.md frontmatter (name/description), SKILL.md size, every relative path mentioned in backticks resolves,
every .md/.py/.css/.js file is reachable from SKILL.md (by path, or by a directory such as `archetypes/` named in routing) or from another reachable file,
no stray state or dev files, and flags thin (<1.8 KB) modules. Exit 1 on any ERROR. Structural only: it does NOT test behaviour.
"""
import os, re, sys

def main(argv):
    root = os.path.abspath(argv[0]) if argv else os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    errors, warns = [], []
    skill = os.path.join(root, "SKILL.md")
    if not os.path.isfile(skill): print("ERROR: SKILL.md missing"); return 1
    s = open(skill, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", s, re.S)
    if not m: errors.append("SKILL.md: no YAML frontmatter")
    else:
        fm = m.group(1)
        if not re.search(r"^name:\s*\S+", fm, re.M): errors.append("frontmatter: name missing")
        d = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not d: errors.append("frontmatter: description missing")
        elif len(d.group(1)) > 1024: warns.append(f"description is {len(d.group(1))} chars (>1024 may be truncated by some runtimes)")
    n = len(s.encode()); lines = s.count("\n")
    if lines > 500: errors.append(f"SKILL.md is {lines} lines (>500)")
    if n > 12000: warns.append(f"SKILL.md is {n} bytes; consider moving detail into modules")
    files = []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in {".git", "__pycache__"}]
        for f in fn: files.append(os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/"))
    fileset = set(files)
    refs = {}
    pat = re.compile(r"`([A-Za-z0-9_./-]+\.(?:md|py|css|js|json|html))`")
    for f in files:
        if f.endswith((".md",)):
            txt = open(os.path.join(root, f), encoding="utf-8").read()
            for r in pat.findall(txt):
                refs.setdefault(f, set()).add(r)
    for f, rs in refs.items():
        for r in rs:
            if f == "CHANGELOG.md": continue
            cands = {r, os.path.normpath(os.path.join(os.path.dirname(f), r)).replace(os.sep, "/")}
            base_hits = [x for x in fileset if os.path.basename(x) == os.path.basename(r)] if "/" not in r else []
            if not (cands & fileset) and len(base_hits) != 1: errors.append(f"{f}: references missing path `{r}`")
    reach, todo = {"SKILL.md"}, ["SKILL.md"]
    while todo:
        cur = todo.pop()
        for r in refs.get(cur, ()):
            for c in (r, os.path.normpath(os.path.join(os.path.dirname(cur), r)).replace(os.sep, "/")):
                if c in fileset and c not in reach: reach.add(c); todo.append(c)
    dir_refs = set(re.findall(r"`([a-z]+/)(?:\*\.md)?`", s))
    for f in fileset:
        if any(f.startswith(d) for d in dir_refs): reach.add(f)
    for f in sorted(fileset - reach):
        if f.endswith((".md", ".py", ".css", ".js", ".html")) and f not in ("README.md", "CHANGELOG.md") :
            warns.append(f"orphan (not reachable from SKILL.md): {f}")
    for bad in ("ASES-STATE.md", "CHANGELOG.md", "README.md"):
        if bad in fileset: errors.append(f"dev/project file shipped inside the skill: {bad} (keep it in the dev package)")
    if any(f.startswith("evaluation/") for f in fileset): pass  # evaluation/ is intentionally kept for skill self-tests
    for f, rs in refs.items():
        for r in rs:
            if r.startswith("dev/"): errors.append(f"{f}: references dev-only path `{r}`")
    for f in sorted(fileset):
        if f.startswith(("domains/", "archetypes/", "workflows/")) and f.endswith(".md") and os.path.getsize(os.path.join(root, f)) < 1800:
            warns.append(f"thin module ({os.path.getsize(os.path.join(root, f))} bytes): {f} - a module should add knowledge the model does not already have")
    for e in errors: print("ERROR:", e)
    for w in warns: print("WARN: ", w)
    print(f"\n{len(files)} files, SKILL.md {n} bytes / {lines} lines, {len(errors)} error(s), {len(warns)} warning(s).")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
