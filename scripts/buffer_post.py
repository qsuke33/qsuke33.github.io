#!/usr/bin/env python3
"""X と Threads に、画像つきで今すぐ投稿する（Buffer API。認証は環境で自動付与）。

使い方：
  python3 scripts/buffer_post.py <X用の本文ファイル> [--threads <Threads用の本文ファイル>]
      [--image <画像URL>] [--alt "画像の説明"] [--at <予約日時UTC>] [--dry]

- 本文は X の重み付き文字数（日本語2・URL 23）で 280 以内か確かめてから投稿する。
- --threads を省くと、X と同じ本文を Threads にも出す（Threads はハッシュタグ1つまで）。
- --image は https://qsuke33.com/... の画像。公開されるまで（200 が返るまで）最大5分待つ。
  画像は scripts/sns_card.py で作るか、記事のサムネ・写真（assets/...）を使う。
- --dry は文字数の確認だけで投稿しない。
"""
import argparse
import json
import re
import subprocess
import sys
import time

X_CH = "6b0819058541f09ecbae4815"
THREADS_CH = "6b10c1d58541f09ecb2774eb"


def weight(t):
    t = re.sub(r"https?://\S+", "x" * 23, t)
    return sum(1 if ord(c) < 0x1100 else 2 for c in t)


def gql(query, variables):
    r = subprocess.run(
        ["curl", "-s", "https://api.buffer.com", "-H", "Content-Type: application/json",
         "-d", json.dumps({"query": query, "variables": variables})],
        capture_output=True, text=True)
    return r.stdout


def wait_live(url):
    for _ in range(30):
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{content_type}", url],
                           capture_output=True, text=True)
        code, _, ctype = r.stdout.partition(" ")
        if code == "200" and ctype.startswith("image/"):
            return True
        time.sleep(10)
    return False


def post(ch, text, image, alt, at=None):
    q = ("mutation($i:CreatePostInput!){createPost(input:$i){"
         "... on PostActionSuccess{post{id status}} ... on MutationError{message}}}")
    i = {"text": text, "channelId": ch, "schedulingType": "automatic", "mode": "shareNow"}
    if at:
        i["mode"] = "customScheduled"
        i["dueAt"] = at
    if image:
        i["assets"] = [{"image": {"url": image, "metadata": {"altText": alt or "投稿の画像"}}}]
    return gql(q, {"i": i})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text_file")
    ap.add_argument("--threads")
    ap.add_argument("--image")
    ap.add_argument("--alt", default="")
    ap.add_argument("--at", help="予約日時（例 2026-12-18T11:00:00.000Z）。省くと今すぐ投稿")
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    xt = open(a.text_file, encoding="utf-8").read().strip()
    tt = open(a.threads, encoding="utf-8").read().strip() if a.threads else xt
    w = weight(xt)
    print("X の文字数:", w)
    if w > 280:
        sys.exit("280 を超えています。短くしてください")
    if len(re.findall(r"#\S+", tt)) > 1:
        sys.exit("Threads 用の本文はハッシュタグを1つにしてください（--threads で別の本文を渡す）")
    if a.image and not wait_live(a.image):
        sys.exit("画像が公開されていません: " + a.image)
    if a.dry:
        print("確認のみ（投稿していません）")
        return
    print("X:", post(X_CH, xt, a.image, a.alt, a.at))
    print("Threads:", post(THREADS_CH, tt, a.image, a.alt, a.at))


if __name__ == "__main__":
    main()
