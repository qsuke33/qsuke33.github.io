#!/usr/bin/env python3
"""収益の出口の漏れを点検する（毎日の点検で実行）。

公開中のサイト（https://qsuke33.com）を実際に取得して、次を確かめる：
- レビュー記事（section: money 以外）すべてに、Amazon（tag=アソシエイトID）と
  楽天（hb.afl.rakuten.co.jp 経由）の両方の購入ボタンがあるか
- front matter に amazon_asin（または amazon_url）と rakuten_url があるか
- お金の記事で offers.html を使っているものに、A8 などの広告リンクが出ているか
- _config.yml の amazon_tag・rakuten_id が空でないか
漏れがあれば一覧を出して終了コード 1。なければ「漏れなし」。
"""
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://qsuke33.com"


def fm(path):
    text = open(path, encoding="utf-8").read()
    head = text.split("---")[1]
    d = {}
    for line in head.splitlines():
        m = re.match(r"(\w+):\s*(.*)$", line)
        if m:
            d[m.group(1)] = m.group(2).strip().strip('"')
    return d, text


def fetch(url):
    r = subprocess.run(["curl", "-s", "-L", "-m", "30", url], capture_output=True, text=True)
    return r.stdout


def main():
    cfg = open(os.path.join(ROOT, "_config.yml"), encoding="utf-8").read()
    tag = re.search(r'amazon_tag:\s*"?([^"\n]*)"?', cfg)
    rid = re.search(r'rakuten_id:\s*"?([^"\n]*)"?', cfg)
    problems = []
    if not tag or not tag.group(1).strip():
        problems.append("_config.yml の amazon_tag が空")
    if not rid or not rid.group(1).strip():
        problems.append("_config.yml の rakuten_id が空")
    amazon_tag = tag.group(1).strip() if tag else ""

    for path in sorted(glob.glob(os.path.join(ROOT, "_posts", "*.md"))):
        d, text = fm(path)
        name = os.path.basename(path)[:-3]
        m = re.match(r"(\d{4})-(\d\d)-(\d\d)-(.+)", name)
        url = "%s/posts/%s/%s/%s/%s/" % ((SITE,) + m.groups())
        is_money = d.get("section") == "money"
        if not is_money:
            if not (d.get("amazon_asin") or d.get("amazon_url")):
                problems.append("%s：amazon_asin がない" % name)
            if not d.get("rakuten_url"):
                problems.append("%s：rakuten_url がない（楽天のボタンが出ない）" % name)
            if "buy-buttons" not in text:
                problems.append("%s：購入ボタン（buy-buttons）を置いていない" % name)
            html = fetch(url)
            if not html:
                problems.append("%s：公開ページが開けない %s" % (name, url))
                continue
            if amazon_tag and ("tag=" + amazon_tag) not in html:
                problems.append("%s：公開ページに Amazon のアソシエイトリンクがない" % name)
            if "hb.afl.rakuten.co.jp" not in html:
                problems.append("%s：公開ページに楽天のアフィリエイトリンクがない" % name)
        elif "offers.html" in text:
            html = fetch(url)
            if html and not re.search(r"px\.a8\.net|a8\.net/|class=\"offer", html):
                problems.append("%s：広告（offers.html）を置いているのに広告リンクが出ていない" % name)

    if problems:
        print("収益の出口の漏れ：")
        for p in problems:
            print("-", p)
        sys.exit(1)
    print("漏れなし")


if __name__ == "__main__":
    main()
