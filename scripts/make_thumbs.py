#!/usr/bin/env python3
"""写真のない記事（お金の記事など）のサムネイルとOGP画像を作る。

記事の front matter に次を書いて実行する：
  thumb_text: "医療費控除|いくら戻る？"   # 大きく出す文字。| で改行（2〜3行）
  thumb_sub: "2026年分の確定申告"          # 上に小さく出す文字（任意）
  thumb_color: "#1d5b8f"                   # 背景色（任意。なければカテゴリの色）

出力（記事のファイル名からスラッグを取る）：
  assets/images/thumbs/<slug>-sq.png  … 一覧カード用（正方形）→ front matter の thumb
  assets/images/thumbs/<slug>.png     … OGP用（1200x630）    → front matter の image
使い方： python3 scripts/make_thumbs.py
フォント（Noto Sans JP）は初回だけ scripts/.fonts/ にダウンロードする（コミットしない）。
"""
import os
import re
import sys
import urllib.request

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, "scripts", ".fonts")
FONT = os.path.join(FONT_DIR, "NotoSansJP.ttf")
FONT_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/notosansjp/NotoSansJP%5Bwght%5D.ttf"
OUT = os.path.join(ROOT, "assets", "images", "thumbs")

# カテゴリごとの背景色（一覧で見分けやすいように）
COLORS = {
    "税金・制度": "#1d5b8f",
    "楽天経済圏": "#a8322d",
    "資産運用": "#1f7a5f",
}
DEFAULT_COLOR = "#2f4858"
ACCENT = "#ffd45c"


def font(size, weight=800):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def fit(draw, text, max_w, start, weight=800):
    size = start
    while size > 10:
        f = font(size, weight)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(size, weight)


def render(w, h, lines, sub, color, footer):
    img = Image.new("RGB", (w, h), color)
    d = ImageDraw.Draw(img)
    pad = int(w * 0.08)
    max_w = w - pad * 2
    # 下に細いアクセントの帯
    d.rectangle([0, h - int(h * 0.035), w, h], fill=ACCENT)

    sub_f = fit(d, sub, max_w, int(h * 0.085), 700) if sub else None
    main_start = int(h * (0.30 if len(lines) <= 2 else 0.22))
    fonts = [fit(d, ln, max_w, main_start) for ln in lines]
    # 行ごとに大きさがばらつかないよう、最小のサイズにそろえる
    size = min(f.size for f in fonts)
    mf = font(size)
    line_h = int(size * 1.22)

    block_h = line_h * len(lines) + (int(sub_f.size * 1.9) if sub_f else 0)
    y = (h - block_h) // 2 - int(h * 0.02)
    if sub_f:
        tw = d.textlength(sub, font=sub_f)
        bh = int(sub_f.size * 1.45)
        d.rounded_rectangle([pad, y, pad + tw + sub_f.size, y + bh], radius=bh // 2, fill=ACCENT)
        d.text((pad + sub_f.size / 2, y + bh / 2), sub, font=sub_f, fill=color, anchor="lm")
        y += int(sub_f.size * 1.9)
    for ln in lines:
        d.text((pad, y), ln, font=mf, fill="#ffffff")
        y += line_h
    if footer:
        ff = font(int(h * 0.045), 600)
        d.text((w - pad, h - int(h * 0.07)), footer, font=ff, fill="#ffffffcc", anchor="rb")
    return img


def front_matter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    data = {}
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r'(\w+):\s*"?(.*?)"?\s*$', line)
            if mm:
                data[mm.group(1)] = mm.group(2)
    return data


def main():
    if not os.path.exists(FONT):
        os.makedirs(FONT_DIR, exist_ok=True)
        print("フォントをダウンロード中…")
        urllib.request.urlretrieve(FONT_URL, FONT)
    os.makedirs(OUT, exist_ok=True)
    posts = os.path.join(ROOT, "_posts")
    n = 0
    for name in sorted(os.listdir(posts)):
        fm = front_matter(os.path.join(posts, name))
        if not fm.get("thumb_text"):
            continue
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(name)[0])
        lines = fm["thumb_text"].split("|")
        sub = fm.get("thumb_sub", "")
        color = fm.get("thumb_color") or COLORS.get(fm.get("category", ""), DEFAULT_COLOR)
        render(480, 480, lines, sub, color, "").save(os.path.join(OUT, slug + "-sq.png"), optimize=True)
        render(1200, 630, lines, sub, color, "").save(os.path.join(OUT, slug + ".png"), optimize=True)
        print("作成:", slug)
        n += 1
    print(n, "件")


if __name__ == "__main__":
    sys.exit(main())
