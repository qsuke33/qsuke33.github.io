# 記事の書き直し（図面の絵柄・読みやすい長さ）の進み具合

オーナー 2026-12-28「断然Aの方向で。…無理に増やさず、無理に減らさずって感じで。古すぎて誰も読まなそうな記事以外、全修正でGO」。1日3本。終わったら日付を書いて `済` にする。
全35本（お金28・レビュー7）のうち、直すのは31本、直さないのは4本（2026-12-28 時点。その後に出た新しい記事は、最初からこの形で書く）。

| 予定 | 記事（_posts/） | 状態 | 使った描き方 |
|---|---|---|---|
| 12/28 | 2026-12-18-gensen-choshuhyo-mikata | 済 12/28 | 積み重ね＋詳細図、部品番号、段つきの軸 |
| 12/29 | 2026-12-19-zeisei-kaisei-taiko-2027 | 済 12/29 | 工程表（年の帯）、分解図（2割を抜き取る）、立面図（家の高さ） |
| 12/29 | 2026-12-03-fukugyo-20man-rule | 済 12/29 | 限界ゲージ、配管図（弁）、寸法の取り方 |
| 12/29 | 2026-12-07-nisa-sbi-rakuten | 済 12/29 | 対称図、横棒（1枚で2社）、届け出の期間の帯 |
| 12/30 | 2026-12-25-nisa-nenshi-yarukoto | まだ | |
| 12/30 | 2026-12-03-iryohi-kojo-yarikata | まだ | |
| 12/30 | 2026-12-24-ideco-kakutei-shinkoku | まだ | |
| 12/31 | 2026-12-18-nenkaihi-muryo-card | まだ | |
| 12/31 | 2026-12-22-kodomo-nisa | まだ | |
| 12/31 | 2026-12-05-ideco-jogen-hikiage | まだ | |
| 1/1 | 2026-12-05-nenshu400-tedori | まだ | |
| 1/1 | 2026-12-20-pc-denkidai | まだ | |
| 1/1 | 2026-12-18-kabunushi-yutai-moraikata | まだ | |
| 1/2 | 2026-12-03-furusato-onestop-kakuteishinkoku | まだ（1/1 の予約ずみの直しが公開されてから） | |
| 1/2 | 2026-12-05-furusato-nenmatsu | まだ（同上） | |
| 1/2 | 2026-12-22-nenmatsu-koteihi-minaoshi | まだ（「年末年始に」を、いつ読んでも古くない言い方に） | |
| 1/3 | 2026-11-28-rakuten-keizaiken | まだ | |
| 1/3 | 2026-11-28-rakuten-tsushinhi | まだ | |
| 1/3 | 2026-11-27-shisan-4000man | まだ | |
| 1/4 | 2026-12-11-welkatsu-toushi-point | まだ | |
| 1/4 | 2026-12-11-teppay-jre-bank | まだ | |
| 1/4 | 2026-12-07-nenshu400-jutaku-loan | まだ | |
| 1/5 | 2026-12-07-jutaku-loan-full-loan-toushi | まだ | |
| 1/5 | 2026-12-18-bambu-a1-mini | まだ | |
| 1/5 | 2026-12-20-tapo-p110m | まだ | |
| 1/6 | 2026-12-02-lg-40u990a | まだ | |
| 1/6 | 2026-12-15-bambu-petg-matte | まだ | |
| 1/6 | 2026-11-30-boox-picco | まだ | |
| 1/7 | 2026-12-27-rakuten-rebates | まだ（1/6 の予約ずみの直しが公開されてから） | |
| 1/7 | 2026-11-29-xiaomi-monitor-light | まだ | |
| 1/7 | 2026-11-28-filament-case | まだ | |

## 直さない記事（消さずにそのまま残す）
| 記事 | 理由 |
|---|---|
| 2026-12-27-amazon-hatsuuri | 1/7 で終わるセール。1/8 に「2027年は終了」と書き足してエントリーのボタンを外す。そのとき「私が買って使っている物」の節（12/29 追加）も、初売りの言い方を外すか、節ごと見直す |
| 2026-12-27-apple-hatsuuri-rebates | エントリーが 1/1 で終わる。1/6 の「今年は終了」の書き足しだけする |
| 2026-12-05-ideco-nenmatsu-chosei | 2026年分の年末調整が終わり、次に読まれるのは秋 |
| 2026-12-07-jutaku-loan-kojo-nenmatsu | 同上 |
- 下の2本は、2027年10月ごろに新しい年分へ直すときに、この形へそろえる。

## 1日分の手順
1. `git pull`。この表の上から、その日の3本（遅れていれば「まだ」の上から3本）。
2. 記事を読み、CLAUDE.md「記事の読みやすさと絵」と README.md のとおり直す。期限・金額・制度は、その日の時点で古くなっていないか公式ページで確かめる（変わっていたら直す）。
3. 図は記事ごとに描き方を変える（上の表の「使った描き方」を見て、続けて同じものにしない）。
4. `python3 scripts/check_rewrite.py _posts/<記事>.md`。なくなったものは1つずつ理由を確かめる。
5. `last_modified_at` をその日にする。この表を更新する。
6. 確認：`~/zumen-tools/build.sh . /tmp/site`（公開と同じ版の Jekyll で組む）→ `python3 scripts/check_links.py /tmp/site`（切れたリンク0件）→ `node ~/zumen-tools/shot.mjs /tmp/site /posts/…/ /tmp/s/a` でスマホ幅の画像を撮って、はみ出し・図の文字・たたむ所を見る。
7. main に push → `gh api repos/qsuke33/qsuke33.github.io/commits/<コミット>/check-runs` で「Cloudflare Pages」が success → クラウドのブラウザで公開ページを開いて見る。作業ブランチの確認用ページは作られない設定なので、当てにしない。
