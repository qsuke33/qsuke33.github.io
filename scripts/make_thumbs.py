#!/usr/bin/env python3
"""写真のない記事（お金の記事など）のサムネイルとOGP画像を作る。

記事の front matter に次を書いて実行する：
  thumb_text: "医療費控除|いくら戻る？"   # 大きく出す文字。| で改行（2〜3行）
  thumb_sub: "2026年分の確定申告"          # 上に小さく出す文字（任意）
  thumb_color: "#1d5b8f"                   # 背景色（任意。なければカテゴリの色）
  thumb_icon: "medical"                    # イラスト（任意）：medical / gift / chart / phone / coins / chat / doc / house
  #   / cart / card / piggy / wallet / megaphone / calendar / bars_up / bars_down / plug / daruma / bag / fukubukuro
  thumb_layout: "split"                    # 柄（任意）。なければ記事の順番で自動（LAYOUTS を参照）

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
    elif kind == "piggy":
        # 豚の貯金箱とコイン
        d.ellipse(R(10, 30, 86, 88), fill="#f4a7b9")
        d.polygon([P(26, 36), P(30, 16), P(42, 32)], fill="#f4a7b9")
        d.ellipse(R(78, 48, 98, 70), fill="#f4a7b9", outline="#e07f98", width=lw)
        d.ellipse(R(84, 55, 87, 60), fill="#c45a78")
        d.ellipse(R(89, 55, 92, 60), fill="#c45a78")
        d.ellipse(R(62, 44, 68, 50), fill=dark)
        d.rectangle(R(22, 80, 32, 96), fill="#f4a7b9")
        d.rectangle(R(62, 80, 72, 96), fill="#f4a7b9")
        d.rounded_rectangle(R(38, 32, 58, 37), radius=size * 0.02, fill="#c45a78")
        d.ellipse(R(36, 0, 60, 24), fill=ACCENT, outline=white, width=lw)
        f = font(int(size * 0.16))
        d.text(P(48, 12), "¥", font=f, fill=dark, anchor="mm")
    elif kind == "wallet":
        # さいふと、はみ出したお札とコイン
        d.rounded_rectangle(R(18, 10, 78, 44), radius=size * 0.03, fill="#a8e0b5")
        d.ellipse(R(40, 18, 56, 36), outline="#5aa46b", width=lw)
        d.rounded_rectangle(R(6, 28, 90, 92), radius=size * 0.08, fill=white)
        d.rounded_rectangle(R(60, 48, 98, 72), radius=size * 0.06, fill=ACCENT)
        d.ellipse(R(68, 54, 80, 66), fill=white)
        d.line([P(6, 40), P(90, 40)], fill="#cfd8e0", width=lw)
    elif kind == "megaphone":
        # メガホン（お知らせ・ニュース）
        d.polygon([P(18, 38), P(70, 10), P(70, 86), P(18, 62)], fill=white)
        d.rounded_rectangle(R(6, 36, 24, 64), radius=size * 0.03, fill=ACCENT)
        d.ellipse(R(64, 10, 78, 86), fill=ACCENT)
        d.polygon([P(24, 62), P(40, 68), P(44, 92), P(30, 92)], fill=white)
        d.arc(R(74, 28, 96, 68), -60, 60, fill=white, width=lw * 2)
        d.arc(R(80, 18, 104, 78), -55, 55, fill=ACCENT, width=lw * 2)
    elif kind in ("bars_up", "bars_down"):
        # 棒グラフと太い矢印（株価の上下の別の描き方）
        hs = [30, 48, 64, 84] if kind == "bars_up" else [84, 64, 48, 30]
        for i, hgt in enumerate(hs):
            x0 = 6 + i * 20
            d.rounded_rectangle(R(x0, 96 - hgt, x0 + 14, 96), radius=size * 0.02, fill=white)
        if kind == "bars_up":
            d.line([P(10, 70), P(80, 14)], fill=ACCENT, width=lw * 3)
            d.polygon([P(94, 2), P(70, 8), P(86, 26)], fill=ACCENT)
        else:
            d.line([P(10, 20), P(80, 76)], fill=ACCENT, width=lw * 3)
            d.polygon([P(94, 88), P(70, 82), P(86, 64)], fill=ACCENT)
    elif kind == "calendar":
        # カレンダー（期限・日付の話）
        d.rounded_rectangle(R(8, 14, 88, 92), radius=size * 0.06, fill=white)
        d.rounded_rectangle(R(8, 14, 88, 34), radius=size * 0.06, fill="#e0473f")
        d.rectangle(R(8, 26, 88, 34), fill="#e0473f")
        for xx in (26, 70):
            d.rounded_rectangle(R(xx - 3, 6, xx + 3, 22), radius=size * 0.02, fill=dark)
        for r_ in range(3):
            for c_ in range(4):
                d.rectangle(R(16 + c_ * 18, 42 + r_ * 16, 26 + c_ * 18, 50 + r_ * 16), fill="#cfd8e0")
        d.ellipse(R(56, 56, 98, 98), fill=ACCENT, outline=white, width=lw)
        d.line([P(77, 64), P(77, 78), P(88, 84)], fill=dark, width=lw * 2)
    elif kind == "plug":
        # パソコンの画面とコンセントのプラグ、稲妻（電気代の話）
        d.rounded_rectangle(R(4, 8, 74, 58), radius=size * 0.04, fill=white)
        d.rounded_rectangle(R(10, 14, 68, 52), radius=size * 0.02, fill="#9fd3f0")
        d.rectangle(R(34, 58, 44, 70), fill=white)
        d.rounded_rectangle(R(20, 68, 58, 74), radius=size * 0.02, fill=white)
        d.polygon([P(42, 18), P(28, 36), P(38, 36), P(32, 50), P(50, 30), P(40, 30)], fill=ACCENT)
        d.rounded_rectangle(R(64, 58, 96, 86), radius=size * 0.05, fill=ACCENT, outline=white, width=lw)
        d.rectangle(R(71, 46, 76, 58), fill=white)
        d.rectangle(R(84, 46, 89, 58), fill=white)
        d.line([P(80, 86), P(80, 98)], fill=white, width=lw * 2)
    elif kind == "daruma":
        # だるま（初売り・新年の話）と、ポイントのコイン
        d.ellipse(R(8, 8, 86, 94), fill="#d8342c", outline=white, width=lw)
        d.ellipse(R(22, 24, 72, 66), fill="#ffe9d2")
        for cx in (37, 57):
            d.ellipse(R(cx - 8, 36, cx + 8, 52), fill=white, outline=dark, width=lw)
            d.ellipse(R(cx - 3.5, 41, cx + 3.5, 48), fill=dark)
        d.arc(R(24, 24, 46, 44), 200, 320, fill=dark, width=lw * 2)
        d.arc(R(48, 24, 70, 44), 220, 340, fill=dark, width=lw * 2)
        d.arc(R(38, 48, 56, 62), 20, 160, fill="#d8342c", width=lw * 2)
        for xx in (34, 47, 60):
            d.line([P(xx, 72), P(xx, 88)], fill=ACCENT, width=lw * 2)
        d.ellipse(R(62, 58, 100, 96), fill=ACCENT, outline=white, width=lw)
        d.text(P(81, 77), "P", font=font(int(size * 0.22)), fill=dark, anchor="mm")
    elif kind == "bag":
        # 買い物の紙袋と、もどってくるポイント（ポイントサイトの話）
        d.arc(R(26, 4, 62, 48), 180, 360, fill=white, width=lw * 2)
        d.polygon([P(10, 26), P(78, 26), P(84, 94), P(4, 94)], fill=white)
        d.polygon([P(10, 26), P(78, 26), P(79, 38), P(9, 38)], fill="#cfd8e0")
        d.arc(R(20, 46, 60, 86), 200, 120, fill=bg, width=lw * 2)
        d.polygon([P(18, 48), P(34, 58), P(16, 68)], fill=bg)
        d.ellipse(R(56, 50, 100, 94), fill=ACCENT, outline=white, width=lw)
        d.text(P(78, 72), "P", font=font(int(size * 0.26)), fill=dark, anchor="mm")
    elif kind == "fukubukuro":
        # 福袋（初売りの話）。赤い紙袋に「福」、まわりに金の紙ふぶき
        d.arc(R(34, 4, 66, 44), 180, 360, fill=ACCENT, width=lw * 2)
        d.polygon([P(14, 24), P(86, 24), P(90, 94), P(10, 94)], fill="#d8342c", outline=white, width=lw)
        d.polygon([P(14, 24), P(86, 24), P(87, 34), P(13, 34)], fill="#b3241d")
        d.ellipse(R(27, 40, 73, 86), fill=white)
        d.text(P(50, 62.5), "福", font=font(int(size * 0.32), 900), fill="#d8342c", anchor="mm")
        for px, py, r in ((4, 14, 3.2), (20, 5, 2.4), (80, 8, 3.2), (96, 20, 2.4), (97, 48, 2.8), (3, 52, 2.6)):
            d.ellipse(R(px - r, py - r, px + r, py + r), fill=ACCENT)
    elif kind == "books":
        # 積んだ本3冊と、いちばん上に開いた本（本のセールの話）
        for x0, y0, x1, y1, c in ((8, 78, 92, 94, red), (14, 62, 86, 78, ACCENT), (6, 46, 80, 62, "#5aa9d6")):
            d.rounded_rectangle(R(x0, y0, x1, y1), radius=size * 0.03, fill=c, outline=white, width=lw)
            d.rectangle(R(x0 + 10, y0 + 2, x0 + 14, y1 - 2), fill=white)
        d.polygon([P(46, 16), P(14, 8), P(14, 36), P(46, 44)], fill=white)
        d.polygon([P(46, 16), P(78, 8), P(78, 36), P(46, 44)], fill="#dfe6ec")
        for yy in (17, 24, 31):
            d.line([P(20, yy - 1), P(40, yy + 4)], fill="#9aa8b4", width=lw)
            d.line([P(52, yy + 4), P(72, yy - 1)], fill="#9aa8b4", width=lw)
    elif kind == "donburi":
        # 湯気の立つどんぶりと箸（外食・食費の話）
        for xx in (34, 50, 66):
            d.line([P(xx, 24), P(xx + 4, 18), P(xx - 2, 12), P(xx + 2, 5)], fill=white, width=lw, joint="curve")
        d.line([P(58, 40), P(96, 12)], fill=ACCENT, width=int(size * 0.035))
        d.line([P(64, 42), P(99, 20)], fill=ACCENT, width=int(size * 0.035))
        d.pieslice(R(12, 26, 88, 70), 180, 360, fill="#a8683c", outline=white, width=lw)
        for xx, yy in ((24, 38), (38, 32), (54, 34), (66, 40)):
            d.arc(R(xx, yy, xx + 14, yy + 10), 190, 350, fill="#e8c9a0", width=lw)
        d.pieslice(R(6, 8, 94, 92), 0, 180, fill=red, outline=white, width=lw)
        d.rectangle(R(36, 88, 64, 96), fill=red, outline=white, width=lw)
        d.line([P(13, 62), P(87, 62)], fill=white, width=lw)

def render_classic(w, h, lines, sub, color, kind):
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


# ---------------------------------------------------------------------------
# 柄（レイアウト）のバリエーション（オーナー 2026-12-18「毎回パターンを変えるなり増やすなりして」）
# render() に layout を渡すとその柄で描く。渡さなければ classic（今までの柄）。
# sns_card.py は毎回ちがう柄を自動で選び、make_thumbs.py は記事ごとに順番に割り当てる。
# ---------------------------------------------------------------------------
LAYOUTS = ["classic", "split", "center", "badge", "mirror", "marker", "circle", "emphasis", "stripe", "ticket"]
CREAM = "#fbf7ee"


def _rgb(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    """色 a と b を t（0〜1）で混ぜる"""
    ra, rb = _rgb(a), _rgb(b)
    return "#%02x%02x%02x" % tuple(int(ra[i] + (rb[i] - ra[i]) * t) for i in range(3))


def dark(c, t=0.35):
    return mix(c, "#000000", t)


def light(c, t=0.85):
    return mix(c, "#ffffff", t)


def text_block(d, lines, sub, box, H, fill, sub_bg, sub_fg, align="left", big=0.26,
               band=None, last_fill=None, last_scale=1.0):
    """box=(x0,y0,x1,y1) の中に、上に小見出し（任意）と大きい文字を、縦の真ん中にそろえて描く"""
    x0, y0, x1, y1 = box
    max_w = x1 - x0
    pad_band = int(H * 0.025) if band else 0
    start = int(H * (big if len(lines) <= 2 else big * 0.77))
    while True:
        sub_f = fit(d, sub, max_w - pad_band * 2, int(start * 0.3), 700) if sub else None
        fonts = [fit(d, ln, max_w - pad_band * 2, int(start * (last_scale if i == len(lines) - 1 else 1)))
                 for i, ln in enumerate(lines)]
        if last_scale != 1.0 and len(lines) > 1:
            base = min(f.size for f in fonts[:-1])
            sizes = [base] * (len(lines) - 1) + [fonts[-1].size]
        else:
            sizes = [min(f.size for f in fonts)] * len(lines)
        hs = [int(s * (1.32 if band else 1.22)) for s in sizes]
        sub_h = int(sub_f.size * 1.9) if sub_f else 0
        block_h = sum(hs) + sub_h
        if block_h <= (y1 - y0) or start < 24:
            break
        start = int(start * 0.92)
    y = y0 + ((y1 - y0) - block_h) // 2

    def xpos(tw):
        if align == "center":
            return x0 + (max_w - tw) / 2
        if align == "right":
            return x1 - tw
        return x0

    if sub_f:
        tw = d.textlength(sub, font=sub_f)
        bh = int(sub_f.size * 1.45)
        bx = xpos(tw + sub_f.size)
        d.rounded_rectangle([bx, y, bx + tw + sub_f.size, y + bh], radius=bh // 2, fill=sub_bg)
        d.text((bx + sub_f.size / 2, y + bh / 2), sub, font=sub_f, fill=sub_fg, anchor="lm")
        y += sub_h
    for i, ln in enumerate(lines):
        f = font(sizes[i])
        tw = d.textlength(ln, font=f)
        tx = xpos(tw + pad_band * 2)
        col = last_fill if (last_fill and i == len(lines) - 1) else fill
        if band:
            d.rectangle([tx, y + hs[i] * 0.06, tx + tw + pad_band * 2, y + hs[i] * 0.94], fill=band)
        d.text((tx + pad_band, y + hs[i] / 2), ln, font=f, fill=col, anchor="lm")
        y += hs[i]


def plate(d, kind, box, color, shape="circle", ring=None):
    """色つきの台（丸・角丸）の上にイラストを描く。白いイラストが明るい背景でも見えるように"""
    x0, y0, x1, y1 = box
    s = min(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = s / 2
    if shape == "circle":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color, outline=ring, width=int(s * 0.03) if ring else 0)
    elif shape == "round":
        d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], radius=s * 0.18, fill=color,
                            outline=ring, width=int(s * 0.03) if ring else 0)
    isz = int(s * (0.62 if shape else 1.0))
    if kind:
        icon(d, kind, cx - isz / 2, cy - isz / 2, isz, color)


def render(w, h, lines, sub, color, kind, layout=None):
    layout = layout or "classic"
    if layout not in LAYOUTS or layout == "classic":
        return render_classic(w, h, lines, sub, color, kind)
    W, H = w * SS, h * SS
    sq = w == h
    pad = int(W * 0.07)
    dk = dark(color)
    if layout == "split":
        # 片側が色の帯でイラスト、反対側はクリーム色に濃い文字
        img = Image.new("RGB", (W, H), CREAM)
        d = ImageDraw.Draw(img)
        if sq:
            d.rectangle([0, 0, W, int(H * 0.48)], fill=color)
            plate(d, kind, (pad, int(H * 0.06), W - pad, int(H * 0.44)), color, shape=None)
            d.rectangle([0, int(H * 0.48), W, int(H * 0.5)], fill=ACCENT)
            text_block(d, lines, "", (pad, int(H * 0.53), W - pad, H - int(H * 0.06)), H, dk, color, "#ffffff")
        else:
            pw = int(W * 0.38)
            d.rectangle([0, 0, pw, H], fill=color)
            d.rectangle([pw, 0, pw + int(W * 0.012), H], fill=ACCENT)
            isz = int(min(pw * 0.78, H * 0.62))
            plate(d, kind, ((pw - isz) / 2, (H - isz) / 2, (pw + isz) / 2, (H + isz) / 2), color, shape=None)
            text_block(d, lines, sub, (pw + pad, pad, W - pad, H - pad), H, dk, color, "#ffffff", big=0.22)
    elif layout == "center":
        # 斜めのしま模様の上に、イラストを上、文字を真ん中そろえで下
        img = Image.new("RGB", (W, H), color)
        d = ImageDraw.Draw(img)
        st = mix(color, "#ffffff", 0.07)
        step = int(W * 0.06)
        for x in range(-H, W + H, step):
            d.line([(x, 0), (x + H, H)], fill=st, width=int(step * 0.35))
        isz = int(H * (0.4 if sq else 0.36))
        plate(d, kind, ((W - isz) / 2, int(H * 0.06), (W + isz) / 2, int(H * 0.06) + isz), dk, shape="circle", ring=ACCENT)
        text_block(d, lines, "" if sq else sub, (pad, int(H * 0.06) + isz + int(H * 0.03), W - pad, H - int(H * 0.07)),
                   H, "#ffffff", ACCENT, dk, align="center", big=0.2)
        d.rectangle([0, H - int(H * 0.03), W, H], fill=ACCENT)
    elif layout == "badge":
        # 明るい地に色の枠。イラストは丸いバッジの中
        img = Image.new("RGB", (W, H), light(color, 0.9))
        d = ImageDraw.Draw(img)
        bw = int(W * 0.018)
        d.rounded_rectangle([bw, bw, W - bw, H - bw], radius=int(H * 0.06), outline=color, width=bw)
        if sq:
            isz = int(W * 0.42)
            plate(d, kind, (W - pad - isz, pad, W - pad, pad + isz), color, ring=ACCENT)
            text_block(d, lines, "", (pad, pad + isz + int(H * 0.02), W - pad, H - pad), H, dk, color, "#ffffff")
        else:
            isz = int(H * 0.62)
            plate(d, kind, (W - pad - isz, (H - isz) / 2, W - pad, (H + isz) / 2), color, ring=ACCENT)
            text_block(d, lines, sub, (pad + bw, pad, W - pad * 2 - isz, H - pad), H, dk, color, "#ffffff", big=0.23)
    elif layout == "mirror":
        # 2色にななめに分けて、イラストは左、文字は右
        img = Image.new("RGB", (W, H), color)
        d = ImageDraw.Draw(img)
        if sq:
            d.polygon([(0, H * 0.55), (W, H * 0.38), (W, H), (0, H)], fill=dk)
            isz = int(W * 0.42)
            plate(d, kind, (pad, int(H * 0.06), pad + isz, int(H * 0.06) + isz), color, shape=None)
            text_block(d, lines, "", (pad, int(H * 0.56), W - pad, H - int(H * 0.07)), H, "#ffffff", ACCENT, dk, align="right")
        else:
            d.polygon([(W * 0.42, 0), (W, 0), (W, H), (W * 0.32, H)], fill=dk)
            isz = int(H * 0.58)
            plate(d, kind, (pad, (H - isz) / 2, pad + isz, (H + isz) / 2), color, shape=None)
            text_block(d, lines, sub, (int(W * 0.42) + pad // 2, pad, W - pad, H - pad), H, "#ffffff", ACCENT, dk, big=0.22)
        d.rectangle([0, H - int(H * 0.03), W, H], fill=ACCENT)
    elif layout == "marker":
        # 濃い地に水玉。文字は1行ずつ色の帯（マーカー）の上
        bg = dark(color, 0.55)
        img = Image.new("RGB", (W, H), bg)
        d = ImageDraw.Draw(img)
        dot = mix(bg, "#ffffff", 0.08)
        step = int(W * 0.05)
        for yy in range(0, H + step, step):
            for xx in range(0, W + step, step):
                ox = step // 2 if (yy // step) % 2 else 0
                r = step * 0.12
                d.ellipse([xx + ox - r, yy - r, xx + ox + r, yy + r], fill=dot)
        if sq:
            isz = int(W * 0.4)
            plate(d, kind, (W - pad - isz, pad, W - pad, pad + isz), color, ring="#ffffff")
            text_block(d, lines, "", (pad, pad + isz + int(H * 0.03), W - pad, H - pad), H, "#ffffff", ACCENT, bg, band=color)
        else:
            isz = int(H * 0.5)
            plate(d, kind, (W - pad - isz, (H - isz) / 2, W - pad, (H + isz) / 2), color, ring="#ffffff")
            text_block(d, lines, sub, (pad, pad, W - pad * 2 - isz, H - pad), H, "#ffffff", ACCENT, bg, band=color, big=0.2)
    elif layout == "circle":
        # 上から下へのグラデーションに、大きな円（はみ出す）とイラスト
        img = Image.new("RGB", (W, H), color)
        d = ImageDraw.Draw(img)
        bot = dark(color, 0.4)
        for y in range(H):
            d.line([(0, y), (W, y)], fill=mix(color, bot, y / H))
        cc = mix(color, "#ffffff", 0.18)
        if sq:
            r = W * 0.36
            d.ellipse([W * 0.5 - r, -r * 0.55, W * 0.5 + r, r * 1.45], fill=cc)
            isz = int(W * 0.4)
            plate(d, kind, ((W - isz) / 2, int(H * 0.05), (W + isz) / 2, int(H * 0.05) + isz), cc, shape=None)
            text_block(d, lines, "", (pad, int(H * 0.55), W - pad, H - int(H * 0.07)), H, "#ffffff", ACCENT, dk, align="center")
        else:
            r = H * 0.62
            d.ellipse([-r * 0.45, H / 2 - r, r * 1.55, H / 2 + r], fill=cc)
            d.arc([-r * 0.45, H / 2 - r, r * 1.55, H / 2 + r], 270, 90, fill=ACCENT, width=int(H * 0.02))
            isz = int(H * 0.56)
            plate(d, kind, (r * 0.55 - isz / 2, (H - isz) / 2, r * 0.55 + isz / 2, (H + isz) / 2), cc, shape=None)
            text_block(d, lines, sub, (int(r * 1.55) + pad // 2, pad, W - pad, H - pad), H, "#ffffff", ACCENT, dk, big=0.22)
    elif layout == "emphasis":
        # 最後の行（数字など）をいちばん大きく黄色で。イラストは小さく角に
        img = Image.new("RGB", (W, H), dk)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, int(W * 0.025), H], fill=ACCENT)
        isz = int(min(W, H) * (0.3 if sq else 0.34))
        plate(d, kind, (W - pad - isz, pad * 0.7, W - pad, pad * 0.7 + isz), color, shape="round")
        top = pad * 0.7 + isz + int(H * 0.02) if sq else pad
        right = W - pad if sq else W - pad * 2 - isz
        text_block(d, lines, "" if sq else sub, (pad, top, right, H - pad), H, "#ffffff", color, "#ffffff",
                   big=0.2, last_fill=ACCENT, last_scale=1.45)
    elif layout == "stripe":
        # 上下に太い色帯、まん中が白地。文字は真ん中、イラストは帯の上に重ねる
        img = Image.new("RGB", (W, H), "#ffffff")
        d = ImageDraw.Draw(img)
        bh = int(H * 0.16)
        d.rectangle([0, 0, W, bh], fill=color)
        d.rectangle([0, H - bh, W, H], fill=color)
        d.rectangle([0, H - bh, W, H - bh + int(H * 0.02)], fill=ACCENT)
        isz = int(H * (0.34 if sq else 0.42))
        plate(d, kind, (W - pad - isz, bh * 0.4, W - pad, bh * 0.4 + isz), dk, ring="#ffffff")
        if sq:
            text_block(d, lines, "", (pad, bh * 0.4 + isz + int(H * 0.02), W - pad, H - bh - int(H * 0.03)), H, dk, color, "#ffffff")
        else:
            text_block(d, lines, sub, (pad, bh + int(H * 0.04), W - pad * 2 - isz, H - bh - int(H * 0.04)), H, dk, color,
                       "#ffffff", big=0.22)
    elif layout == "ticket":
        # 地の上に白いカード（チケット風）を置き、左の色の欄にイラスト
        img = Image.new("RGB", (W, H), color)
        d = ImageDraw.Draw(img)
        for i in range(0, W + H, int(W * 0.03)):
            d.line([(i, 0), (i - H, H)], fill=mix(color, "#000000", 0.08), width=2)
        m = int(min(W, H) * 0.07)
        d.rounded_rectangle([m, m, W - m, H - m], radius=int(H * 0.05), fill="#ffffff")
        if sq:
            sh = int(H * 0.42)
            d.rounded_rectangle([m, m, W - m, sh], radius=int(H * 0.05), fill=dk)
            d.rectangle([m, sh - int(H * 0.05), W - m, sh], fill=dk)
            isz = int((sh - m) * 0.85)
            plate(d, kind, ((W - isz) / 2, m + (sh - m - isz) / 2, (W + isz) / 2, m + (sh - m + isz) / 2), dk, shape=None)
            for xx in range(m + 10, W - m, int(W * 0.04)):
                d.line([(xx, sh + 8), (xx + int(W * 0.02), sh + 8)], fill="#c8d0d8", width=4)
            text_block(d, lines, "", (m * 2, sh + int(H * 0.04), W - m * 2, H - m * 2), H, dk, color, "#ffffff")
        else:
            sw = int(W * 0.34)
            d.rounded_rectangle([m, m, sw, H - m], radius=int(H * 0.05), fill=dk)
            d.rectangle([sw - int(H * 0.05), m, sw, H - m], fill=dk)
            for yy in range(m + 10, H - m, int(H * 0.06)):
                d.line([(sw + 10, yy), (sw + 10, yy + int(H * 0.03))], fill="#c8d0d8", width=5)
            isz = int(min(sw - m, H - m * 2) * 0.8)
            plate(d, kind, ((m + sw - isz) / 2, (H - isz) / 2, (m + sw + isz) / 2, (H + isz) / 2), dk, shape=None)
            text_block(d, lines, sub, (sw + m, m * 2, W - m * 2, H - m * 2), H, dk, color, "#ffffff", big=0.22)
    return img.resize((w, h), Image.LANCZOS)


def layout_for_index(i):
    """記事の順番から柄を決める（隣どうしが同じ柄にならないよう、順番を混ぜて回す）"""
    order = ["split", "badge", "emphasis", "mirror", "ticket", "center", "marker", "stripe", "circle", "classic"]
    return order[i % len(order)]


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
        # 柄：front matter の thumb_layout があればそれ、なければ記事の順番で回す（隣の記事と同じ柄にならない）
        layout = fm.get("thumb_layout") or layout_for_index(n)
        render(480, 480, lines, sub, color, fm.get("thumb_icon", ""), layout).save(os.path.join(OUT, slug + "-sq.png"), optimize=True)
        render(1200, 630, lines, sub, color, fm.get("thumb_icon", ""), layout).save(os.path.join(OUT, slug + ".png"), optimize=True)
        print("作成:", slug, layout)
        n += 1
    print(n, "件")


if __name__ == "__main__":
    sys.exit(main())
