#!/usr/bin/env python3
"""記事を書き直したとき、金額・期限・条件・出典・リンク・広告が落ちていないかを、直す前（git の版）と照らし合わせる。
使い方： python3 scripts/check_rewrite.py _posts/<記事>.md [比べる版（既定 origin/main）]
「なくなった」に出たものは、言いかえ（276万円→2,760,000円 など）か、わざと削ったものかを1つずつ確かめる。図の中の文字は見ない。
"""
import re, subprocess, sys
p = sys.argv[1]; ref = sys.argv[2] if len(sys.argv) > 2 else "origin/main"
old = subprocess.run(["git", "show", f"{ref}:{p}"], capture_output=True, text=True, check=True).stdout
new = open(p, encoding="utf-8").read()
body = lambda t: t.split("---\n", 2)[2]
def nums(t):
    t = re.sub(r"\{[%{].*?[%}]\}|https?://\S+|/assets/\S+|width:\d+%", "", body(t))
    return set(re.findall(r"[0-9０-９][0-9,.]*(?:万円|億円|円|%|％|倍|年|月|日|か月|歳|自治体|ポイント|枚|回|件)?", t))
links = lambda t: set(re.findall(r'href="(https?://[^"]+)"|\((https?://[^)]+)\)|post_url ([\w-]+)|\'(/[\w/-]+/)\'', body(t)))
flat = lambda s: {x for t in s for x in t if x}
ids = lambda t: set(re.findall(r'id="([\w-]+)"|\{:?\s*#([\w-]+)', body(t)))
def count(t):
    t = re.sub(r'<p class="note">.*?</p>', "", body(t), flags=re.S)
    f = "".join(re.findall(r"<details.*?</details>", t, re.S))
    def c(x):
        x = re.sub(r"\{[%{:].*?\}|!\[[^\]]*\]\([^)]*\)|<[^>]+>", "", x, flags=re.S); x = re.sub(r"\]\([^)]*\)", "]", x)
        return len(re.sub(r"[\s#*|\-\[\]!`>]", "", x))
    return c(t) - c(f), c(f), len(re.findall(r"!\[|<img", t))
inc = lambda t: sorted(re.findall(r"include (\S+)", body(t)))
print("なくなった数字:", sorted(nums(old) - nums(new)) or "なし")
print("増えた数字　　:", sorted(nums(new) - nums(old)) or "なし")
print("なくなったリンク:", sorted(flat(links(old)) - flat(links(new))) or "なし")
print("なくなった目印（#）:", sorted(flat(ids(old)) - flat(ids(new))) or "なし", "← ほかのページからのリンク先かも")
print("広告など（前→後）:", inc(old), "→", inc(new))
for n, t in (("前", old), ("後", new)):
    a, b, c = count(t); print(f"{n}：最初に見える文字 {a}／たたんだ文字 {b}／本文の画像 {c}")
