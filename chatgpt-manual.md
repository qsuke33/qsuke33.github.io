---
layout: page
title: "ChatGPT 完全活用マニュアル（2026年12月版）"
description: "ChatGPT（チャットジーピーティー）を、はじめての人から上級者まで使いこなすための非公式マニュアル。プランと料金、モデルの選び方、頼み方のコツ、画像、音声、メモリ、プロジェクト、アプリ連携、ChatGPT Work、dot、スケジュールタスク、Codex、API、安全設定まで、2026年12月時点の公式情報をもとに35章でまとめました。"
permalink: /chatgpt-manual/
date: 2026-12-17
updated: 2026-12-17
image: /assets/images/thumbs/chatgpt-manual.png
thumb: /assets/images/thumbs/chatgpt-manual-sq.png
reading: true
---

<div class="manual" markdown="1">

はじめてChatGPTを触る人が最初の会話をするところから、資料づくりを任せる、常駐のアシスタント「dot」を育てる、定期作業を自動で回す、プログラムを書かせるところまで。2026年12月時点の公式情報をもとに、初級・中級・上級の3段階と共通編、35章にまとめました。

<p class="manual-meta">書いた人：<a href="{{ '/profile/' | relative_url }}">qsuke33</a>（資格のない会社員。ChatGPTを使っている個人の立場で書いています）<br>情報の基準日：2026年12月17日（最終更新：{{ page.updated | date: '%Y年%-m月%-d日' }}）／ 公式ヘルプ・公式発表をもとにした非公式まとめです。OpenAI社の公式文書ではありません。</p>

<div class="manual-guide" markdown="1">
**どこから読む？**

- **はじめて使う人**：[初級編](#part1)（1〜10章）を上から順に
- **毎日使っているけれど、もっと活用したい人**：[中級編](#part2)（11〜19章）
- **仕事を任せたい・自動化したい・プログラムを書く人**：[上級編](#part3)（20〜27章）
- **昔のChatGPTを知っている人**：まず[終わった機能・変わった機能](#ch31)を
- **困ったとき・調べたいとき**：[困りごとQ&A](#ch32)、[目的別レシピ](#ch33)、[用語集](#ch34)
</div>

<nav class="manual-toc" id="toc" aria-label="目次" markdown="1">
**目次**

<p class="toc-part">初級編：まず使ってみる</p>

1. [このマニュアルについて](#ch1)
2. [ChatGPTとは：2026年12月の全体像](#ch2)
3. [始め方：アカウント・言語・アプリ](#ch3)
4. [プランと料金の選び方](#ch4)
5. [画面の見方とモデルの選び方](#ch5)
6. [頼み方の基本：公式の7つのコツ](#ch6)
7. [ファイル・画像・音声ファイルを渡す](#ch7)
8. [Web検索とディープリサーチ](#ch8)
9. [画像を作る・直す（ChatGPT Images）](#ch9)
10. [音声で話す・スマホで使う](#ch10)

<p class="toc-part">中級編：自分用に育てる</p>

{:start="11"}
11. [使用量・上限・クレジットのしくみ](#ch11)
12. [パーソナライズとメモリ](#ch12)
13. [プロジェクトでテーマごとに分ける](#ch13)
14. [一時チャット・検索・アーカイブ・ロック](#ch14)
15. [スペース・スライド・ページ](#ch15)
16. [アプリとプラグイン：普段のサービスとつなぐ](#ch16)
17. [Excel・Googleスプレッドシート・Slack・Teams](#ch17)
18. [学ぶ・暮らしに使う機能](#ch18)
19. [デスクトップアプリを使いこなす](#ch19)

<p class="toc-part">上級編：任せる・自動化する・作る</p>

{:start="20"}
20. [ChatGPT Work：仕事を丸ごと任せる](#ch20)
21. [dot：常駐するあなた専用のアシスタント](#ch21)
22. [スケジュールタスクで定期作業を自動化](#ch22)
23. [ブラウザ操作とSkydive](#ch23)
24. [Codex：プログラムを書かせる](#ch24)
25. [カスタムGPTの今と移行先](#ch25)
26. [API 入門（開発者向け）](#ch26)
27. [プロンプト上級テクニック](#ch27)

<p class="toc-part">共通：困ったとき・調べたいとき</p>

{:start="28"}
28. [使用量を長持ちさせるコツ](#ch28)
29. [安全・プライバシーの設定](#ch29)
30. [アカウントを守る・管理する](#ch30)
31. [終わった機能・変わった機能](#ch31)
32. [よくある困りごとQ&A](#ch32)
33. [目的別レシピ早見表](#ch33)
34. [用語集](#ch34)
35. [参考リンク（公式）](#ch35)
</nav>

<h2 class="part-head" id="part1">初級編：まず使ってみる</h2>

### 1. このマニュアルについて {#ch1}

- **対象**：はじめてChatGPTを使う人から、仕事で毎日使っている人、プログラムを書く人まで
- **読み方**：初級編は上から順に。中級・上級は必要な章だけ読んでも分かるように書いています
- **基準日**：2026年12月17日時点の公式ヘルプ・料金ページ・更新情報（Release notes）。2026年のChatGPTは変化がとても大きく、料金や画面の名前はこれからも変わる可能性があります
- **表記**：メニュー名は英語版の表記を使っています（日本語表示では訳が違う場合があります）
- **出典**：各章の最後に、確認した公式ページを載せています。公式ページで確かめられなかったことは書いていません

<p class="callout">このページは個人が書いた非公式のまとめです。最新・正確な情報は、必ず公式ページで確かめてください。</p>

### 2. ChatGPTとは：2026年12月の全体像 {#ch2}

ChatGPT（チャットジーピーティー）は、OpenAI（オープンエーアイ）社が作っているAIアシスタントです。質問に答えるだけでなく、**画像を作る、調べものをまとめる、スライドや表やWebページを作る、普段のアプリとつないで作業する、決まった時間に自動で動く、プログラムを書く**ところまでこなします。

#### 2026年の大きな変化

| 時期 | できごと |
| --- | --- |
| 1月16日 | 低価格の「Go」プランを発表（米国で月$8） |
| 4月26日 | 動画アプリ Sora（アプリ・Web）が終了 |
| 7月9日 | 長い作業を任せる「ChatGPT Work」が登場。チャット・Work・Codexが一つになった新デスクトップアプリも。グループチャットの新規作成は終了、ブラウザ Atlas の終了も発表（8月9日に終了） |
| 8月25日 | スケジュールタスクを刷新（無料プランでも3件まで） |
| 9月3日 | GPT-6 Astra を限定公開 |
| 9月11日 | カスタムGPTを将来終了し、プラグインへ移行する方針を発表 |
| 9月29日 | Pro に $500 の段階が登場、$200 の段階が復活。常駐アシスタント「dot」とスペースが登場 |
| 10月7日 | チャットに GPT-6 が登場（Plus以上は Sol、Free・Go は Luna） |
| 10月16日 | ChatGPT Slides（スライド作成）が登場 |
| 11月4日 | ChatGPT Images 2.6（GIF作成など） |
| 11月20日 | スペースが Plus（18歳以上）に展開 |
| 11月23日 | チャット向けの GPT-6.2 が Plus 以上に登場 |
| 12月2日 | dot が Plus（18歳以上・対象地域）に拡大。スマホアプリの新しい画面 |
| 12月11日 | GPT-6.3 Astra が登場。旧来の音声モード（Advanced Voice・Standard Voice）が終了し、GPT-Live に一本化 |
| 12月14日 | チャットとWorkが一つの画面に統合。Mac を操作する Skydive が登場。ChatGPT と Codex の使用量が共通の枠に |

#### いま選べる主なモデル（チャット）

モデル名は「世代（GPT-6.3 など）＋名前」の形です。名前は、軽い順に **Luna → Terra → Sol → Astra** と覚えると分かりやすいです。

| モデル | 位置づけ | 使えるプラン |
| --- | --- | --- |
| GPT-6.3 Astra | 手ごわい仕事向けの最上位（12月11日公開） | Plus 以上 |
| GPT-6.2 Sol | 性能と速さのバランス型 | Plus 以上 |
| GPT-6.1 Terra | 普段の仕事向け | 無料プランから |
| GPT-6 Luna | すばやい回答。Free・Go の標準 | 無料プランから |
| GPT-6 Pro など | Pro 専用の上位版 | Pro |

古いモデルは「Legacy（旧モデル）」のメニューに移り、順に終了しています（6月に GPT-5.2、GPT-4.5 が終了）。プランごとの細かい違いは4章、選び方は5章で説明します。

#### ChatGPTを使える場所

| 場所 | 内容 |
| --- | --- |
| Web（chatgpt.com） | ブラウザで使う基本の窓口 |
| デスクトップアプリ | Windows・Mac（Linux はプレビュー）。チャット・Work・Codex が一つに。内蔵ブラウザやPC操作も（19・23章） |
| スマホアプリ | iPhone・Android。アカウントを2つまで切り替え可能 |
| Excel・Googleスプレッドシート | サイドバーで表を作る・直す（17章） |
| Slack・Microsoft Teams | Business 以上で、@ChatGPT として呼び出す（17章） |
| Codex | プログラムを書く人向け（24章） |
| dot | 会話の外でも動き続ける常駐アシスタント（21章） |

<p class="src">出典：<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">ChatGPT Release Notes</a>／<a href="https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt">Choosing a model in ChatGPT</a>／<a href="https://openai.com/index/introducing-chatgpt-go/">Introducing ChatGPT Go</a>／<a href="https://openai.com/index/chatgpt-for-your-most-ambitious-work">ChatGPT Work の発表</a></p>

### 3. 始め方：アカウント・言語・アプリ {#ch3}

1. **アカウントを作る**：ブラウザで chatgpt.com を開き、画面の案内に沿って登録します。まずは無料プランで十分です
2. **年齢の決まり**：13歳未満は使えません。13〜18歳は保護者の同意が必要です（30章）
3. **画面を日本語にする**：Web は左下のプロフィールアイコン → **Settings → General → Language**。スマホはサイドバーのプロフィールアイコン → **App → Language**。50以上の言語に対応しています
4. **アプリを入れる（任意）**：PCで本格的に使うならデスクトップアプリ、外出先ではスマホアプリ。どれも同じアカウントで会話が共有されます
5. **最初の設定を3つだけ**（どれも後から変えられます）
   - 「パーソナライズ」で、答え方の好みを伝える（12章）
   - 学習への利用の設定を確認（29章）
   - 2段階認証（MFA）をオンにする（30章）

日本は公式の対応国一覧に入っています。一覧にない国や地域から使うと、アカウントが止められることがあります。

<p class="src">出典：<a href="https://help.openai.com/en/articles/8313401-age-requirements-for-chatgpt">Age requirements</a>／<a href="https://help.openai.com/en/articles/8357869-how-to-change-your-language-setting-in-chatgpt">言語の変え方</a>／<a href="https://help.openai.com/en/articles/7947663-supported-countries">Supported countries</a>／<a href="https://chatgpt.com/download/">ダウンロード</a></p>

### 4. プランと料金の選び方 {#ch4}

**目安：まずは無料 → 安く少し多めに使うならGo → 毎日しっかり使うならPlus → 一日中・重い仕事ならPro。**

| プラン | 月額（米ドル） | 中身 |
| --- | --- | --- |
| Free | $0 | GPT-6.1 Terra・GPT-6 Luna など。Instantの文字のやりとりは無制限（乱用対策の範囲で）。ファイル・画像・音声・ディープリサーチ・メモリは少なめ。プロジェクトあり |
| Go | $8（米国。国によって価格が違う） | Free と同じモデルで、ツールつきの会話・アップロード・画像・音声が多め、メモリも長め。スケジュールタスクあり。広告が出る場合あり |
| Plus | $20 | GPT-6.3 Astra・GPT-6.2 Sol なども選べる。dot、スペース（18歳以上）、Codex、Sites、ディープリサーチ拡大、スケジュールタスク |
| Pro | $100・$200・$500 の3段階 | Plus のすべて＋Pro専用モデル、最大のディープリサーチ、Skydive、5時間ごとの上限なし、毎月のAPIクレジット。$500 は最速の「Ultrafast」つき |
| Business | 1人 $25（年払いなら $20）、2人から | 職場向け。管理機能、SSO。標準席の使用量は Plus と同じ。初期設定で内容を学習に使わない |
| Enterprise・Edu | 問い合わせ | 大企業・教育機関向け。監査ログ、データの保存場所の指定など |

- **日本円の価格は、公式ページで確認できませんでした。** 支払い画面で表示される金額を確かめてください
- 米国の小中高の先生は「ChatGPT for Teachers」を2027年6月まで無料で使えます（日本は対象外）
- 非営利団体は Business が最大75%引き

#### 知っておきたいこと

- **普段の会話（Instant）は、有料プランなら使用量に数えられません。** 考える時間を長くしたとき、音声、画像生成、Work、Codex が使用量を使います（11章）
- **上限に達したら**：Instantで新しい会話を始める、時間を待つ、上のプランにする、クレジットを買う、のどれかです
- **Pro の3段階**は使用量の多さが違います。音声（GPT-Live）は Plus で1日3時間まで、Pro $100 で15時間、Pro $200 で無制限です

<p class="src">出典：<a href="https://chatgpt.com/pricing/">ChatGPT Pricing</a>／<a href="https://learn.chatgpt.com/docs/pricing">料金と使用量（Codex・ChatGPT）</a>／<a href="https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus">What is ChatGPT Plus?</a>／<a href="https://openai.com/index/introducing-chatgpt-go/">Introducing ChatGPT Go</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（9月9日・9月29日）</a></p>

### 5. 画面の見方とモデルの選び方 {#ch5}

#### 画面の見方（Web）

- **左のサイドバー**：新しいチャット、検索、プロジェクト、スケジュール（Scheduled）、過去の会話。よく使う会話やプロジェクトはピン留めできます
- **真ん中の入力欄**：ここに頼みごとを書きます。**＋**ボタンからファイルの追加、ディープリサーチ、アプリの呼び出しなど
- **入力欄の上のモデル名**：クリックするとモデルと「考える深さ」を選べます
- **左下のプロフィールアイコン**：Settings（設定）、パーソナライズ、使用量の確認など

#### 「考える深さ」のスライダー（12月14日〜）

12月14日から、チャットとWorkが一つの画面になりました（Pro・Business から、Plus に順次。Enterprise はベータ）。モデル名をクリックすると出るスライダーで、**左端が Instant（すぐ答える）、右へ動かすほどよく考える**しくみです。

- **Instant**：普段の質問、言い換え、ちょっとした相談。有料プランなら使用量に数えない
- **Medium 以上**：スライド・Webサイト・ファイルの作成や編集、内蔵ブラウザの利用など、Work の動きはここから
- **最上位**：Pro では「Pro」という段階がある
- **稲妻マーク**：速さの切り替え（Standard／Fast、使えるプランでは Ultrafast）
- Free・Go は、入力欄の「Think（考える）／Think harder（もっと考える）」ボタンで深さを上げます

自動で深く考えるのを止めたいときは、**Settings → General → Higher Intelligence** をオフにします。

#### 最初の会話のコツ

まずは普段どおりの言葉で、やってほしいことを書くだけで大丈夫です。答えがいまいちなら、**「もっと短く」「表にして」「理由も」と続けて頼めば直してくれます。** 一回で完璧を目指さず、会話しながら仕上げるのが基本です。

<p class="src">出典：<a href="https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt">Bringing Chat and Work together</a>／<a href="https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt">Choosing a model</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（6月18日 ピン留め）</a></p>

### 6. 頼み方の基本：公式の7つのコツ {#ch6}

OpenAIの公式ヘルプが挙げているコツは次の7つです。

1. **役割を与える**：「あなたは小学校の先生です」「経理の担当者として」
2. **区切り記号を使う**：直してほしい文章は `"""` などで囲み、指示と分ける
3. **手順を分けて書く**：複雑な作業は「1. 要約 2. 問題点を3つ 3. 改善案」のように
4. **例を見せる**：ほしい形式や文体の見本を1〜数個つける
5. **はっきり、具体的に**：目的・読む人・長さ・前提を書く
6. **少しずつ直す**：出てきた答えを見て、指示を足していく
7. **口調を指定する**：「ていねいに」「親しみやすく」「ユーモアを入れて」

#### 悪い例とよい例

| 悪い例 | よい例 |
| --- | --- |
| 「メール書いて」 | 「取引先に、納期を1週間延ばしてほしいとお願いするメールを。ていねいに、5行以内で。理由は部品の入荷遅れ」 |
| 「この文章どう？」 | 「次の文章を、高校生にも分かるように直して。直した理由も箇条書きで。"""（本文）"""」 |
| 「旅行の計画」 | 「3月に家族4人（小学生2人）で2泊3日の京都。移動は電車、予算は宿込みで10万円。1日ごとの表にして」 |

<p class="src">出典：<a href="https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt">Prompt engineering best practices for ChatGPT</a></p>

### 7. ファイル・画像・音声ファイルを渡す {#ch7}

入力欄の **＋** から、PDF・Word・Excel・CSV・画像などを渡せます。画像なら「この写真の植物は？」「このグラフを説明して」、表なら「集計して」「グラフにして」と頼めます。

- **音声ファイル**：10月6日から、有料プランで音声ファイルを渡して文字起こしや要約ができます
- **動画・音声の分析**：12月11日公開の GPT-6.3 Astra から、動画と音声の分析が加わりました
- **長い文章の貼り付け**：1万文字を超える貼り付けは自動で添付ファイル扱いになります。「Show in text field」で本文に戻せます
- **画像だけのPDF**（スキャンした紙など）は読めない場合があります
- 無料プランはアップロードの回数が少なめです。上限の細かい数字は変わることがあるので、公式の「File Uploads FAQ」で確かめてください

#### コツ

- 「この3つのファイルを比べて」のように、**何をしてほしいかを必ず書く**
- 大事な資料は、**プロジェクトに入れておく**と毎回渡さずに済みます（13章）

<p class="src">出典：<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（6月22日・8月4日・10月6日・12月11日）</a>／<a href="https://help.openai.com/en/articles/8555545-file-uploads-faq">File Uploads FAQ</a></p>

### 8. Web検索とディープリサーチ {#ch8}

#### Web検索

「今日の」「最新の」など、新しい情報が必要な質問をすると、ChatGPTが自分でWebを検索して答えます。検索した様子は会話の中に表示されます。答えに出典が付くので、**大事なことは出典のページを開いて確かめましょう。**

買い物の質問（「1万円以下のワイヤレスイヤホンを比べて」など）では、写真つきで商品を並べて比べてくれます。

#### ディープリサーチ

時間をかけて多くのページを調べ、レポートにまとめる機能です。

- 始め方：入力欄の **＋ → Deep research**
- 出てこないときは、モデルを Instant にしてから **＋** を開き直します
- 量はプランで違い、Free・Go は少なめ、Plus は拡大、Pro は最大です

#### よい頼み方

「2026年の〇〇について、公的機関の資料を中心に調べて。結論→根拠→出典の順で、1,500字程度に」のように、**範囲・情報源・形**を伝えると、期待に近いレポートになります。

<p class="src">出典：<a href="https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt">Bringing Chat and Work together</a>／<a href="https://help.openai.com/en/articles/12911370-using-shopping-research-in-chatgpt">ChatGPTでの買い物</a>／<a href="https://chatgpt.com/pricing/">Pricing</a></p>

### 9. 画像を作る・直す（ChatGPT Images） {#ch9}

ChatGPTに言葉で説明するだけで、イラストや写真風の画像を作れます。11月4日から **ChatGPT Images 2.6** になり、GIFアニメも作れるようになりました。

#### 作り方・直し方

- **作る**：入力欄に「〇〇の絵を描いて」と説明する
- **直す**：元の画像を添えて変えたいところを説明する。画像の一部を選んで、その部分だけ直すこともできます
- **画像に文字を入れる**：入れたい文字は「」や "" で囲むと正確になりやすい
- **見本の画像が複数**あるときは、「1枚目の色で、2枚目の構図」のように番号で指示する
- よく使う見本画像は保存して使い回せます（Images 2.6）

#### 気をつけること

- 画像生成は、普段の会話より **3〜5倍ほど早く使用量を使います**
- 米国では、作ったデザインを印刷したグッズを注文できる機能も始まっています（12月10日）

<p class="src">出典：<a href="https://learn.chatgpt.com/codex/image-generation">Image generation</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（11月4日・12月10日）</a></p>

### 10. 音声で話す・スマホで使う {#ch10}

#### 音声会話（GPT-Live）

12月11日に旧来の「Advanced Voice」「Standard Voice」が終わり、音声会話は **GPT-Live** に一本化されました。

- **時間の目安**：Plus は1日3時間まで、Pro $100 は15時間、Pro $200 は無制限
- **デスクトップアプリ**：**Start voice chat** で開始。ショートカットキーは **Settings → Voice → Voice chat hotkey**。Mac では画面を見ながら話せる設定もあります（Settings → Voice）
- 音声会話は一度に一つだけです

#### 声で入力・読み上げ

- **Live Dictation**（11月18日〜、全プラン）：話した言葉が、その場で文字になって入力欄に入ります
- **Read Aloud（読み上げ）**：12月15日に声が新しくなりました。旧来の声（Legacy）は2027年1月5日で終わります

#### スマホアプリ

- 12月2日から新しい画面になりました
- **アカウントを2つまで**切り替えられます（10月30日〜）。仕事用と個人用を分けたい人に便利です

<p class="src">出典：<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（9月9日・10月30日・11月18日・12月2日・12月11日・12月15日）</a>／<a href="https://learn.chatgpt.com/codex/features/voice">Voice（デスクトップ）</a></p>

<p class="back-toc"><a href="#toc">▲ 目次へ戻る</a></p>

<h2 class="part-head" id="part2">中級編：自分用に育てる</h2>

### 11. 使用量・上限・クレジットのしくみ {#ch11}

12月14日から、**ChatGPT と Codex は一つの使用量の枠を共有**しています。数え方は「メッセージ数」ではなく、使った量（トークン）です。

#### 使用量に数えるもの・数えないもの

| 数えない | 数える |
| --- | --- |
| Instant での文字のやりとり（有料プラン） | 深く考える設定、音声、画像生成、Work、Codex |

#### 上限の種類

| プラン | 上限 |
| --- | --- |
| Plus・Business 標準席 | 5時間ごとの上限と、週ごとの上限の二段構え |
| Pro・Business プレミアム席 | 週ごとの上限だけ（5時間ごとの上限なし） |

5時間あたりの目安（Plus）は、**GPT-6.3 Astra で約18〜150回、GPT-6 Luna で約350〜3,000回**。頼む内容の重さで大きく変わります。

#### 残りの確認とクレジット

- **残りとリセット時刻**：Settings → **Usage**
- **クレジット**：上限を超えても使い続けたいときに買い足せます。1クレジットの値段は購入画面で表示されます
- **有効期限**：通常は12か月。**日本で2026年11月13日以降に買ったクレジットは180日**です

<p class="src">出典：<a href="https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits">ChatGPT と Codex の共通の使用量</a>／<a href="https://learn.chatgpt.com/docs/pricing">料金と使用量</a>／<a href="https://help.openai.com/en/articles/12642688-chatgpt-rate-card-plus-and-pro-plans">ChatGPT rate card</a></p>

### 12. パーソナライズとメモリ {#ch12}

#### 答え方の好みを伝える

左下のプロフィールメニュー → **Personalization**（スマホはプロフィールアイコン → Personalization）。

- **Characteristics（特性）**：「温かさ」「熱量」「見出しや箇条書き」「絵文字」の4つを、それぞれ More（多め）／Less（少なめ）／Default（標準）で選べます
- **カスタム指示（Custom instructions）**：自分のことや、答え方の希望を文章で書いておく欄。有料プランは5,000文字まで書けます

書く例：

```
・私は製造業の会社員。専門用語は、かみくだいて説明してほしい
・結論を先に。長い説明は箇条書きで
・分からないことは推測で断定せず「分からない」と言ってほしい
```

#### メモリ

ChatGPTは会話から、あなたのことを覚えて次の会話に生かします。覚えられる量はプランで違い、Free は少なめ、Go は長め、Plus は拡大、Pro は最大です。

- **全部消して止める**：メモリの一覧ページの「…」メニュー → **Delete and turn off memory**（過去の会話は消えません）
- **プロジェクトごとのメモリ**：プロジェクトごとに、ほかの会話の記憶を使うかどうかを設定できます（13章）
- **覚えてほしくない会話**は一時チャットで（14章）

<p class="src">出典：<a href="https://help.openai.com/en/articles/20001038-characteristics-in-chatgpt">Characteristics in ChatGPT</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（6月12日・7月15日・8月14日）</a>／<a href="https://chatgpt.com/pricing/">Pricing</a></p>

### 13. プロジェクトでテーマごとに分ける {#ch13}

プロジェクトは、**関係する会話・ファイル・指示をひとまとめにするフォルダ**です。「家計の見直し」「町内会」「〇〇の資格勉強」のようにテーマごとに作ると、毎回同じ説明をしなくて済みます。無料プランでも使えます。

- **プロジェクトの指示**：そのプロジェクトの中だけで効く指示を書けます（例：「この中では、すべて中学生向けの言葉で」）
- **ファイル**：入れておいた資料を、その中のどの会話でも使えます
- **メモリの設定**：プロジェクトの外の会話の記憶を使うかどうかを選べます
- **デスクトップアプリの「ローカルプロジェクト」**：PCのフォルダとつなげられます。**Edit project** からフォルダを追加します
- **ロックした会話**はプロジェクトから外れ、プロジェクトの指示・ファイル・メモリが使えなくなります

<p class="src">出典：<a href="https://learn.chatgpt.com/codex/projects">Projects</a>／<a href="https://chatgpt.com/pricing/">Pricing</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（8月14日）</a></p>

### 14. 一時チャット・検索・アーカイブ・ロック {#ch14}

#### 一時チャット（Temporary Chat）

履歴に残さず、メモリにも覚えさせない会話です。新しいチャットで **Temporary** を選び、最初のメッセージの前に2つから選びます（あとから変えられません）。

| 種類 | 中身 |
| --- | --- |
| Personalized | 今までのメモリ・カスタム指示・プラグインは使う。新しく覚えはしない |
| Unpersonalized | 何も使わない、まっさらな会話 |

- 残したくなったら保存でき、普通の会話になります
- 安全のため、OpenAIが最大30日間コピーを保管することがあります。学習には使われません

#### 過去の会話を探す

サイドバーの **Search**、または **Ctrl＋K（Mac は Cmd＋K）**。「チャット」「画像」「文書」「プロジェクト」で絞り込めます（全プラン）。

#### アーカイブとロック

- **アーカイブ**：一覧から隠すだけで、検索では見つかります。**Settings → Data controls** から一覧を開けます
- **ロック**（10月20日〜、Free・Go・Plus・Pro）：PINで会話を隠せます。家族と端末を共有する人に便利です
- 削除した会話は検索に出ず、元に戻せません

<p class="src">出典：<a href="https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt">Temporary Chat</a>／<a href="https://help.openai.com/en/articles/10056348-finding-your-chats-projects-and-files-in-chatgpt">チャット・プロジェクト・ファイルの探し方</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（8月27日・10月20日）</a></p>

### 15. スペース・スライド・ページ {#ch15}

#### スペース（Space）

作ったページ・スライド・ファイルをまとめて置いておく場所です。以前の「ライブラリ」に代わる機能で、11月20日に **Plus（18歳以上）** にも展開されました。Pro でも使えます。

- **ページ**：あなたとChatGPTが一緒に編集する文書。報告書や計画書づくりに
- **スライド**：10月16日に登場した **ChatGPT Slides** で作れます

#### Sites（Webページ）

会話からWebページ（サイト）を作れます（Plus 以上）。10月20日から、作ったサイトを会話の中で作り直す「リミックス」もできます。

スライド・サイト・ファイルの作成は、**考える深さを Medium 以上**にすると動きます（5章）。

<p class="src">出典：<a href="https://learn.chatgpt.com/codex/space">Space</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（10月16日・10月20日・11月20日）</a>／<a href="https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt">Bringing Chat and Work together</a>／<a href="https://chatgpt.com/pricing/">Pricing</a></p>

### 16. アプリとプラグイン：普段のサービスとつなぐ {#ch16}

**アプリ**は、Google ドライブや Slack などのサービスとChatGPTをつなぐもの。**プラグイン**は、アプリや「スキル（作業の手順）」をまとめたセットです。

#### つなぎ方

1. **Apps** または **Plugins** を開く
2. **Install plugin → Connect** で、そのサービスにログインして権限を確認
3. 管理は **Settings → Apps／Plugins**

#### 会話で使う

- 入力欄で **@アプリ名**、または **＋** からアプリを選ぶ
- ChatGPTが読んだり操作したりする前に、許可を求めることがあります
- 使えるかどうかは、アプリ・プラン・地域・モデルなどで変わります

#### 学習への利用

Business・Enterprise・Edu のデータは、初期設定で学習に使われません。個人のプランは「Improve the model for everyone」の設定しだいです（29章）。

<p class="src">出典：<a href="https://help.openai.com/sr-rs/articles/11487775-connected-apps-in-chatgpt">Connected apps in ChatGPT</a>／<a href="https://openai.com/index/chatgpt-for-your-most-ambitious-work">ChatGPT Work の発表</a></p>

### 17. Excel・Googleスプレッドシート・Slack・Teams {#ch17}

#### ChatGPT for Excel と Google スプレッドシート

表計算ソフトの横にChatGPTのサイドバーを出し、**表を作る・直す・説明させる**ことができます。世界中で利用できます。

- **入れ方**：Excel は **ホーム → アドイン**（Microsoft Marketplace）、スプレッドシートは Google Workspace Marketplace から入れて **拡張機能** メニューで開く
- **プラン**：Free・Go は少しだけ。Plus・Pro は使用量の枠から使う
- サイドバーの会話はChatGPTの履歴とは別で、メモリも使いません
- VBA・マクロには十分に対応していません

#### Slack・Microsoft Teams の @ChatGPT

Business・Enterprise・Edu で、管理者が入れると使えます。**返事はその会話の全員に見える**ので注意してください。個人のメモリや履歴は引き継がれません。

<p class="src">出典：<a href="https://help-lb.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets">ChatGPT for Excel and Google Sheets</a>／<a href="https://help.openai.com/en/articles/20001536">ChatGPT in Slack</a>／<a href="https://help.openai.com/en/articles/12462158">ChatGPT in Microsoft Teams</a></p>

### 18. 学ぶ・暮らしに使う機能 {#ch18}

#### 学ぶ

- **フラッシュカード**（9月22日〜、全プラン）：覚えたいことを暗記カードにしてくれます
- **クイズ**（8月14日〜）：理解度を確かめる対話式のクイズ
- 「答えを教えないで、ヒントだけ出して」「間違えたら理由を説明して」と頼むと、勉強の相手になります

#### 暮らし（多くは米国から）

| 機能 | 時期 | 地域 |
| --- | --- | --- |
| Health（健康の記録・相談） | 7月23日〜 | 米国 |
| 映画の上映時間の検索、デジタルギフトカード | 12月1日〜 | 米国（ギフトカード） |
| Tax Checkup（税金の見積もり） | 12月3日〜 | 米国 |

日本で使えるかは、画面に出てくるかどうかで確かめてください。

<p class="src">出典：<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（7月23日・8月10日・8月14日・9月22日・12月1日・12月3日）</a></p>

### 19. デスクトップアプリを使いこなす {#ch19}

7月9日に、**チャット・Work・Codex が一つになった新しいデスクトップアプリ**が出ました（Windows・Mac。Linux はプレビュー）。全プランで使えます。前のアプリは「ChatGPT Classic」という名前になりました。

#### できること

- 会話を始める、プロジェクトを作る、**PCのフォルダを開いて作業させる**
- Work を選ぶとファイルを作ってくれる
- **内蔵ブラウザ**：複数のタブ、ダウンロード、ログインを使って、Webでの作業を任せられる（23章）
- **コンピュータ操作**：クリック・入力・ファイルの移動を裏で行う
- **音声会話**のショートカットキー（10章）

デスクトップアプリでは、サイドバーの「スケジュール」ページが出ない場合があります。スケジュールタスクの管理は Web が基本です（22章）。

<p class="src">出典：<a href="https://learn.chatgpt.com/docs/app">ChatGPT desktop app</a>／<a href="https://openai.com/index/chatgpt-for-your-most-ambitious-work">ChatGPT Work の発表</a>／<a href="https://chatgpt.com/download/">ダウンロード</a>／<a href="https://help.openai.com/en/articles/10291617">Scheduled tasks</a></p>

<p class="back-toc"><a href="#toc">▲ 目次へ戻る</a></p>

<h2 class="part-head" id="part3">上級編：任せる・自動化する・作る</h2>

### 20. ChatGPT Work：仕事を丸ごと任せる {#ch20}

**ChatGPT Work** は、7月9日に登場した「アプリやファイルをまたいで作業する」機能です。スライド・表・文書・Webアプリを作り、何時間もかかる作業もこなします。

#### いまの使い方（12月14日〜）

チャットとWorkは一つの画面になりました。**考える深さのスライダーを Medium 以上にする**と、Work の動きになります（5章）。統合がまだ来ていない場合は、Web で **Work** を選びます（スマホはモデル名をタップして Work）。

| 使い分け | 向いていること |
| --- | --- |
| Chat（Instant） | すぐ答えてほしい質問 |
| Work（Medium 以上） | 何段階もある成果物づくり（資料、表、調べもの＋まとめ） |
| Codex | ソフトウェアの開発（24章） |
| Voice | 声でのやりとり |

#### 上手な任せ方

- **完成形を書く**：「A4で2枚、見出しつき、最後に表」
- **材料を渡す**：ファイル、つないだアプリ（16章）
- **確認ポイントを決める**：「構成案を出したら一度止まって」
- Work は使用量の枠を使います（11章）。スマホの Work は Plus・Pro・Business・Enterprise

#### 以前の「エージェントモード」は？

**ChatGPT agent（エージェントモード）は終了しました。** 何段階もある作業は Work に頼みます。

<p class="src">出典：<a href="https://openai.com/index/chatgpt-for-your-most-ambitious-work">ChatGPT Work の発表</a>／<a href="https://help.openai.com/articles/20001275">ChatGPT Work and Codex</a>／<a href="https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt">Bringing Chat and Work together</a>／<a href="https://help-lb.openai.com/en/articles/11752874-chatgpt-agent">ChatGPT agent（終了のお知らせ）</a></p>

### 21. dot：常駐するあなた専用のアシスタント {#ch21}

**dot（ドット）** は、会話をしていない間も、あなたの目標に向けて動き続ける常駐アシスタントです。自分専用のクラウド上のコンピュータを持ち、アプリとつながり、あなたのことを覚えています。

#### 使えるプラン

Plus・Pro・Business（標準席・プレミアム席）・Enterprise。Plus は18歳以上・対象地域から（12月2日〜）。

#### できること（公式の例）

- 請求や値下がりの見張り、予定の重なりの指摘、毎朝のまとめ
- ChatGPT、Slack、音声、CarPlay から話しかける。テキストメッセージで話せるのは Pro（米国）
- dot専用のメールアドレス（Pro・Business は12月8日、Plus は12月15日〜）
- 1Password や ChatGPT のパスワード管理を使ったWebサイトへのログイン（あなたの許可つき）
- 米国では ChatGPT Wallet で買い物（1回ずつ承認）
- 1万以上のプラグインを使える

#### 始め方と設定

1. スマホアプリ、デスクトップアプリ、またはPCのWebで dot を開く（スマホのブラウザは非対応）
2. 名前と見た目を決め、プラグインをつなぐ
3. **ルールを決める**：「聞かずに実行」「あらかじめ許可したものだけ実行」「先に聞く」「あなたに引き渡す」から選べる
4. dot専用の指示は **Customize → Behavior**

一時停止はプロフィールの「•••」メニューから。リセットすると dot は削除されます。

<p class="callout">お金を払う・メールを送る・ログインするなど、取り消しにくい行動は「先に聞く」にしておくのがおすすめです。</p>

<p class="src">出典：<a href="https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/">Bringing dots to more people</a>／<a href="https://help.openai.com/en/articles/20001530-getting-started-with-your-dot">Getting started with your dot</a>／<a href="https://learn.chatgpt.com/codex/dots/getting-started">dots の始め方</a>／<a href="https://learn.chatgpt.com/docs/whats-new">What's new</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（12月2日・12月8日・12月15日）</a></p>

### 22. スケジュールタスクで定期作業を自動化 {#ch22}

決まった時間にChatGPTを自動で動かす機能です。**全プランで使えます。**「毎朝7時に今日のニュースを3つ」「毎週月曜に今週の予定のまとめ」などに。

#### 作り方

- Web のサイドバー **Scheduled → New task**
- または会話で「毎朝8時に〇〇して」と頼む
- スマホでも作れて、終わるとプッシュ通知が届きます

#### プランごとの上限

| プラン | 同時に持てる数 | 頻度 |
| --- | --- | --- |
| Free・Go | 3 | Free は1日1回まで |
| Plus | 5 | 毎時・時刻指定も可 |
| Business・Edu | 10 | 同上 |
| Pro・Enterprise | 15 | 同上 |

#### できごとをきっかけに動かす（Plus 以上）

「Gmail に新しいメールが来たら」「Slack に投稿があったら」「GitHub のプルリクエストが動いたら」をきっかけに動かせます。**Settings → Apps** でアプリをつなぎ、Work できっかけを説明して設定します。1時間に30回、1日720回まで。

音声会話、GPT、ロックした会話では使えません。

<p class="src">出典：<a href="https://help.openai.com/en/articles/10291617">Scheduled tasks in ChatGPT</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（8月25日）</a></p>

### 23. ブラウザ操作とSkydive {#ch23}

#### 内蔵ブラウザ（デスクトップアプリ）

ブラウザ「ChatGPT Atlas」は8月9日に終了し、その役目は**デスクトップアプリの内蔵ブラウザ**（複数タブ・ダウンロード・ログイン）と、**ChatGPTのChrome拡張機能**に引き継がれました。Atlas のブックマークは HTML に書き出して Chrome に取り込めます（タブと履歴は引き継げません）。

#### Skydive（12月14日〜）

Mac の操作を案内したり、代わりに操作したりする機能です。Pro（欧州経済領域・英国・スイスを除く）と Business プレミアム席が対象です。

#### Webを操作させるときの安全のコツ（公式）

- **ログインが要らない作業はログアウトした状態で**。必要なサイトだけにログインする
- **買い物やメール送信の前の確認画面をよく見る**
- 「メールを見て必要なことを全部やって」のような**ざっくりした指示は避け、具体的に**頼む

<p class="src">出典：<a href="https://help.openai.com/en/articles/12628371-using-atlas">Using Atlas</a>／<a href="https://help-lb.openai.com/en/articles/20001371-evolving-atlas-into-chatgpt-for-browser-based-agentic-work">Atlas から ChatGPT への移行</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（12月14日）</a>／<a href="https://openai.com/index/hardening-atlas-against-prompt-injection">Hardening Atlas against prompt injection</a></p>

### 24. Codex：プログラムを書かせる {#ch24}

**Codex** は、OpenAIのプログラミング用のAIです。コードを読む・書く・直す・テストするまで任せられます。

#### 使える場所

| 場所 | 中身 |
| --- | --- |
| デスクトップアプリ | サイドバーの Codex から |
| クラウド（Codex Cloud） | OpenAIのコンピュータで動くので、PCがスリープしても進む。Plus 以上 |
| CLI（ターミナル） | プロジェクトのフォルダで `codex` と打つ |
| IDE拡張 | VS Code・Cursor・Windsurf など。Xcode・JetBrains にも対応 |
| スマホ | クラウドの作業を始める・続ける |

Free・Go でも Codex は使えますが、Codex Cloud は使えません。

#### CLI の入れ方

```
npm install -g @openai/codex
# または（Mac）
brew install --cask codex

# プロジェクトのフォルダで
codex
```

起動したら **Sign in with ChatGPT** を選び、ChatGPTのアカウントでログインします（APIキーでも使えますが、その場合はAPI料金で、クラウドの機能は使えません）。

#### 使用量

ChatGPT と同じ枠を使います（11章）。クラウドでの作業は多めに使います。Plus は5時間に、GPT-6.3 Astra で約18〜150回、GPT-6 Luna で約350〜3,000回が目安です。

<p class="src">出典：<a href="https://help.openai.com/en/articles/11369540-codex">Codex（ヘルプ）</a>／<a href="https://github.com/openai/codex">openai/codex（GitHub）</a>／<a href="https://learn.chatgpt.com/docs/codex/ide">IDE extension</a>／<a href="https://learn.chatgpt.com/docs/pricing">料金と使用量</a></p>

### 25. カスタムGPTの今と移行先 {#ch25}

自分専用のChatGPTを作れた「カスタムGPT（GPTs）」は、**終了に向かっています。**

- 個人のプラン（Free・Go・Plus・Pro）では、**新しいGPTを作ったり公開したりできなくなりました**
- 今あるGPTは使えます。編集には対象の有料プランが必要です
- Enterprise は12月11日に終了。ほかのプランも同じような流れになる見込みです
- 移行先は**プラグイン**（16章）。9月17日ごろから移行の案内が始まりました
- 画像用の「DALL·E」GPTは8月30日に終了し、ChatGPT Images に一本化されています

#### これから「自分専用」を作るなら

| やりたいこと | 代わりの方法 |
| --- | --- |
| 決まった指示で答えさせたい | プロジェクトの指示（13章） |
| 資料を覚えさせたい | プロジェクトのファイル（13章） |
| 外部サービスとつなぎたい | アプリ・プラグイン（16章） |
| 定期的に動かしたい | スケジュールタスク（22章） |

<p class="src">出典：<a href="https://help.openai.com/en/articles/8554407-gpt-store">GPTs と GPT Store</a>／<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes（7月31日・9月11日）</a></p>

### 26. API 入門（開発者向け） {#ch26}

自分のプログラムやアプリからOpenAIのモデルを呼び出すのが **API** です。**ChatGPTの料金とは別払い**です。

#### 最初の一歩

1. [platform.openai.com](https://platform.openai.com/api-keys) で APIキーを作る
2. 環境変数 `OPENAI_API_KEY` にキーを設定
3. SDK を入れる：`pip install openai`（Python）または `npm install openai`（JavaScript）
4. Responses API で呼び出す

```python
from openai import OpenAI

client = OpenAI()
response = client.responses.create(
    model="gpt-6.3-astra",
    input="日本の祝日を3つ教えて",
)
print(response.output_text)
```

#### 料金の目安（100万トークンあたり、入力／出力）

| モデル | 料金 |
| --- | --- |
| gpt-6.3-astra | $8／$40 |
| gpt-6.2-sol | $2／$10 |
| gpt-6.1-terra | $1／$5 |
| gpt-6-luna | $0.10／$0.50 |

入力が27万2,000トークンまでの標準料金です。

#### もっと本格的に

- **Agents SDK**：自分のアプリの中で、道具を使うエージェントを作る
- **Agents API**：OpenAIが動かす、長い作業向けのエージェント
- **ChatKit**：自分のサイトにチャット画面を埋め込む

<p class="callout">APIキーはパスワードと同じです。人に見せたり、公開するプログラムに書き込んだりしないでください。</p>

<p class="src">出典：<a href="https://developers.openai.com/api/docs/quickstart">API Quickstart</a>／<a href="https://developers.openai.com/api/docs/pricing">API Pricing</a>／<a href="https://developers.openai.com/api/docs/guides/agents">Agents</a></p>

### 27. プロンプト上級テクニック {#ch27}

6章の7つのコツを土台に、上級者がよく使う型です。

1. **ゴール→条件→形式の順で書く**：「目的：〇〇。条件：〇〇。出力：表で、列は〇〇」
2. **先に計画させる**：大きな作業は「まず手順案だけ出して。OKしたら実行」で、ずれを早めに直す
3. **自己チェックさせる**：「書き終えたら、条件を満たしているか一つずつ確かめて」
4. **分からないことを聞かせる**：「足りない情報があれば、作業の前に質問して」
5. **推測と事実を分けさせる**：「確かでないことには【推測】と付けて」
6. **区切り記号で資料を分ける**：資料が複数なら `"""資料A"""` `"""資料B"""` のように
7. **見本で形をそろえる**：ほしい形の見本を1つ貼る
8. **考える深さを使い分ける**：言い換えは Instant、比較・計画・分析は Medium 以上（5章）
9. **長い作業は Work に**：ファイルづくりは Medium 以上で（20章）
10. **うまくいった頼み方は保存**：プロジェクトの指示やカスタム指示に入れておく

<p class="src">出典：<a href="https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt">Prompt engineering best practices for ChatGPT</a>／<a href="https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt">Bringing Chat and Work together</a></p>

<p class="back-toc"><a href="#toc">▲ 目次へ戻る</a></p>

<h2 class="part-head" id="part4">共通：困ったとき・調べたいとき</h2>

### 28. 使用量を長持ちさせるコツ {#ch28}

1. **ふだんは Instant で**：有料プランなら文字のやりとりは使用量に数えません
2. **深く考えさせるのは必要なときだけ**：スライダーを上げるほど使用量が増えます
3. **画像は一度で決める**：画像生成は普段の会話の3〜5倍使います。作る前に、色・構図・文字を言葉でまとめておく
4. **Codex のクラウド作業は多めに使う**：手元で済む作業は手元で
5. **残りは Settings → Usage で確認**：リセット時刻を見て、重い作業の時間を決める
6. **上限に来たら**：Instant で新しい会話を始めれば続けられます

<p class="src">出典：<a href="https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits">共通の使用量</a>／<a href="https://learn.chatgpt.com/docs/pricing">料金と使用量</a></p>

### 29. 安全・プライバシーの設定 {#ch29}

#### 会話を学習に使わせない

**Settings → Data Controls → Improve the model for everyone** をオフ（スマホも Settings → Data Controls）。アカウント全体に効きます。Business・Enterprise・Edu と API は、初期設定で学習に使われません。

#### 会話はどれくらい残る？

| 種類 | 残り方 |
| --- | --- |
| 普通の会話・アーカイブ | 自分で消すまで残る |
| 削除した会話 | すぐ見えなくなり、30日以内に完全に削除（法律などで必要な場合を除く） |
| 一時チャット | 安全のため最大30日保管、学習には使わない |
| プロジェクト・GPTのファイル | 削除から30日以内に削除 |

会話を消すときに「この会話で上げた・作ったファイルも消す」を選べます。

#### ロックダウンモード（Lockdown Mode）

機密情報を扱う人向けの設定です。Webページに仕込まれた命令（プロンプトインジェクション）による情報流出のリスクを下げるため、外とつながる機能を制限します。

- オンにする：**Settings → Security → Advanced security → Lockdown Mode**
- 制限されるもの：Web閲覧はキャッシュのみ、ディープリサーチは使えない、アプリの書き込み動作の一部などを止める
- 会話ごとにオフにもできます。公式も「リスクを減らすが、なくすわけではない」と説明しています

#### 入れないほうがよい情報

パスワード、カード番号、マイナンバーなどは、ChatGPTに書かないのが基本です。

<p class="src">出典：<a href="https://help.openai.com/en/articles/7730893-data-controls-faq">Data Controls FAQ</a>／<a href="https://help.openai.com/articles/8983778">チャットとファイルの保管期間</a>／<a href="https://help.openai.com/en/articles/20001061-lockdown-mode-in-chatgpt">Lockdown Mode</a>／<a href="https://openai.com/business-data/">Business data privacy</a></p>

### 30. アカウントを守る・管理する {#ch30}

#### 2段階認証（MFA）

**Settings → Security and login → Multi-factor authentication** でオン。認証アプリ、信頼した端末への通知、SMS・WhatsAppのコード、パスキー（セキュリティキーも可）から選べます。すべての方法をなくした場合は、サポートで本人確認（数日かかる）が必要です。

#### データの書き出し・アカウントの削除

- **書き出し**：Settings → Data Controls → **Export Data**。メールでファイルが届きます
- **削除**：Web は Settings → Account → **Delete account**。削除は元に戻せず、データは30日以内に消えます
- **App Store・Google Play で契約した人は、先にそちらで解約**してください。アカウントを消しても、ストアの契約は止まりません
- 同じメールアドレスで作り直せるのは、削除から30日後です

#### 10代の利用と保護者の設定

- 保護者と10代のアカウントをつなぐと、利用しない時間帯の設定、音声・メモリ・画像生成のオフなどができます。保護者が会話の中身を見ることはできません
- 年齢が18歳未満と推定されると「ChatGPT for Teens」になります。大人なのに間違われたら **Settings → Account → Age → Verify age** で確認できます

#### 問題を報告する

答えの下の👎 →「Safety or Legal concern」。GPTは名前や「…」メニューの Report から。

<p class="src">出典：<a href="https://help.openai.com/en/articles/7967234-multi-factor-authentication-mfa-in-chatgpt">MFA in ChatGPT</a>／<a href="https://help.openai.com/en/articles/7730893-data-controls-faq">Data Controls FAQ</a>／<a href="https://help.openai.com/articles/6378407-how-to-delete-your-account">アカウントの削除</a>／<a href="https://openai.com/index/introducing-parental-controls">Parental controls</a>／<a href="https://help.openai.com/articles/12652064">年齢の推定と確認</a>／<a href="https://help.openai.com/articles/10245791-reporting-content-in-chatgpt-and-openai-platforms">報告のしかた</a></p>

### 31. 終わった機能・変わった機能 {#ch31}

2025年までのChatGPTを知っている人は、ここを最初に読んでください。

| 以前の機能 | 今どうなった | 代わり |
| --- | --- | --- |
| ChatGPT agent（エージェントモード） | 終了 | ChatGPT Work（20章） |
| ブラウザ ChatGPT Atlas | 8月9日に終了 | デスクトップアプリの内蔵ブラウザ、Chrome拡張（23章） |
| Sora（動画アプリ・Web） | 4月26日に終了。Sora の API も9月24日まで | — |
| カスタムGPT | 個人プランでは新規作成できない。順に終了へ | プラグイン（16・25章） |
| グループチャット | 7月9日から新しく作れない。既存のものは見られる | — |
| ChatGPT Pulse | 6月17日に終了を発表 | スケジュールタスク（22章） |
| Advanced Voice・Standard Voice | 12月11日に終了 | GPT-Live（10章） |
| ライブラリ | スペースに置き換え | スペース（15章） |
| DALL·E GPT | 8月30日に終了 | ChatGPT Images（9章） |
| チャットとWorkのタブ | 12月14日に一つに統合 | 考える深さのスライダー（5章） |
| GPT-4.5、GPT-5.2 など | 6月に終了 | GPT-6系 |

<p class="src">出典：<a href="https://help.openai.com/en/articles/6825453-chatgpt-release-notes">Release Notes</a>／<a href="https://help.openai.com/articles/20001152">Sora の終了</a>／<a href="https://help.openai.com/en/articles/12703475-group-chats-in-chatgpt">Group chats</a>／<a href="https://help.openai.com/en/articles/8554407-gpt-store">GPTs</a></p>

### 32. よくある困りごとQ&A {#ch32}

**Q. 答えがまちがっている気がする**<br>
A. ChatGPTはまちがえることがあります。大事なことは出典のページで確かめましょう。「その根拠は？」「確かでないところはどこ？」と聞き返すのも効果的です。

**Q. 「上限に達しました」と出た**<br>
A. Instant で新しい会話を始めれば続けられます。Settings → Usage でリセット時刻を確認できます（11章）。

**Q. ディープリサーチが見つからない**<br>
A. モデルを Instant にしてから、入力欄の＋を開き直してください（8章）。

**Q. スライドやファイルを作ってくれない**<br>
A. 考える深さのスライダーを Medium 以上にしてください（5・15章）。

**Q. 前の会話の内容を覚えていてほしくない**<br>
A. 一時チャットを使うか、メモリを「Delete and turn off memory」で消して止めます（12・14章）。

**Q. エージェントモードや Atlas が見当たらない**<br>
A. どちらも終了しました。Work とデスクトップアプリの内蔵ブラウザを使います（31章）。

**Q. 新しいGPTが作れない**<br>
A. 個人プランでは新規作成が終わりました。プロジェクトやプラグインで代わりにできます（25章）。

**Q. dot が見つからない**<br>
A. Plus 以上・18歳以上・対象地域が条件です。スマホのブラウザからは使えません（21章）。

**Q. 解約したい**<br>
A. スマホのストアで契約した場合はストア側で、Webで契約した場合は ChatGPT の設定から。アカウントを消すだけでは、ストアの契約は止まりません（30章）。

**Q. 画面が英語になってしまった**<br>
A. Settings → General → Language で日本語を選びます（3章）。

### 33. 目的別レシピ早見表 {#ch33}

| やりたいこと | 使う機能 | 頼み方の例 |
| --- | --- | --- |
| メールの下書き | Instant | 「〇〇さんへ、〇〇をお願いするメールを5行で」 |
| 長い資料の要約 | ファイル添付 | 「この PDF を、結論・理由・数字の3つにまとめて」 |
| 調べものレポート | ディープリサーチ | 「〇〇を公的資料中心に調べて、出典つきで」 |
| プレゼン資料 | Slides（Medium 以上） | 「〇〇の提案を8枚のスライドに。最後にまとめ」 |
| 表の整理 | Excel・スプレッドシート | 「この表の重複を消して、月別に集計して」 |
| イラスト・バナー | ChatGPT Images | 「青空と桜、文字"春のセール"を中央に」 |
| 英会話の練習 | 音声（GPT-Live） | 「店員役で英語で話して。間違いは最後に指摘して」 |
| 暗記 | フラッシュカード | 「この単語リストをカードにして」 |
| 毎朝のニュース | スケジュールタスク | 「毎朝7時に経済ニュースを3つ」 |
| 値下がりの見張り | dot | 「この商品が〇円を切ったら教えて」 |
| Webサイトづくり | Sites | 「町内会のお知らせページを作って」 |
| プログラム | Codex | 「このフォルダのスクリプトのバグを直して、テストも」 |

### 34. 用語集 {#ch34}

| 言葉 | 意味 |
| --- | --- |
| プロンプト | ChatGPTへの頼みごとの文章 |
| モデル | ChatGPTの頭脳の種類（GPT-6.3 Astra など） |
| Instant | すぐ答えるモード。有料プランなら使用量に数えない |
| 考える深さ（推論） | 答える前にどれだけ考えるか。スライダーで選ぶ |
| トークン | 文字の量の単位。使用量はこれで数える |
| クレジット | 上限を超えて使うために買い足す分 |
| Work | 何段階もある作業を任せる動き |
| dot | 会話の外でも動き続ける常駐アシスタント |
| スペース | ページ・スライド・ファイルの置き場所 |
| アプリ／プラグイン | 外部サービスとつなぐしくみ／それをまとめたセット |
| MCP | アプリをつなぐための共通のつなぎ方（Model Context Protocol） |
| スケジュールタスク | 決まった時間やできごとで自動で動く作業 |
| Codex | プログラミング用のAI |
| API | プログラムからモデルを呼び出す窓口 |
| プロンプトインジェクション | Webページなどに仕込まれた、AIを操ろうとする文章 |
| ロックダウンモード | 外とのつながりを制限して情報流出を防ぐ設定 |

### 35. 参考リンク（公式） {#ch35}

- [ChatGPT Release Notes（更新情報）](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- [料金プラン](https://chatgpt.com/pricing/)／[料金と使用量の詳細](https://learn.chatgpt.com/docs/pricing)
- [ダウンロード](https://chatgpt.com/download/)
- [モデルの選び方](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt)
- [チャットとWorkの統合](https://help.openai.com/en/articles/20001733-bringing-chat-and-work-together-in-chatgpt)
- [共通の使用量](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits)
- [dot を始める](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
- [スケジュールタスク](https://help.openai.com/en/articles/10291617)
- [Codex](https://help.openai.com/en/articles/11369540-codex)
- [Data Controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)
- [公式のプロンプトのコツ](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt)
- [API Quickstart](https://developers.openai.com/api/docs/quickstart)
- [OpenAI ヘルプセンター](https://help.openai.com/)

あわせて読みたい：[Claude 完全活用マニュアル]({{ '/claude-manual/' | relative_url }})

<p class="back-toc"><a href="#toc">▲ 目次へ戻る</a></p>

<p class="note">料金・機能・提供地域は変更されることがあります。利用前に公式ページで最新情報を確認してください。情報の基準日：2026年12月17日。本ページは個人が書いた非公式のまとめで、OpenAI社の公式文書ではありません。</p>

</div>
