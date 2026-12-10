#!/usr/bin/env python3
"""X・Threads の投稿に付ける画像（1200x675）を作る。

使い方：
  python3 scripts/sns_card.py <名前> "<大きい文字。|で改行>" [--sub "上の小さい文字"] [--icon up] [--color "#1f7a5f"]
例：
  python3 scripts/sns_card.py 20261210-us "S&P500|+0.01%" --sub "12/9 米国株" --icon up

出力：assets/images/sns/<名前>.png
  → push して公開されたあと、https://qsuke33.com/assets/images/sns/<名前>.png を
    Buffer の createPost の assets（[{image: {url: ..., metadata: {altText: ...}}}]）に入れる。
イラスト（--icon）：up（上がった）/ down（下がった）/ flat（横ばい）/ news（ニュース）
  と、make_thumbs.py のもの（medical / gift / chart / phone / coins / chat / doc / house）。
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_thumbs as mt  # noqa: E402

OUT = os.path.join(mt.ROOT, "assets", "images", "sns")
COLORS = {"up": "#1f7a5f", "down": "#a8322d", "flat": "#2f4858", "news": "#1d5b8f"}

_base_icon = mt.icon


def icon(d, kind, x, y, size, bg):
    def P(px, py):
        return (x + px * size / 100, y + py * size / 100)

    lw = max(2, int(size * 0.035))
    white, accent = "#ffffff", mt.ACCENT
    if kind in ("up", "down", "flat"):
        # 方眼の上に折れ線と矢印
        for yy in (20, 45, 70, 95):
            d.line([P(4, yy), P(96, yy)], fill="#d9e2e8", width=max(1, lw // 2))
        pts = {
            "up": [(6, 80), (28, 62), (46, 70), (68, 40), (88, 18)],
            "down": [(6, 22), (28, 40), (46, 32), (68, 62), (88, 82)],
            "flat": [(6, 56), (24, 40), (42, 66), (60, 44), (88, 52)],
        }[kind]
        d.line([P(*p) for p in pts], fill=accent, width=lw * 3, joint="curve")
        ex, ey = pts[-1]
        px, py = pts[-2]
        import math
        ang = math.atan2(ey - py, ex - px)
        L = 20
        a1 = (ex - L * math.cos(ang - 0.5), ey - L * math.sin(ang - 0.5))
        a2 = (ex - L * math.cos(ang + 0.5), ey - L * math.sin(ang + 0.5))
        d.polygon([P(ex + 4 * math.cos(ang), ey + 4 * math.sin(ang)), P(*a1), P(*a2)], fill=accent)
        for p in pts[:-1]:
            d.ellipse([P(p[0] - 2.5, p[1] - 2.5), P(p[0] + 2.5, p[1] + 2.5)], fill=white)
    elif kind == "news":
        # 新聞
        d.rounded_rectangle([P(8, 12), P(92, 90)], radius=size * 0.05, fill=white)
        d.rectangle([P(16, 20), P(84, 34)], fill=bg)
        d.rectangle([P(16, 42), P(46, 70)], fill=accent)
        for yy in (44, 52, 60, 68):
            d.line([P(52, yy), P(84, yy)], fill="#b8c4cf", width=lw)
        for yy in (78, 84):
            d.line([P(16, yy), P(84, yy)], fill="#b8c4cf", width=lw)
    else:
        _base_icon(d, kind, x, y, size, bg)


mt.icon = icon


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("text")
    ap.add_argument("--sub", default="")
    ap.add_argument("--icon", default="news")
    ap.add_argument("--color", default="")
    a = ap.parse_args()
    if not os.path.exists(mt.FONT):
        os.makedirs(mt.FONT_DIR, exist_ok=True)
        import urllib.request
        urllib.request.urlretrieve(mt.FONT_URL, mt.FONT)
    color = a.color or COLORS.get(a.icon, mt.DEFAULT_COLOR)
    img = mt.render(1200, 675, a.text.split("|"), a.sub, color, a.icon)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, a.name + ".png")
    img.save(path, optimize=True)
    print(path)
    print("https://qsuke33.com/assets/images/sns/%s.png" % a.name)


if __name__ == "__main__":
    main()
