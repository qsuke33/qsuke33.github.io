#!/usr/bin/env python3
"""写真のない記事（お金の記事など）のサムネイルとOGP画像を作る。

記事の front matter に次を書いて実行する：
  thumb_text: "医療費控除|いくら戻る？"   # 大きく出す文字。| で改行（2〜3行）
  thumb_sub: "2026年分の確定申告"          # 上に小さく出す文字（任意）
  thumb_color: "#1d5b8f"                   # 背景色（任意。なければカテゴリの色）
  thumb_icon: "medical"                    # イラスト（任意）：medical / gift / chart / phone / coins / chat / doc / house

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


SS = 2  # なめらかにするため2倍で描いて縮小する


def icon(d, kind, x, y, size, bg):
    """(x, y) を左上とする size 四方にイラストを描く。座標は 0〜100 の比率で指定"""
    def P(px, py):
        return (x + px * size / 100, y + py * size / 100)

    def R(x0, y0, x1, y1):
        return [P(x0, y0), P(x1, y1)]

    lw = max(2, int(size * 0.035))
    white, red, dark = "#ffffff", "#e0473f", "#22303c"
    if kind == "medical":
        d.rounded_rectangle(R(8, 14, 78, 92), radius=size * 0.08, fill=white)
        d.rounded_rectangle(R(28, 6, 58, 22), radius=size * 0.04, fill=ACCENT)
        d.rectangle(R(37, 34, 49, 74), fill=red)
        d.rectangle(R(23, 48, 63, 60), fill=red)
        # カプセル
        d.rounded_rectangle(R(60, 62, 98, 82), radius=size * 0.1, fill=ACCENT, outline=white, width=lw)
        d.rectangle(R(79, 64, 80, 80), fill=white)
    elif kind == "gift":
        d.rectangle(R(12, 42, 88, 94), fill=ACCENT)
        d.rectangle(R(6, 28, 94, 44), fill="#ffe8a0")
        d.rectangle(R(44, 28, 56, 94), fill=white)
        d.rectangle(R(12, 60, 88, 68), fill=white)
        d.ellipse(R(24, 6, 50, 30), outline=white, width=lw * 2)
        d.ellipse(R(50, 6, 76, 30), outline=white, width=lw * 2)
    elif kind == "chart":
        for i, hgt in enumerate([28, 44, 60, 80]):
            x0 = 8 + i * 22
            d.rounded_rectangle(R(x0, 94 - hgt, x0 + 16, 94), radius=size * 0.02, fill=white)
        d.line([P(8, 58), P(36, 44), P(56, 34), P(88, 10)], fill=ACCENT, width=lw * 2)
        d.polygon([P(94, 4), P(76, 8), P(90, 22)], fill=ACCENT)
    elif kind == "phone":
        d.rounded_rectangle(R(20, 8, 64, 94), radius=size * 0.08, fill=white)
        d.rounded_rectangle(R(25, 18, 59, 80), radius=size * 0.03, fill=dark)
        d.ellipse(R(38, 84, 46, 92), fill=dark)
        for r in (14, 24, 34):
            d.arc(R(66 - r, 30 - r, 66 + r, 30 + r), start=-80, end=10, fill=ACCENT, width=lw * 2)
        d.ellipse(R(63, 27, 69, 33), fill=ACCENT)
    elif kind == "chat":
        d.rounded_rectangle(R(4, 8, 74, 58), radius=size * 0.1, fill=white)
        d.polygon([P(16, 54), P(14, 74), P(34, 56)], fill=white)
        for i, xx in enumerate((20, 36, 52)):
            d.ellipse(R(xx - 5, 28, xx + 5, 38), fill=bg)
        d.rounded_rectangle(R(40, 50, 96, 88), radius=size * 0.08, fill=ACCENT)
        d.polygon([P(84, 84), P(90, 98), P(74, 86)], fill=ACCENT)
        d.line([P(50, 63), P(86, 63)], fill=bg, width=lw * 2)
        d.line([P(50, 75), P(76, 75)], fill=bg, width=lw * 2)
    elif kind == "doc":
        # 書類とペン、承認のチェック
        d.rounded_rectangle(R(10, 6, 70, 94), radius=size * 0.05, fill=white)
        d.rectangle(R(20, 16, 52, 24), fill=bg)
        for yy in (36, 48, 60, 72):
            d.line([P(20, yy), P(60, yy)], fill="#b8c4cf", width=lw)
        d.ellipse(R(58, 54, 96, 92), fill=ACCENT, outline=white, width=lw)
        d.line([P(67, 73), P(75, 81), P(88, 64)], fill=bg, width=lw * 2)
    elif kind == "house":
        # 家と、下がる矢印（控除で税金が戻る）
        d.polygon([P(4, 46), P(44, 10), P(84, 46)], fill=white)
        d.rectangle(R(14, 44, 74, 92), fill=white)
        d.rectangle(R(36, 62, 52, 92), fill=bg)
        d.rectangle(R(58, 54, 68, 64), fill=bg)
        d.rectangle(R(60, 16, 70, 34), fill=white)
        d.ellipse(R(62, 50, 98, 86), fill=ACCENT, outline=white, width=lw)
        f = font(int(size * 0.22))
        d.text(P(80, 68), "¥", font=f, fill=bg, anchor="mm")
    elif kind == "cart":
        # 買い物かごと食料品、税率の札（消費税・食費の話）
        d.ellipse(R(14, 20, 40, 46), fill="#e0473f")                 # トマト
        d.polygon([P(22, 20), P(27, 14), P(32, 20)], fill="#3fa34d")
        d.rounded_rectangle(R(38, 8, 50, 44), radius=size * 0.05, fill="#f08a24")  # にんじん
        d.polygon([P(38, 8), P(44, 0), P(50, 8)], fill="#3fa34d")
        d.ellipse(R(50, 18, 76, 44), fill="#3fa34d")                 # キャベツ
        d.arc(R(10, 6, 80, 70), 200, 340, fill=white, width=lw * 2)  # 取っ手
        d.polygon([P(4, 40), P(86, 40), P(76, 94), P(14, 94)], fill=white)
        for xx in (24, 38, 52, 66):
            d.line([P(xx, 48), P(xx - 2, 88)], fill=bg, width=lw)
        d.ellipse(R(58, 52, 100, 94), fill=ACCENT, outline=white, width=lw)
        f = font(int(size * 0.2), "Black") if False else font(int(size * 0.2))
        d.text(P(79, 73), "1%", font=f, fill=dark, anchor="mm")
    elif kind == "card":
        # クレジットカード2枚と、ポイントのコイン
        d.rounded_rectangle(R(4, 30, 78, 78), radius=size * 0.06, fill="#cfd8e0")
        d.rounded_rectangle(R(14, 18, 88, 66), radius=size * 0.06, fill=white)
        d.rectangle(R(14, 28, 88, 36), fill=dark)
        d.rounded_rectangle(R(22, 42, 38, 54), radius=size * 0.02, fill=ACCENT)
        d.line([P(22, 60), P(60, 60)], fill="#b8c4cf", width=lw)
        d.ellipse(R(60, 56, 98, 94), fill=ACCENT, outline=white, width=lw)
        f = font(int(size * 0.2))
        d.text(P(79, 75), "P", font=f, fill=bg, anchor="mm")
    elif kind == "coins":
        for i in range(4):
            yy = 78 - i * 12
            d.ellipse(R(6, yy, 56, yy + 18), fill=ACCENT, outline="#c99a1e", width=lw)
        d.ellipse(R(44, 18, 96, 70), fill=ACCENT, outline=white, width=lw * 2)
        f = font(int(size * 0.34))
        d.text(P(70, 44), "¥", font=f, fill=bg, anchor="mm")


def render(w, h, lines, sub, color, kind):
    W, H = w * SS, h * SS
    img = Image.new("RGB", (W, H), color)
    d = ImageDraw.Draw(img)
    pad = int(W * 0.08)
    d.rectangle([0, H - int(H * 0.035), W, H], fill=ACCENT)
    square = w == h

    if kind and square:
        # 正方形：右上にイラスト、下に文字（サブ見出しは小さくて読めないので出さない）
        isz = int(W * 0.46)
        icon(d, kind, W - pad - isz, int(H * 0.07), isz, color)
        max_w = W - pad * 2
        fonts = [fit(d, ln, max_w, int(H * 0.17)) for ln in lines]
        mf = font(min(f.size for f in fonts))
        line_h = int(mf.size * 1.2)
        y = H - int(H * 0.08) - line_h * len(lines)
        for ln in lines:
            d.text((pad, y), ln, font=mf, fill="#ffffff")
            y += line_h
        return img.resize((w, h), Image.LANCZOS)

    text_w = W - pad * 2
    if kind:
        isz = int(H * 0.56)
        icon(d, kind, W - pad - isz, (H - isz) // 2 - int(H * 0.02), isz, color)
        text_w = W - pad * 2 - isz - int(W * 0.03)

    sub_f = fit(d, sub, text_w, int(H * 0.075), 700) if sub else None
    fonts = [fit(d, ln, text_w, int(H * (0.26 if len(lines) <= 2 else 0.2))) for ln in lines]
    mf = font(min(f.size for f in fonts))
    line_h = int(mf.size * 1.22)
    block_h = line_h * len(lines) + (int(sub_f.size * 1.9) if sub_f else 0)
    y = (H - block_h) // 2 - int(H * 0.02)
    if sub_f:
        tw = d.textlength(sub, font=sub_f)
        bh = int(sub_f.size * 1.45)
        d.rounded_rectangle([pad, y, pad + tw + sub_f.size, y + bh], radius=bh // 2, fill=ACCENT)
        d.text((pad + sub_f.size / 2, y + bh / 2), sub, font=sub_f, fill=color, anchor="lm")
        y += int(sub_f.size * 1.9)
    for ln in lines:
        d.text((pad, y), ln, font=mf, fill="#ffffff")
        y += line_h
    return img.resize((w, h), Image.LANCZOS)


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
        render(480, 480, lines, sub, color, fm.get("thumb_icon", "")).save(os.path.join(OUT, slug + "-sq.png"), optimize=True)
        render(1200, 630, lines, sub, color, fm.get("thumb_icon", "")).save(os.path.join(OUT, slug + ".png"), optimize=True)
        print("作成:", slug)
        n += 1
    print(n, "件")


if __name__ == "__main__":
    sys.exit(main())
