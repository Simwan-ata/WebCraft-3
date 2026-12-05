#!/usr/bin/env python3
"""Build assets/starter-dashboard-fa.html by inlining assets/persian-utils.js and assets/tokens-rtl-starter.css into the .src.html.
Usage: build_starter.py            (writes the built file; deterministic)
The built file is fully self-contained (no external hosts). The @font-face url() to a font file is reduced to local() sources;
to ship a font, embed a subset WOFF2 as a base64 data: URI in that @font-face (see domains/delivery-offline.md).
"""
import os, re
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
src = open(os.path.join(A, "starter-dashboard-fa.src.html"), encoding="utf-8").read()
css = open(os.path.join(A, "tokens-rtl-starter.css"), encoding="utf-8").read()
js = open(os.path.join(A, "persian-utils.js"), encoding="utf-8").read()
css = re.sub(r'src:\s*local\("Vazirmatn"\),\s*url\([^)]*\)\s*format\("woff2"\);', 'src: local("Vazirmatn"), local("Vazir"), local("Tahoma"); /* embed a base64 WOFF2 subset here to ship a font */', css)
assert "@@TOKENS@@" in src and "@@UTILS@@" in src
out = src.replace("/*@@TOKENS@@*/", css).replace("/*@@UTILS@@*/", js.replace("</script", "<\\/script"))
open(os.path.join(A, "starter-dashboard-fa.html"), "w", encoding="utf-8").write(out)
print(f"built starter-dashboard-fa.html ({len(out.encode())} bytes)")
