"""新しい・直した・消したページを IndexNow で検索エンジンに知らせる（2026-12-26 オーナー「1〜3をゴー」）。

Bing（Copilot が使う）などに、公開したことをすぐ伝える仕組み。会員登録も費用もいらない。
ふだんは .github/workflows/indexnow.yml が、main への push のたびに、Cloudflare の公開が終わってから実行する。
鍵（ルートの <32文字>.txt）は公開してよいもの。消すと受け付けられなくなる。

使い方:
  python3 scripts/indexnow.py <前のコミット> <新しいコミット>  … 変わったページだけ送る
  python3 scripts/indexnow.py --all                            … サイトマップの全ページを送る
  どちらも --dry を付けると、送らずに対象のURLだけ表示する
Google は IndexNow に参加していない（Google には sitemap.xml で伝わる）。
"""
import glob, json, os, re, subprocess, sys, time, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "qsuke33.com"
BASE = f"https://{HOST}"
UA = {"User-Agent": "Mozilla/5.0 (compatible; qsuke33-indexnow/1.0)"}


def git(*a):
    return subprocess.run(["git", "-C", ROOT, "-c", "core.quotepath=off", *a], stdout=subprocess.PIPE, encoding="utf-8", check=True).stdout


def key():
    ks = [os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, "*.txt"))
          if re.fullmatch(r"[0-9a-f]{32}\.txt", os.path.basename(p))]
    if len(ks) != 1:
        sys.exit("IndexNow の鍵ファイルが1つに決まりません")
    return ks[0]


def page_url(path, text):
    """リポジトリのファイル → 公開URL。ページでないもの（部品・画像・スクリプトなど）は None。"""
    m = re.fullmatch(r"_posts/(\d{4})-(\d\d)-(\d\d)-(.+)\.(?:md|html)", path)
    if m:
        return f"{BASE}/posts/{m[1]}/{m[2]}/{m[3]}/{m[4]}/"
    if path == "index.html":
        return BASE + "/"
    if re.fullmatch(r"(?:money/|tools/)?[^/_]+\.(?:md|html)", path) and text.startswith("---"):
        m = re.search(r"^permalink:\s*[\"']?(/\S*?/)[\"']?\s*$", text.split("---", 2)[1], re.M)
        return BASE + m[1] if m else None
    return None


def changed(old, new):
    """(公開中のはずのURL, 消したURL)"""
    live, gone = [], []
    for line in git("diff", "--name-status", "--no-renames", old, new).splitlines():
        st, path = line.split("\t", 1)
        if not path.endswith((".md", ".html")):
            continue
        text = git("show", f"{old if st == 'D' else new}:{path}")
        u = page_url(path, text)
        if not u:
            continue
        (gone if st == "D" else live).append(u)
        if path.startswith("_posts/") and st in "AD":  # 記事が増減したら一覧も変わる
            live += [BASE + "/", BASE + ("/money/" if re.search(r"^section:\s*money", text, re.M) else "/reviews/")]
    return list(dict.fromkeys(live)), [u for u in dict.fromkeys(gone) if u not in live]


def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # つながらない
        return 0, str(e)


def send(urls):
    k = key()
    code, body = get(f"{BASE}/{k}.txt")
    print("鍵ファイル:", code)
    if code == 200 and body.strip() != k:
        sys.exit("公開中の鍵ファイルの中身がちがいます")
    if code == 404:
        sys.exit("鍵ファイルがまだ公開されていません")
    data = json.dumps({"host": HOST, "key": k, "keyLocation": f"{BASE}/{k}.txt", "urlList": urls}).encode()
    for i in range(3):
        req = urllib.request.Request("https://api.indexnow.org/indexnow", data=data,
                                     headers={**UA, "Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                code, msg = r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            code, msg = e.code, e.read().decode("utf-8", "replace")
        except Exception as e:
            code, msg = 0, str(e)
        print(f"IndexNow の返事: {code} {msg[:300]}")
        if code in (200, 202):  # 200＝受付、202＝受付（鍵はこれから確認）
            print(f"::notice title=IndexNow::{len(urls)}ページを送信、返事 {code}")
            return
        if code in (400, 422):  # 送り直しても変わらない
            break
        time.sleep(20 * (i + 1))
    sys.exit("IndexNow に受け付けられませんでした")


def main():
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--all" in sys.argv:
        code, xml = get(BASE + "/sitemap.xml")
        live, gone = re.findall(r"<loc>\s*(\S+?)\s*</loc>", xml), []
        if not live:
            sys.exit(f"サイトマップを読めません（{code}）")
    else:
        if len(args) != 2:
            sys.exit(__doc__)
        live, gone = changed(*args)
        if not dry:  # 未来の日付などで公開されていないページは送らない
            live = [u for u in live if get(u)[0] != 404]
    urls = live + gone
    print(f"対象 {len(urls)}ページ"); [print(" ", u) for u in urls]
    if urls and not dry:
        send(urls)


if __name__ == "__main__":
    main()
