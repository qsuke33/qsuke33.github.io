#!/usr/bin/env python3
"""組んだサイト（_site など）の中のリンク・画像・目印（#）が切れていないか調べる。使い方： python3 scripts/check_links.py <組んだフォルダ>"""
import html, os, re, sys, urllib.parse
root = sys.argv[1]; pages = {}
for d, _, fs in os.walk(root):
    for f in fs:
        if f.endswith(".html"):
            p = os.path.join(d, f); pages["/" + os.path.relpath(p, root).replace("index.html", "")] = open(p, encoding="utf-8").read()
ids = {u: set(re.findall(r'\bid="([^"]+)"', t)) for u, t in pages.items()}
bad = set()
for u, t in pages.items():
    for h in re.findall(r'(?:href|src)="([^"]+)"', t):
        h = html.unescape(h).replace("https://qsuke33.com/", "/")
        if re.match(r"(https?:|mailto:|data:|//|javascript:)", h): continue
        path, _, frag = h.partition("#"); path = urllib.parse.unquote(path.split("?")[0]) or u
        if not path.startswith("/"): path = urllib.parse.urljoin(u, path)
        f = os.path.join(root, path.lstrip("/"))
        if not (os.path.isfile(f) or os.path.isfile(os.path.join(f, "index.html"))):
            if path not in ("/feed.xml", "/sitemap.xml"): bad.add((u, h))
        elif frag and path in ids and urllib.parse.unquote(frag) not in ids[path]: bad.add((u, h))
print(f"{len(pages)}ページ、切れたリンク {len(bad)}件"); [print(" ", a, "→", b) for a, b in sorted(bad)]
