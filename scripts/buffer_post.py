#!/usr/bin/env python3
"""X と Threads に、画像つきで今すぐ投稿する（Buffer API。認証は環境で自動付与）。

使い方：
  python3 scripts/buffer_post.py <X用の本文ファイル> [--threads <Threads用の本文ファイル>]
      [--image <画像URL>] [--alt "画像の説明"] [--at <予約日時UTC>] [--dry] [--no-retry]
  python3 scripts/buffer_post.py --retry-only [--dry]

- 本文は X の重み付き文字数（日本語2・URL 23）で 280 以内か確かめてから投稿する。
- --threads を省くと、X と同じ本文を Threads にも出す（Threads はハッシュタグ1つまで）。
- --image は https://qsuke33.com/... の画像。公開されるまで（200 が返るまで）最大5分待つ。
  画像は scripts/sns_card.py で作るか、記事のサムネ・写真（assets/...）を使う。
- --dry は文字数の確認だけで投稿しない（--retry-only と一緒なら、出し直す対象を表示するだけ）。
- 投稿の前に、直近13時間に Buffer で失敗（error）した投稿を、1回だけ出し直す（--no-retry で止める）。
  --retry-only は出し直しだけをする。同じ本文がもう出ている・予約や送信中のとき、2回失敗しているときは出し直さない。
"""
import argparse
import json
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

ORG = "6b07b7ef5098443dec12c68e"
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


def text_key(t):
    """同じ本文かを比べるための形。Threads は送信後にハッシュタグの # が消えるので、# と空白は無視する。"""
    return re.sub(r"[#＃\s]", "", t or "")


def to_time(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def pick_failed(posts, now, hours=13):
    """失敗した投稿のうち、1回だけ出し直してよいものを選ぶ。"""
    groups = {}
    for p in posts:
        groups.setdefault((p["channelId"], text_key(p["text"])), []).append(p)
    out = []
    for (ch, _), ps in groups.items():
        failed = [p for p in ps if p["status"] == "error"]
        if ch not in (X_CH, THREADS_CH) or len(failed) != 1 or len(ps) != 1:
            continue  # もう出ている・予約中・送信中、または出し直しても失敗した
        due = to_time(failed[0].get("dueAt"))
        if due and now - timedelta(hours=hours) <= due <= now:
            out.append(failed[0])
    return out


def retry_failed(dry=False):
    """失敗した投稿を出し直す。ここで何か起きても、本来の投稿は止めない。"""
    now = datetime.now(timezone.utc)
    q = ("query($i:PostsInput!){posts(first:100,input:$i){pageInfo{hasNextPage} edges{node{"
         "id text status channelId dueAt assets{source ... on ImageAsset{image{altText}}}}}}}")
    start = (now - timedelta(hours=48)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    i = {"organizationId": ORG, "sort": [{"field": "dueAt", "direction": "desc"}],
         "filter": {"channelIds": [X_CH, THREADS_CH], "startDate": start,
                    "status": ["error", "sent", "scheduled", "sending"]}}
    raw = gql(q, {"i": i})
    try:
        data = json.loads(raw)["data"]["posts"]
        posts = [e["node"] for e in data["edges"]]
        if data["pageInfo"]["hasNextPage"]:
            print("出し直し：投稿が多く全部は確かめられないため、今回は出し直しません")
            return
        targets = pick_failed(posts, now)
    except (ValueError, KeyError, TypeError) as e:
        print("出し直し：Buffer の投稿一覧を読めませんでした", repr(e), raw[:300])
        return
    if not targets:
        print("出し直し：対象なし")
    for p in targets:
        name = "X" if p["channelId"] == X_CH else "Threads"
        a = (p.get("assets") or [None])[0] or {}
        head = p["text"][:30].replace("\n", " ")
        if dry:
            print(f"出し直しの対象（{name}）:", head)
            continue
        print(f"出し直し（{name}）:", head,
              post(p["channelId"], p["text"], a.get("source"), (a.get("image") or {}).get("altText")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text_file", nargs="?")
    ap.add_argument("--threads")
    ap.add_argument("--image")
    ap.add_argument("--alt", default="")
    ap.add_argument("--at", help="予約日時（例 2026-12-18T11:00:00.000Z）。省くと今すぐ投稿")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--retry-only", action="store_true", help="失敗した投稿の出し直しだけをする")
    ap.add_argument("--no-retry", action="store_true", help="失敗した投稿を出し直さない")
    a = ap.parse_args()
    if a.retry_only:
        retry_failed(a.dry)
        return
    if not a.text_file:
        ap.error("本文のファイルを指定してください（出し直しだけなら --retry-only）")
    xt = open(a.text_file, encoding="utf-8").read().strip()
    tt = open(a.threads, encoding="utf-8").read().strip() if a.threads else xt
    w = weight(xt)
    print("X の文字数:", w)
    if w > 280:
        sys.exit("280 を超えています。短くしてください")
    if len(re.findall(r"#\S+", tt)) > 1:
        sys.exit("Threads 用の本文はハッシュタグを1つにしてください（--threads で別の本文を渡す）")
    if a.dry:
        print("確認のみ（投稿していません）")
        return
    if a.image and not wait_live(a.image):
        sys.exit("画像が公開されていません: " + a.image)
    if not a.no_retry:
        retry_failed()
    print("X:", post(X_CH, xt, a.image, a.alt, a.at))
    print("Threads:", post(THREADS_CH, tt, a.image, a.alt, a.at))


if __name__ == "__main__":
    main()
