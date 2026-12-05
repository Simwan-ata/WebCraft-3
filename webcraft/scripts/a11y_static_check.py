#!/usr/bin/env python3
"""Static accessibility checks for HTML (WCAG 2.2 oriented; heuristic).

Usage: a11y_static_check.py <file.html> [...]   (exit 1 if any HIGH finding)
Checks: html lang, title, viewport zoom lock, img alt, control accessible names, heading structure, form labels,
tabindex>0, duplicate ids, aria-hidden on focusable, iframe title, autoplay media, table headers, empty links.
It finds mechanical issues only. It cannot judge contrast (use contrast_check.py), focus order, reading order,
keyboard operability or screen-reader output. Do not claim WCAG compliance from a clean run.
"""
import re, sys
from html.parser import HTMLParser

FOCUSABLE = {"a", "button", "input", "select", "textarea", "summary"}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.f = []; self.ids = {}; self.headings = []; self.labels_for = set(); self.stack = []
        self.lang = None; self.title = False; self.viewport = None; self.cur = None; self.has_th = False; self.tables = []
        self.labelled_by_wrap = 0; self.inputs = []; self.in_title = False
    def add(self, sev, ln, msg): self.f.append((sev, ln, msg))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); ln = self.getpos()[0]
        if tag == "html": self.lang = a.get("lang")
        if tag == "title": self.in_title = True; self.title = False
        if tag == "meta" and a.get("name", "").lower() == "viewport": self.viewport = a.get("content", "")
        if "id" in a:
            if a["id"] in self.ids: self.add("HIGH", ln, f"duplicate id '{a['id']}' (first at line {self.ids[a['id']]})")
            else: self.ids[a["id"]] = ln
        if tag == "img" and "alt" not in a and a.get("role") not in ("presentation", "none"): self.add("HIGH", ln, "<img> without alt (use alt='' if decorative)")
        if tag == "svg" and not (a.get("aria-label") or a.get("aria-labelledby") or a.get("aria-hidden") == "true" or a.get("role") in ("presentation", "none", "img")):
            self.add("INFO", ln, "<svg> without role/aria-label: hide with aria-hidden or label it if it conveys meaning")
        if re.fullmatch(r"h[1-6]", tag): self.headings.append((int(tag[1]), ln))
        if tag == "label" and "for" in a: self.labels_for.add(a["for"])
        if tag == "label": self.labelled_by_wrap += 1
        if tag == "table": self.tables.append([ln, False])
        if tag == "th" and self.tables: self.tables[-1][1] = True
        if tag == "iframe" and not (a.get("title") or a.get("aria-label")): self.add("HIGH", ln, "<iframe> without title")
        if tag in ("video", "audio") and "autoplay" in a and "muted" not in a: self.add("HIGH", ln, f"<{tag}> autoplays with sound (WCAG 1.4.2)")
        ti = a.get("tabindex")
        if ti and ti.lstrip("-").isdigit() and int(ti) > 0: self.add("MEDIUM", ln, f"tabindex={ti} (>0) disrupts focus order")
        if a.get("aria-hidden") == "true" and (tag in FOCUSABLE or (ti is not None and ti != "-1")): self.add("HIGH", ln, f"aria-hidden on focusable <{tag}>")
        if tag in ("input", "select", "textarea") and a.get("type") not in ("hidden", "submit", "button", "reset", "image"):
            self.inputs.append((tag, a, ln))
        if tag in ("a", "button") or a.get("role") == "button":
            self.cur = {"tag": tag, "a": a, "ln": ln, "text": ""}
            if tag == "a" and "href" not in a and a.get("role") != "button": self.cur = None
        if tag == "img" and self.cur is not None and a.get("alt"): self.cur["text"] += a["alt"]
        self.stack.append(tag)
    def handle_data(self, d):
        if self.in_title and d.strip(): self.title = True
        if self.cur is not None: self.cur["text"] += d.strip()
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if self.cur is not None and self.cur["tag"] == tag:
            c = self.cur; a = c["a"]
            if not (c["text"] or a.get("aria-label") or a.get("aria-labelledby") or a.get("title")):
                self.add("HIGH", c["ln"], f"<{tag}> has no accessible name (text, aria-label, aria-labelledby or title)")
            self.cur = None
        if self.stack: self.stack.pop()

def check(path):
    src = open(path, encoding="utf-8", errors="replace").read()
    p = P(); p.feed(src)
    if re.search(r"<html\b", src, re.I):
        if not p.lang: p.add("HIGH", 1, "<html> has no lang attribute (WCAG 3.1.1)")
        if not p.title: p.add("HIGH", 1, "document has no non-empty <title> (WCAG 2.4.2)")
        if p.viewport is None: p.add("MEDIUM", 1, "no viewport meta tag (reflow on mobile)")
        elif re.search(r"user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*(1|1\.0)\b", p.viewport, re.I): p.add("HIGH", 1, "viewport blocks zoom (WCAG 1.4.4)")
    hs = p.headings
    if hs:
        if sum(1 for h, _ in hs if h == 1) == 0: p.add("MEDIUM", hs[0][1], "no <h1> on the page")
        if sum(1 for h, _ in hs if h == 1) > 1: p.add("MEDIUM", [l for h, l in hs if h == 1][1], "more than one <h1>")
        prev = hs[0][0]
        for h, ln in hs[1:]:
            if h > prev + 1: p.add("MEDIUM", ln, f"heading level jumps from h{prev} to h{h}")
            prev = h
    for tag, a, ln in p.inputs:
        if not (a.get("id") in p.labels_for or a.get("aria-label") or a.get("aria-labelledby") or a.get("title") or p.labelled_by_wrap):
            p.add("HIGH", ln, f"<{tag}> has no label (label[for], aria-label or aria-labelledby)")
        elif not (a.get("id") in p.labels_for or a.get("aria-label") or a.get("aria-labelledby") or a.get("title")):
            p.add("INFO", ln, f"<{tag}> may rely on a wrapping <label>; confirm each control has one")
    for ln, has_th in p.tables:
        if not has_th: p.add("MEDIUM", ln, "<table> without <th> header cells (layout table? use role='presentation')")
    return sorted(p.f, key=lambda x: ({"HIGH": 0, "MEDIUM": 1}.get(x[0], 2), x[1]))

def main(argv):
    if not argv: print(__doc__); return 2
    high = 0
    for f in argv:
        for sev, ln, msg in check(f):
            high += sev == "HIGH"; print(f"{sev:<6} {f}:{ln}: {msg}")
    print(f"\n{high} HIGH finding(s). Static checks only; not a WCAG conformance claim.")
    return 1 if high else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
