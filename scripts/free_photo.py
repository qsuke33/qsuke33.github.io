#!/usr/bin/env python3
"""投稿画像に使える写真を Wikimedia Commons から探す（パブリックドメイン・CC0 だけ）。

使い方：
  python3 scripts/free_photo.py "<英語の検索語>"            … 候補を一覧（番号・ライセンス・説明）
  python3 scripts/free_photo.py "<英語の検索語>" --get <番号> <保存先.jpg>
      … その写真をダウンロードし、出典を assets/images/sns/CREDITS.md に追記する

- 権利表示なしで商用利用できる「パブリックドメイン（PD）」と「CC0」だけを出す。
  CC BY など表示が必要なものは出さない。
- 人物が中心の写真・企業ロゴ・商品パッケージは選ばない（肖像権・商標）。建物・街・お札・
  グラフ・物などを選ぶ。
- 取った写真は scripts/sns_card.py の --photo に渡すと、文字をのせた 1200x675 の画像になる。
"""
import json
import os
import re
import subprocess
import sys
import urllib.parse

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "sns-card-script/1.0 (image lookup)"}
OK = re.compile(r"^(cc0|public domain|pd\b|pd-)", re.I)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fetch(url):
    # urllib だと Wikimedia に 429 で断られることがあるので curl を使う
    # 混んでいると 429 が返るので、間をあけて数回やり直す。だめならイラストの画像を使う
    import time
    for wait in (0, 5, 15, 30, 60):
        time.sleep(wait)
        r = subprocess.run(["curl", "-s", "-f", "-m", "60", "-A", UA["User-Agent"], url], capture_output=True)
        if r.returncode == 0:
            return r.stdout
    sys.exit("写真を取得できませんでした（Wikimedia が混雑）。sns_card.py のイラストを使ってください")


def get(params):
    return json.loads(fetch(API + "?" + urllib.parse.urlencode(params)))


def strip(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()


def search(q):
    d = get({"action": "query", "format": "json", "generator": "search", "gsrsearch": q + " filetype:bitmap",
             "gsrnamespace": 6, "gsrlimit": 40, "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiurlwidth": 1600})
    out = []
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "")
        if not OK.search(lic) or ii.get("width", 0) < 1000:
            continue
        out.append({
            "title": p["title"], "license": lic, "page": ii.get("descriptionurl"),
            "url": ii.get("thumburl") or ii.get("url"),
            "desc": strip(meta.get("ImageDescription", {}).get("value", ""))[:120],
            "artist": strip(meta.get("Artist", {}).get("value", ""))[:60],
        })
    return sorted(out, key=lambda r: r["title"])


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    res = search(sys.argv[1])
    if "--get" in sys.argv:
        i = sys.argv.index("--get")
        n, dest = int(sys.argv[i + 1]), sys.argv[i + 2]
        r = res[n]
        with open(dest, "wb") as o:
            o.write(fetch(r["url"]))
        cred = os.path.join(ROOT, "assets", "images", "sns", "CREDITS.md")
        os.makedirs(os.path.dirname(cred), exist_ok=True)
        with open(cred, "a", encoding="utf-8") as c:
            c.write("- %s（%s）%s — %s\n" % (r["title"], r["license"], r["page"], os.path.basename(dest)))
        print("保存:", dest, "/", r["license"], r["page"])
        return
    for n, r in enumerate(res):
        print("%d. [%s] %s\n   %s\n   %s" % (n, r["license"], r["title"], r["desc"], r["page"]))
    if not res:
        print("見つかりませんでした。検索語を変えるか、sns_card.py のイラストを使う")


if __name__ == "__main__":
    main()
