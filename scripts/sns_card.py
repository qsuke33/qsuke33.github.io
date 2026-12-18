#!/usr/bin/env python3
"""X・Threads の投稿に付ける画像（1200x675）を作る。

使い方：
  python3 scripts/sns_card.py <名前> "<大きい文字。|で改行>" [--sub "上の小さい文字"] [--icon up] [--color "#1f7a5f"]
      [--photo <写真ファイル>]   … 写真を背景にする（写真があるときはこちらを優先。.jpg で出力）
例：
  python3 scripts/sns_card.py 20261210-us "S&P500|+0.01%" --sub "12/9 米国株" --icon up

出力：assets/images/sns/<名前>.png
  → push して公開されたあと、https://qsuke33.com/assets/images/sns/<名前>.png を
    Buffer の createPost の assets（[{image: {url: ..., metadata: {altText: ...}}}]）に入れる。
イラスト（--icon）：up（上がった）/ down（下がった）/ flat（横ばい）/ news（ニュース）
  と、make_thumbs.py のもの（medical / gift / chart / phone / coins / chat / doc / house / cart / card
  / piggy / wallet / megaphone / calendar / bars_up / bars_down）。
柄（レイアウト）は毎回自動で変わる（オーナー 2026-12-18「毎回パターンを変えるなり増やすなりして」）。
  直近の画像で使った柄を避けて選ぶ（柄は PNG の中に記録している）。--layout で固定もできる。
  同じ意味のイラストも何種類かから選ぶ（coins → coins / piggy / wallet、news → news / megaphone、
  up → up / bars_up、down → down / bars_down）。crash / surge と、その他のイラストはそのまま。
写真のとき（--photo）は、左に文字／下に文字の2つの柄から選ぶ。
"""
import argparse
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_thumbs as mt  # noqa: E402

OUT = os.path.join(mt.ROOT, "assets", "images", "sns")
COLORS = {"up": "#1f7a5f", "down": "#a8322d", "flat": "#2f4858", "news": "#1d5b8f",
          "crash": "#b3121b", "surge": "#0f8a3c"}

_base_icon = mt.icon


def icon(d, kind, x, y, size, bg):
    def P(px, py):
        return (x + px * size / 100, y + py * size / 100)

    lw = max(2, int(size * 0.035))
    white, accent = "#ffffff", mt.ACCENT
    if kind in ("crash", "surge"):
        # 大きく動いた日：ギザギザの線と、太い大きな矢印（目を引くように）
        down = kind == "crash"
        pts = ([(2, 8), (16, 22), (26, 14), (40, 40), (50, 32), (64, 62), (74, 56), (90, 90)] if down
               else [(2, 90), (16, 74), (26, 82), (40, 54), (50, 62), (64, 32), (74, 38), (90, 6)])
        d.line([P(*p) for p in pts], fill=white, width=lw * 2, joint="curve")
        # 太い矢印
        if down:
            body = [P(52, 6), P(78, 6), P(78, 56), P(96, 56), P(65, 96), P(34, 56), P(52, 56)]
        else:
            body = [P(52, 94), P(78, 94), P(78, 44), P(96, 44), P(65, 4), P(34, 44), P(52, 44)]
        d.polygon(body, fill=accent, outline=white, width=lw)
    elif kind in ("up", "down", "flat"):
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


def photo_card(photo, lines, sub):
    """写真を背景にして、左側を暗くして文字をのせる（写真を優先するとき用）"""
    from PIL import Image, ImageDraw
    W, H = 1200 * mt.SS, 675 * mt.SS
    src = Image.open(photo).convert("RGB")
    r = max(W / src.width, H / src.height)
    src = src.resize((int(src.width * r) + 1, int(src.height * r) + 1), Image.LANCZOS)
    left, top = (src.width - W) // 2, (src.height - H) // 2
    img = src.crop((left, top, left + W, top + H)).convert("RGBA")
    shade = Image.new("RGBA", (W, H))
    sd = ImageDraw.Draw(shade)
    for x in range(W):  # 左ほど暗いグラデーション
        a = int(205 * max(0.0, 1 - x / (W * 0.85)) + 40)
        sd.line([(x, 0), (x, H)], fill=(10, 20, 30, min(a, 235)))
    img = Image.alpha_composite(img, shade).convert("RGB")
    d = ImageDraw.Draw(img)
    pad = int(W * 0.07)
    text_w = int(W * 0.62)
    d.rectangle([0, H - int(H * 0.035), W, H], fill=mt.ACCENT)
    sub_f = mt.fit(d, sub, text_w, int(H * 0.075), 700) if sub else None
    fonts = [mt.fit(d, ln, text_w, int(H * (0.2 if len(lines) <= 2 else 0.16))) for ln in lines]
    mf = mt.font(min(f.size for f in fonts))
    line_h = int(mf.size * 1.22)
    block_h = line_h * len(lines) + (int(sub_f.size * 1.9) if sub_f else 0)
    y = (H - block_h) // 2
    if sub_f:
        tw = d.textlength(sub, font=sub_f)
        bh = int(sub_f.size * 1.45)
        d.rounded_rectangle([pad, y, pad + tw + sub_f.size, y + bh], radius=bh // 2, fill=mt.ACCENT)
        d.text((pad + sub_f.size / 2, y + bh / 2), sub, font=sub_f, fill="#22303c", anchor="lm")
        y += int(sub_f.size * 1.9)
    for ln in lines:
        d.text((pad, y), ln, font=mf, fill="#ffffff", stroke_width=mt.SS * 2, stroke_fill="#0a141e")
        y += line_h
    return img.resize((1200, 675), Image.LANCZOS)


def photo_card_bottom(photo, lines, sub):
    """写真を背景にして、下を暗くして文字を下にまん中そろえでのせる"""
    from PIL import Image, ImageDraw
    W, H = 1200 * mt.SS, 675 * mt.SS
    src = Image.open(photo).convert("RGB")
    r = max(W / src.width, H / src.height)
    src = src.resize((int(src.width * r) + 1, int(src.height * r) + 1), Image.LANCZOS)
    left, top = (src.width - W) // 2, (src.height - H) // 2
    img = src.crop((left, top, left + W, top + H)).convert("RGBA")
    shade = Image.new("RGBA", (W, H))
    sd = ImageDraw.Draw(shade)
    for y in range(H):  # 下ほど暗いグラデーション
        a = int(235 * max(0.0, (y - H * 0.25) / (H * 0.75)))
        sd.line([(0, y), (W, y)], fill=(10, 20, 30, min(a, 230)))
    img = Image.alpha_composite(img, shade).convert("RGB")
    d = ImageDraw.Draw(img)
    pad = int(W * 0.06)
    d.rectangle([0, 0, W, int(H * 0.03)], fill=mt.ACCENT)
    mt.text_block(d, lines, sub, (pad, int(H * 0.4), W - pad, H - int(H * 0.06)), H, "#ffffff", mt.ACCENT, "#22303c",
                  align="center", big=0.2)
    return img.resize((1200, 675), Image.LANCZOS)


# 同じ意味で描き方のちがうイラスト（毎回同じ絵にならないように）
ICON_VARIANTS = {
    "coins": ["coins", "piggy", "wallet"],
    "news": ["news", "megaphone"],
    "up": ["up", "bars_up"],
    "down": ["down", "bars_down"],
}


def recent_layouts(n=4):
    """直近の画像（ファイル名の日付順で最後の n 枚）に記録した柄"""
    from PIL import Image
    names = sorted(f for f in os.listdir(OUT) if f.endswith(".png")) if os.path.isdir(OUT) else []
    used = []
    for f in names[-n:]:
        try:
            used.append(Image.open(os.path.join(OUT, f)).info.get("layout", "classic"))
        except Exception:
            pass
    return used


def pick_layout():
    used = recent_layouts()
    choices = [l for l in mt.LAYOUTS if l not in used] or list(mt.LAYOUTS)
    return random.choice(choices)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("text")
    ap.add_argument("--sub", default="")
    ap.add_argument("--icon", default="news")
    ap.add_argument("--color", default="")
    ap.add_argument("--photo", default="", help="背景に使う写真（free_photo.py で取ったもの）")
    ap.add_argument("--layout", default="", help="柄を固定するとき（" + " / ".join(mt.LAYOUTS) + "）。なければ自動")
    a = ap.parse_args()
    if not os.path.exists(mt.FONT):
        os.makedirs(mt.FONT_DIR, exist_ok=True)
        import urllib.request
        urllib.request.urlretrieve(mt.FONT_URL, mt.FONT)
    color = a.color or COLORS.get(a.icon, mt.DEFAULT_COLOR)
    os.makedirs(OUT, exist_ok=True)
    if a.photo:
        maker = {"left": photo_card, "bottom": photo_card_bottom}.get(a.layout) or random.choice([photo_card, photo_card_bottom])
        img = maker(a.photo, a.text.split("|"), a.sub)
        path = os.path.join(OUT, a.name + ".jpg")
        img.save(path, quality=85, optimize=True)
    else:
        from PIL import PngImagePlugin
        layout = a.layout if a.layout in mt.LAYOUTS else pick_layout()
        kind = random.choice(ICON_VARIANTS.get(a.icon, [a.icon]))
        img = mt.render(1200, 675, a.text.split("|"), a.sub, color, kind, layout)
        path = os.path.join(OUT, a.name + ".png")
        info = PngImagePlugin.PngInfo()
        info.add_text("layout", layout)
        img.save(path, optimize=True, pnginfo=info)
        print("柄:", layout, "／イラスト:", kind)
    print(path)
    print("https://qsuke33.com/assets/images/sns/" + os.path.basename(path))


if __name__ == "__main__":
    main()
