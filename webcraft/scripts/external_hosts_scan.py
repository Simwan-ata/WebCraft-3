#!/usr/bin/env python3
"""External-host scanner: lists every host a page/app can contact or load from (static source scan).

Usage: external_hosts_scan.py <file-or-dir> [...]   (exit 1 if any HIGH finding)
HIGH   = script / stylesheet / font / import / fetch / XHR / iframe loaded from another host (breaks offline & restricted networks).
MEDIUM = image/media/preload from another host, or a known CDN/analytics/font host anywhere.
INFO   = plain navigation links (<a href>), which only matter when clicked. XML namespaces (w3.org) are ignored.
Static scan only: it cannot see hosts built at runtime from variables. Confirm with the browser network panel when possible.
"""
import os, re, sys
from urllib.parse import urlparse

EXT = {".html", ".htm", ".css", ".scss", ".js", ".mjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".json"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", "fixtures"}
IGNORE_HOSTS = {"www.w3.org", "w3.org", "schemas.openxmlformats.org", "purl.org", "localhost", "127.0.0.1", "example.com", "www.example.com"}
KNOWN = re.compile(r"(googleapis|gstatic|googletagmanager|google-analytics|cdnjs|jsdelivr|unpkg|esm\.sh|skypack|fontawesome|bootstrapcdn|cloudflare|"
                   r"typekit|use\.fontawesome|fbcdn|facebook\.net|hotjar|clarity\.ms|sentry|intercom|crisp|tawk|recaptcha|youtube|vimeo)", re.I)
URL = re.compile(r"""(?P<u>(?:https?:)?//[A-Za-z0-9][A-Za-z0-9.\-]*\.[A-Za-z]{2,}(?::\d+)?[^\s"'`)<>\\]*)""")

def kind_of(line, start):
    ctx = line[max(0, start - 90):start].lower()
    if re.search(r"<script[^>]*\bsrc\s*=\s*[\"']?$", ctx) or re.search(r"import\s*(?:\(|.*from\s*)[\"']?$", ctx) or "importscripts" in ctx: return "script", "HIGH"
    if re.search(r"<link[^>]*\bhref\s*=\s*[\"']?$", ctx):
        return ("preload", "MEDIUM") if re.search(r"rel\s*=\s*[\"']?(?:preload|prefetch|preconnect|dns-prefetch)", ctx) else ("stylesheet/link", "HIGH")
    if "@import" in ctx: return "css @import", "HIGH"
    if re.search(r"url\(\s*[\"']?$", ctx): return ("font/asset url()", "HIGH") if re.search(r"font|woff|ttf", line, re.I) else ("css url()", "MEDIUM")
    if re.search(r"(fetch|axios\.\w+|xhr\.open|\.open)\s*\(\s*(?:[\"'](?:get|post|put|delete)[\"']\s*,\s*)?[\"'`]?$", ctx): return "network request", "HIGH"
    if re.search(r"<iframe[^>]*\bsrc\s*=\s*[\"']?$", ctx): return "iframe", "HIGH"
    if re.search(r"<(?:img|source|video|audio|track|image)[^>]*\b(?:src|srcset|poster|href)\s*=\s*[\"']?$", ctx): return "media", "MEDIUM"
    if re.search(r"<a[^>]*\bhref\s*=\s*[\"']?$", ctx): return "navigation link", "INFO"
    return "reference", "INFO"

def scan_file(path):
    out = []
    for i, line in enumerate(open(path, encoding="utf-8", errors="replace"), 1):
        for m in URL.finditer(line):
            u = m.group("u"); host = urlparse(u if not u.startswith("//") else "https:" + u).hostname or ""
            if not host or host in IGNORE_HOSTS: continue
            kind, sev = kind_of(line, m.start("u"))
            if sev == "INFO" and KNOWN.search(host): sev = "MEDIUM"
            out.append((sev, i, host, kind, u[:80]))
    return out

def walk(paths):
    for p in paths:
        if os.path.isfile(p): yield p
        else:
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP]
                for f in files:
                    if os.path.splitext(f)[1].lower() in EXT: yield os.path.join(root, f)

def main(argv):
    if not argv: print(__doc__); return 2
    high, hosts = 0, {}
    for f in walk(argv):
        for sev, ln, host, kind, u in scan_file(f):
            high += sev == "HIGH"; hosts.setdefault(host, set()).add(kind)
            print(f"{sev:<6} {f}:{ln}: {kind} from external host {host} :: {u}")
    print("\nExternal hosts referenced: " + (", ".join(f"{h} ({'/'.join(sorted(k))})" for h, k in sorted(hosts.items())) or "none"))
    print(f"{high} HIGH finding(s). Static scan; runtime-built URLs are invisible to it.")
    return 1 if high else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
