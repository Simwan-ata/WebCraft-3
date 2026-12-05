#!/usr/bin/env python3
"""WCAG 2.x contrast checker (deterministic; no dependencies).

Usage:
  contrast_check.py "#1a1a1a" "#ffffff"
  contrast_check.py --pairs pairs.json      # [{"name":"body","fg":"#111","bg":"#fff","kind":"text|large|ui"}]
Exit code 1 if any pair fails AA for its kind.
Thresholds (WCAG 2.2 AA): text 4.5, large text 3.0, UI components/graphics 3.0.
Only opaque colours are supported; resolve alpha against the real background first.
"""
import json, re, sys

def parse(c: str):
    c = c.strip().lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", c):
        raise ValueError(f"unsupported colour: {c!r} (use #rgb or #rrggbb)")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))

def lin(v):
    v /= 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

def lum(rgb):
    r, g, b = (lin(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def ratio(fg, bg):
    a, b = lum(parse(fg)), lum(parse(bg))
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)

NEED = {"text": 4.5, "large": 3.0, "ui": 3.0}

def check(fg, bg, kind="text"):
    r = ratio(fg, bg)
    return r, r >= NEED[kind], r >= (7.0 if kind == "text" else 4.5)

def main(argv):
    if len(argv) >= 2 and argv[0] == "--pairs":
        pairs = json.load(open(argv[1], encoding="utf-8"))
    elif len(argv) == 2:
        pairs = [{"name": "pair", "fg": argv[0], "bg": argv[1], "kind": "text"}]
    else:
        print(__doc__); return 2
    failed = 0
    for p in pairs:
        kind = p.get("kind", "text")
        r, aa, aaa = check(p["fg"], p["bg"], kind)
        failed += not aa
        print(f"{'PASS' if aa else 'FAIL'}  {p.get('name','pair'):<22} {p['fg']} on {p['bg']}  "
              f"{r:5.2f}:1  need {NEED[kind]}:1 ({kind})  AAA={'yes' if aaa else 'no'}")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
