---
layout: page
title: "Claude 完全活用マニュアル（2026年12月版）"
description: "AIのClaude（クロード）を、はじめての人から上級者まで使いこなすための非公式マニュアル。プランと料金、頼み方のコツ、ファイル作成、プロジェクト、メモリ、コネクタ、スキル、タスクの自動化、Claude Code、Claude Duet、API まで、2026年12月時点の公式情報をもとに33章でまとめました。"
permalink: /claude-manual/
date: 2026-12-17 17:00:00 +0900
updated: 2026-12-17
image: /assets/images/thumbs/claude-manual.png
thumb: /assets/images/thumbs/claude-manual-sq.png
reading: true
---

<div class="manual" markdown="1">

はじめてClaudeを触る人が最初の会話をするところから、仕事を丸ごと任せる、定期作業を自動で回す、プログラムを書かせるところまで。2026年12月時点の公式情報をもとに、初級・中級・上級の3段階、33章にまとめました。

<p class="manual-meta">書いた人：<a href="{{ '/profile/' | relative_url }}">qsuke33</a>（資格のない会社員。毎日Claudeを使っている個人の立場で書いています）<br>情報の基準日：2026年12月17日（最終更新：{{ page.updated | date: '%Y年%-m月%-d日' }}）／ 公式ヘルプ・公式発表をもとにした非公式まとめです。Anthropic社の公式文書ではありません。</p>

<div class="manual-guide" markdown="1">
**どこから読む？**

- **はじめて使う人**：[初級編](#part1)（1〜10章）を上から順に
- **毎日使っているけれど、もっと活用したい人**：[中級編](#part2)（11〜19章）
- **仕事を任せたい・自動化したい・プログラムを書く人**：[上級編](#part3)（20〜27章）
- **困ったとき・調べたいとき**：[困りごとQ&A](#ch30)、[目的別レシピ](#ch31)、[用語集](#ch32)
</div>

<nav class="manual-toc" id="toc" aria-label="目次" markdown="1">
**目次**

<p class="toc-part">初級編：まず使ってみる</p>

1. [このマニュアルについて](#ch1)
2. [Claudeとは：2026年12月の全体像](#ch2)
3. [始め方：アカウントとアプリ](#ch3)
4. [プランと料金の選び方](#ch4)
5. [画面の見方と最初の会話](#ch5)
6. [頼み方の基本：伝わるプロンプト](#ch6)
7. [ファイルや画像を渡す](#ch7)
8. [Web検索とリサーチ](#ch8)
9. [スマホ・音声・Apple Watch](#ch9)
10. [使用量と上限のしくみ](#ch10)

<p class="toc-part">中級編：自分用に育てる</p>

{:start="11"}
11. [モデル・Effort・思考の設定](#ch11)
12. [成果物を作る：ファイルとアーティファクト](#ch12)
13. [「Claudeへの指示」で好みを伝える](#ch13)
14. [プロジェクトでテーマごとに分ける](#ch14)
15. [メモリ・チャット検索・シークレットチャット](#ch15)
16. [コネクタ：普段のアプリとつなぐ](#ch16)
17. [スキル：「いつものやり方」を教える](#ch17)
18. [プラグインとディレクトリ](#ch18)
19. [Office・Google・Slackの中で使う](#ch19)

<p class="toc-part">上級編：任せる・自動化する・作る</p>

{:start="20"}
20. [仕事を丸ごと任せる（統合されたClaude）](#ch20)
21. [スケジュールタスクで定期作業を自動化](#ch21)
22. [ブラウザ操作とコンピュータ操作](#ch22)
23. [Claude Code 入門](#ch23)
24. [Claude Code 応用](#ch24)
25. [Claude Duet：先回りするアシスタント](#ch25)
26. [API と Agent SDK（開発者向け）](#ch26)
27. [プロンプト上級テクニック](#ch27)

<p class="toc-part">共通：困ったとき・調べたいとき</p>

{:start="28"}
28. [使用量を長持ちさせるコツ](#ch28)
29. [安全・プライバシーの注意点](#ch29)
30. [よくある困りごとQ&A](#ch30)
31. [目的別レシピ早見表](#ch31)
32. [用語集](#ch32)
33. [参考リンク（公式）](#ch33)
</nav>

<h2 class="part-head" id="part1">初級編：まず使ってみる</h2>

### 1. このマニュアルについて {#ch1}

- **対象**：はじめてClaudeを使う人から、仕事で毎日使っている人、プログラムを書く人まで
- **読み方**：初級編は上から順に。中級・上級は必要な章だけ読んでも分かるように書いています
- **基準日**：2026年12月17日時点の公式ヘルプ・料金ページ・変更履歴（Changelog）。料金や画面の名前は変わることがあります
- **表記**：メニュー名は英語版の表記を使っています（日本語表示では訳が違う場合があります）
- **出典**：各章の最後に、確認した公式ページを載せています

<p class="callout">このページは個人が書いた非公式のまとめです。最新・正確な情報は、必ず公式ページで確かめてください。</p>

### 2. Claudeとは：2026年12月の全体像 {#ch2}

Claude（クロード）は、Anthropic（アンスロピック）社が作っているAIアシスタントです。質問に答えるだけでなく、**文書・スライド・表を作る、調べものをまとめる、アプリとつないで作業する、決まった時間に自動で動く、プログラムを書く**ところまでこなします。

#### 2026年の大きな変化

| 時期 | できごと |
| --- | --- |
| 9月16日 | チャットとCowork（作業を任せる機能）が一つの「Claude」に統合（段階的に展開） |
| 9月22日〜10月7日 | Opus 5.5、Sonnet 5.5、Haiku 5.5 が登場 |
| 10月8日 | Docs・Slides・Design が正式版になり、無料プランでも使えるように |
| 10月21日 | 先回り型の新アプリ Claude Duet が研究プレビューで登場 |
| 10月30日 | 「Max 20x」プランが「Ultra」に名前変更（料金は同じ） |
| 11月9日 | 最上位モデル Claude Fable 5.2 が登場 |
| 12月1日 | Apple Watch 版が登場 |
| 12月10日 | Claude Duet が研究プレビューを卒業し、待機リストなしに |
| 12月14日 | Claude Design が Claude の中に統合され、単独サイトは終了 |

#### いま選べるモデル

| モデル | 位置づけ | 向いている使い方 |
| --- | --- | --- |
| Claude Fable 5.2 | 最も高性能な最上位モデル（11月9日公開） | 最難関の技術的な仕事、長時間の大仕事 |
| Claude Opus 5.5 | 普段使いの主力。公式も「最初に選ぶならこれ」と案内（9月22日公開） | 迷ったらこれ。仕事全般、資料作成、コーディング |
| Claude Sonnet 5.5 | Opus 5.5 より速く、軽い（9月28日公開） | 日常の作業、速さ重視 |
| Claude Haiku 5.5 | 最も速い小型モデル（10月7日公開） | 簡単な質問、大量の定型処理 |

古いモデルは順にメニューから外れています（Haiku 4.5は10月29日、Sonnet 4.6は12月8日に外れました）。

#### Claudeを使える場所

| 場所 | 内容 |
| --- | --- |
| Web（claude.ai） | ブラウザで使う基本の窓口 |
| デスクトップアプリ | Mac・Windows。Linux はベータ。PC内のファイルやブラウザ操作もここから |
| スマホアプリ | iPhone・Android。ホーム画面ウィジェット（ベータ）もあり |
| Apple Watch | 腕時計から声で会話（全プラン） |
| Claude in Chrome | Chrome の拡張機能。ブラウザ上の操作を手伝う（有料プラン） |
| Excel・PowerPoint・Word・Outlook・Google Workspace・Slack | 普段のアプリの中から使う（19章） |
| Claude Code | プログラムを書く人向け（23〜24章） |
| Claude Duet | 自分から声をかけてくるアシスタントアプリ（25章） |

<p class="src">出典：<a href="https://www.anthropic.com/news/models">Anthropic「Models」</a>／<a href="https://claude.com/changelog">Claude Changelog</a>／<a href="https://claude.com/download">ダウンロードページ</a></p>

### 3. 始め方：アカウントとアプリ {#ch3}

1. **アカウントを作る**：ブラウザで claude.ai を開き、画面の案内に沿って登録します。まずは無料プランで十分です
2. **アプリを入れる（任意）**：PCで本格的に使うならデスクトップアプリ（[公式ダウンロードページ](https://claude.com/download)）、外出先ではスマホアプリ。どれも同じアカウントで会話が共有されます
3. **最初の設定を3つだけ**（どれも後から変えられます）
   - 「Claudeへの指示」に、呼び方や答え方の好みを書く（13章）
   - メモリを使うかどうかを確認（15章）
   - 学習への利用の設定を確認（29章）

#### デスクトップアプリでできること

- 自分のPCのフォルダを読み書きさせる
- アプリの中のブラウザで、Webサイトを操作させる
- パソコン自体を操作させる（コンピュータ操作。22章）

Linux 版はベータで、チャットは全プランで使えますが、Claude Code と Cowork には有料プランが必要です。コンピュータ操作と音声入力は Linux ではまだ使えません。

<p class="src">出典：<a href="https://claude.com/download">ダウンロードページ</a></p>

### 4. プランと料金の選び方 {#ch4}

**目安：まずは無料 → 毎日使うならPro → 一日中使うならMax → 長い作業を回し続けるならUltra。**

| プラン | 月額（米ドル） | 中身 |
| --- | --- | --- |
| Free | $0 | 使用量は少なめ。Sonnet・Haiku。Web検索、ファイル作成、メモリ、コネクタ、Docs・Slides・Design。プロジェクトは5個まで |
| Pro | $20（年払いは月$17相当、年$200） | Opus も使える。Claude Code、Claude Duet、プロジェクト無制限、タスクの依頼とスケジュール、リサーチ、Claude in Chrome、Microsoft 365 連携、Sheets（ベータ）など。Fable は利用クレジットで |
| Max | $100 | Pro の5倍の使用量。Fable を週の上限の半分まで。新機能の先行利用、混雑時の優先、毎月$100分のAPIクレジット |
| Ultra | $200 | 週の使用量は Pro の10倍。確認済みのアカウントは5時間ごとの上限なし。Fable は別枠の週上限。毎月$200分のAPIクレジット。旧「Max 20x」 |
| Team | 標準席 $25（年払い$20）／プレミアム席 $125（年払い$100） | 2〜150人。プレミアム席は標準席の5倍の使用量。SSO、共有APIクレジット。初期設定で内容を学習に使わない |
| Enterprise | $20/席（年払い、20席から）＋使った分 | 大企業向け。管理・監査機能 |

料金は公式サイトの米ドル表記（Web契約）です。スマホアプリ経由の契約は金額が違う場合があります。

#### 知っておきたいこと

- **上限は「5時間ごと」と「週ごと」の二段構え**です（10章）
- **利用クレジット（usage credits）**：上限に達しても、前もって設定しておけば API と同じ料金で使い続けられます。Settings → Usage でオンにし、月の上限額を決めます。2026年12月7日以降に買ったクレジットは原則12か月で期限切れになり、原則返金されません
- **Max・Ultra・Team に付く毎月のAPIクレジット**は、自作アプリなどを動かすためのもので、上記の利用クレジットには使えません
- **Fable と Pro**：11月9〜16日の1週間だけ Pro でも Fable が使えましたが、今は利用クレジットでの利用です
- **アップグレードはすぐ反映**されます

<p class="src">出典：<a href="https://claude.com/pricing">料金プラン</a>／<a href="https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan">Ultra プランとは</a>／<a href="https://support.claude.com/en/articles/11049741-what-is-the-max-plan">Max プランとは</a>／<a href="https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans">利用クレジット</a>／<a href="https://support.claude.com/en/articles/17506494-claude-fable-5-2-launch-offers">Fable 5.2 の公開記念特典</a></p>

### 5. 画面の見方と最初の会話 {#ch5}

#### 画面の主な部分

| 場所 | 役割 |
| --- | --- |
| 入力欄 | ここに頼みごとを書く。左の「＋」からファイル添付・コネクタ・リサーチなど |
| 送信ボタン横のモデル名 | モデル・Effort・思考の切り替え（11章） |
| 左のサイドバー | 新しいチャット、最近の会話（Recents）、プロジェクト、ライブラリ（作ったもの）など |
| 右上のゴーストアイコン | シークレットチャット（履歴に残らない会話。15章） |
| 左下の自分の名前 | 設定（Settings）を開く |

**新しい見た目（ベータ）**：Free・Pro・Max・Ultra で、サイドバーが「ピン留め・セクション・最近・プロジェクト・ライブラリ・Explore」に整理された新デザインが順に届いています。Cmd/Ctrl＋K で検索できます。アカウントメニューに「Back to the old look」があれば新しい見た目になっています。

#### 最初に試したい5つの頼みごと

1. 「この文章を、取引先に送る丁寧なメールにして」（下書き）
2. 「次の内容を3行で要約して」（要約）
3. 「○○と△△の違いを、初心者向けに表で比べて」（説明）
4. 「来週の旅行の持ち物リストを作って。2泊、雨の予報」（リスト化）
5. 「この写真に写っている機械の名前と使い方を教えて」（画像の読み取り）

#### 会話の基本操作

- **やり直したいとき**：「もっと短く」「3つ目の案を詳しく」と続けて頼めば直ります
- **話題が変わったら新しいチャット**にすると、答えがぶれにくく、使用量も節約できます
- **会話の共有**：Share からリンクを作れます。共有した時点までのメッセージが対象で、新しいやり取りを含めるには「Update」を押します
- **プロジェクトに移す**：会話の「⋯」→「Add to project」（14章）

<p class="src">出典：<a href="https://support.claude.com/en/articles/18694317-get-started-with-the-new-look-in-claude">新しい見た目</a>／<a href="https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing">共有</a></p>

### 6. 頼み方の基本：伝わるプロンプト {#ch6}

**「新しく入った優秀な同僚に仕事を渡す」つもりで書く**のがコツです。相手はあなたの事情を知りません。

#### 押さえる5つの要素

1. **目的**：何のための作業か（例：月曜の会議で部長に説明するため）
2. **背景**：前提、読み手、制約（例：読み手は技術に詳しくない）
3. **成果物の形**：文章・表・スライド・Excel、長さや枚数
4. **材料**：参考資料、データ、過去の良い例
5. **判断基準**：何を優先するか、やってはいけないこと

#### 悪い例と良い例

| 悪い例 | 良い例 |
| --- | --- |
| 「報告書を書いて」 | 「添付の不具合データ（3か月分）をもとに、部長向けの改善報告書を作って。A4で2ページ以内、原因・対策・効果の順。専門用語には一言説明を」 |
| 「このメールを直して」 | 「取引先への納期遅延のお詫びメール。丁寧だけど言い訳がましくなく。新しい納期は12月20日、部分納品も提案したい」 |
| 「いい感じにまとめて」 | 「この議事録から、決定事項・担当者・期限だけを表にして」 |
| 「おすすめを教えて」 | 「予算3万円、通勤で使うワイヤレスイヤホンを3つ。重視するのはノイズキャンセルと電池の持ち」 |

#### すぐ効く7つのテクニック

1. **例を見せる**：過去の良い例を貼ると、文体や形式がそろいます
2. **質問させる**：「不明点があれば作業前に質問して」で的外れを防げます
3. **段階を分ける**：「まず構成案 → 確認後に本文」
4. **直してほしい点を具体的に**：「もっと良く」ではなく「3段落目を半分の長さに」
5. **否定より肯定で**：「専門用語を使わないで」より「中学生にもわかる言葉で」
6. **出典を求める**：調べものは「出典を付けて」で確認しやすくなります
7. **確信の度合いを聞く**：「分からない部分は分からないと書いて」で思い込みを減らせます

さらに踏み込んだ書き方は[27章](#ch27)へ。

### 7. ファイルや画像を渡す {#ch7}

入力欄の「＋」またはドラッグ＆ドロップで、ファイルを渡せます。

| 項目 | 内容 |
| --- | --- |
| 読めるファイル | PDF、Word（DOCX）、CSV、TXT、HTML、ODT、RTF、EPUB、JSON、Excel（XLSX。コード実行がオンのとき） |
| 画像 | JPEG、PNG、GIF、WebP（最大 8000×8000 ピクセル） |
| チャットでの上限 | 1ファイル最大500MB、1チャット20ファイルまで |
| PDFの読み方 | 100ページ以下は文字と図表の両方、101〜1000ページは文字だけ、1000ページ超は不可 |
| プロジェクトのファイル | 1ファイル30MBまで。数の制限はなく、全体が収まる範囲で |

#### 上手な渡し方

- **何を見てほしいかを書く**：「このPDFの3章だけ」「表の数字が合っているか」
- **スクリーンショットも有効**：画面のエラー表示や設定画面を撮って「これはどういう意味？」
- **写真から文字や表を起こす**：「この手書きメモを表にして」
- 大きなファイルは必要な部分だけにすると、速く、使用量も節約できます

<p class="src">出典：<a href="https://support.claude.com/en/articles/8241126-upload-files-to-claude">ファイルのアップロード</a></p>

### 8. Web検索とリサーチ {#ch8}

#### Web検索

Claude は必要に応じてWebを検索し、答えに出典（引用元）を付けます。

- **統合された新しいClaude**では、オン・オフの切り替えはなく、役立つときに自動で検索します
- **従来の画面**では、「＋」→「Web search」でオンにします
- Team・Enterprise は管理者が有効にしている必要があります

#### リサーチ（Research）

複数の情報源を何度も調べて、まとまったレポートにする機能です（Pro 以上）。

- 開始：「＋」→「Research」、または統合版では `/deep-research`
- Webだけでなく、つないだ Gmail・カレンダー・ドキュメントなども、毎回の許可なしに調べます
- Opus 5.5 で動きます。スマホではWebだけを調べます

**頼み方のコツ**：「何のために」「どの範囲を」「どんな形でまとめるか」を書きます。例：「中小企業向けの勤怠管理サービスを5つ、料金・無料期間・スマホ対応で比較して、出典付きの表に」

<p class="src">出典：<a href="https://support.claude.com/en/articles/10684626-enable-and-use-web-search">Web検索</a>／<a href="https://support.claude.com/en/articles/11088861-use-research-on-claude">リサーチ</a>／<a href="https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude">チャットとCoworkの統合</a></p>

### 9. スマホ・音声・Apple Watch {#ch9}

#### 音声モード

- 全プランで、iPhone・Android・デスクトップ・Web・Apple Watch で使えます
- 入力欄の音の波のアイコンで開始。初期設定はハンズフリーで、押して話す方式にも切り替えられます
- 英語以外はベータです。話す言語は Settings → Capabilities → Voice で設定します
- Fable は音声モードでは使えません。音声も通常の使用量に含まれます

#### スマホならではの使い方

- 外出先で写真を撮って質問（「この標識の意味は？」）
- 移動中に音声で考えを話し、「今の話を箇条書きに整理して」
- ホーム画面ウィジェット（ベータ、Pro・Max・Ultra）からすぐ開く

#### Apple Watch

2026年12月1日に登場し、全プランで使えます。手首から声で質問できます。

<p class="src">出典：<a href="https://support.claude.com/en/articles/11101966-use-voice-mode">音声モード</a>／<a href="https://claude.com/changelog">Changelog</a></p>

### 10. 使用量と上限のしくみ {#ch10}

| 上限 | しくみ |
| --- | --- |
| 5時間ごと | 最初のメッセージから5時間の枠が始まり、5時間後に丸ごと回復 |
| 週ごと | アカウントごとに決まった時刻にリセット。Settings → Usage で確認できる |
| Fable の週上限 | プランによっては別枠 |

- **claude.ai、デスクトップ、Claude Code の使用量は共通**です
- 公式には、各プランの具体的なメッセージ数は示されていません
- 多く消費するもの：長い会話、重いモデル、高いEffort、コネクタなどのツール、Web検索
- 上限に達したら：回復を待つ／上位プランに変える（すぐ反映）／利用クレジットを使う
- 会話が長くなると、コード実行がオンなら古いやり取りが自動で要約されます。最新モデルは最大100万トークン分の文脈を扱えます

節約のコツは[28章](#ch28)にまとめています。

<p class="src">出典：<a href="https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work">使用量と長さの上限のしくみ</a></p>

<details class="manual-faq" markdown="1">
<summary>初級編のよくある質問</summary>

**Q. 無料プランでも仕事に使える？**<br>
A. 文章の下書き、要約、Web検索、ファイル作成、Docs・Slides・Design まで使えます。毎日長く使って上限に当たるようになったら Pro を検討します。

**Q. ChatGPT など他のAIから乗り換えるには？**<br>
A. 前のAIの記憶を書き出してClaudeのメモリに取り込めます（15章）。

**Q. 日本語で使える？**<br>
A. 日本語で頼めば日本語で答えます。メニュー表示は設定や端末によって英語の部分があります。

**Q. 答えが間違っていることはある？**<br>
A. あります。数字・制度・法律・健康・お金の話は、出典を確かめてください（29章）。
</details>

<p class="back-toc"><a href="#toc">▲ 目次へ戻る</a></p>

<h2 class="part-head" id="part2">中級編：自分用に育てる</h2>

### 11. モデル・Effort・思考の設定 {#ch11}

送信ボタンの横のモデル名から、3つを切り替えられます（スマホはモデル名をタップ）。会話の途中で変えても、次の返答から反映されます。

| 設定 | 何が変わるか | 使い分け |
| --- | --- | --- |
| モデル | 頭脳そのもの | 普段は Opus 5.5 か Sonnet 5.5。軽い用事は Haiku、最難関だけ Fable。ほかは「More models」から |
| Effort | 1回の返答にかける手間。Low・Medium・High・Extra high・Max の5段階 | 定型作業は Low／Medium。High は質と速さのバランス。Extra high は長いコーディングや作業向け |
| 思考（Thinking） | 返答の前に考える過程を挟むか | 新しいモデルでは常にオン（下記） |

- 各モデルの推奨 Effort には「Default」と表示されます。迷ったらそのままでOK
- **Fable 5.2・Opus 5.5・Sonnet 5.5・Haiku 5.5 などでは、思考を切ることはできません**。深さは Effort で調整します
- Effort を上げるほど丁寧になりますが、時間と使用量が増えます

#### おすすめの組み合わせ

| やりたいこと | モデル | Effort |
| --- | --- | --- |
| メールの下書き・要約・翻訳 | Sonnet 5.5 または Haiku 5.5 | Low〜Medium |
| 報告書・資料作り・普段の仕事 | Opus 5.5 | Default（迷ったら） |
| 難しい分析・計画・長いプログラム | Opus 5.5 | High〜Extra high |
| 最難関の技術的な仕事 | Fable 5.2 | High 以上 |

<p class="src">出典：<a href="https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings">モデル・Effort・思考の設定</a></p>

### 12. 成果物を作る：ファイルとアーティファクト {#ch12}

Claude は文章で答えるだけでなく、**そのまま使える成果物**を作れます。

#### ファイルを作る

Settings → Capabilities の「Code execution and file creation」（新しい表示名は「Create and edit files」）がオンなら、Excel・PowerPoint・Word・PDF・グラフ画像・CSV などのファイルを作れます。全プランで、初期設定はオンです。作ったファイルは Google ドライブにも保存できます。

#### アーティファクト（作ったものの置き場）

| 種類 | 使えるプラン | できあがるもの・書き出し |
| --- | --- | --- |
| Docs | 全プラン | 一緒に編集・コメントできる文書。Word・PDF・Markdown・HTML・テキスト・Googleドキュメントに書き出し |
| Slides | 全プラン | スライド。PowerPoint・PDF・Googleスライドに書き出し |
| Design | 全プラン | ポスターや画面案などのデザイン。zip・PDF・PPTX・HTML に書き出し |
| Data・Sheets（ベータ）・Whiteboards（ベータ） | Pro 以上 | データ分析、数式の使える表、ホワイトボード |
| Motion（ベータ） | Team・Enterprise | 動きのある映像。MP4 に書き出し |

- 作ったものは「ライブラリ（Your library）」にまとまります。**最初は自分だけが見られる状態**で、共有や公開は自分で選びます
- AIを組み込んだツールも作れます。使う人それぞれの使用量で動くので、APIキーは不要です
- アプリとつながる・データを保存するツール（初期は100MB／2万5000件）は Pro 以上
- 作ったツールは、デスクトップアプリとしてインストールすることもできます（ベータ）
- 2026年9月16日より前に作ったアーティファクトは「旧形式」として引き続き使えます
- Claude Design は12月14日に Claude の中に統合されました（Output → Design）

#### 頼み方の例

| 作りたいもの | 頼み方 |
| --- | --- |
| 手順書 | 「この内容で社内向けの手順書を作って。図も入れて」 |
| 発表資料 | 「この分析を月曜に発表する10枚のスライドにして」 |
| 集計表 | 「この売上データで月別の集計表とグラフを」 |
| ポスター | 「A3横のイベントポスター案を3パターン」 |
| 小さなツール | 「寸法を入れると重さを計算するツールを作って」 |
| 決まった形式 | 「PowerPointファイルで」「Excelファイルで」と書く |

形式を書かなければ、Claude が合う形を選びます。できあがったものの一部を選んで「ここをこう変えて」と直すこともできます。

<p class="src">出典：<a href="https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude">ファイルの作成と編集</a>／<a href="https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them">アーティファクト</a>／<a href="https://support.claude.com/en/articles/14604416-get-started-with-claude-design">Claude Design</a></p>

### 13. 「Claudeへの指示」で好みを伝える {#ch13}

毎回同じ注文をつけているなら、「Instructions for Claude（Claudeへの指示）」に書いておきます。**すべての会話に効きます**。

- 場所：左下の自分の名前 → Settings → **Your Claude**（古い表示では「Account」など）
- 以前の Cowork の「Global instructions」もここにまとめられました

#### 書いておくと便利なこと

- 答え方：「結論から先に」「専門用語には説明を」「箇条書きは最小限」
- 自分の立場：「製造業の設計職」「プログラミング初心者」
- 前提：「単位はmm、金額は円」「日本の制度で答えて」
- 進め方：「不明点は推測せず、先に質問して」

**使い分けの目安**：どんな会話にも当てはまること → Claudeへの指示／特定テーマだけ → プロジェクト（14章）／作業の手順 → スキル（17章）

<p class="src">出典：<a href="https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features">パーソナライズ機能</a></p>

### 14. プロジェクトでテーマごとに分ける {#ch14}

プロジェクトは、**テーマ専用の部屋**です。資料と専用の指示を置いておくと、中の会話すべてがそれを前提に動きます。

#### 作り方

1. claude.ai/projects で「+ New Project」
2. 「Set project instructions」に、そのテーマの決まりごとを書く
3. 右の「+」から資料（ナレッジ）を追加
4. 既存の会話は「⋯」→「Add to project」で移せます（自分の会話を自分の非公開プロジェクトへ移す機能はベータ）

#### ポイント

- 全プランで使え、Free は5個まで
- 有料プランでは資料が多くなると自動で検索方式（RAG）に切り替わり、最大10倍ほどの量を扱えます
- **記憶はプロジェクトごと**：プロジェクトの記憶と、プロジェクト外の通常の記憶を使い、ほかのプロジェクトの記憶は混ざりません。完全に分けたいなら「Use account memory」をオフ
- Claude にはプロジェクトの名前や説明文は見えません。伝えたいことは指示や資料に書きます
- 共有（閲覧のみ／編集可）は Team・Enterprise のみ
- 使わなくなったらアーカイブ。削除は元に戻せません

#### 新しいプロジェクト（ベータ）

Pro・Max・Ultra に段階的に届いている新しい形式では、**プロジェクト全体が一つの会話**になり、Claude が裏で並行して作業を進めます（PCを閉じても続きます）。新形式のプロジェクトは共有できません。従来型にしたいときは、作成時に「Project coordinator」をオフにします。

| 使い方 | 入れておくもの |
| --- | --- |
| 業務ルール集 | 社内規格、チェックリスト、用語集 |
| 継続する案件 | 仕様書、議事録、決定事項 |
| 趣味・学習 | 機材のメモ、学習ノート |

<p class="src">出典：<a href="https://support.claude.com/en/articles/9517075-what-are-projects">プロジェクトとは</a>／<a href="https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects">プロジェクトの作成と管理</a>／<a href="https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing">共有</a></p>

### 15. メモリ・チャット検索・シークレットチャット {#ch15}

| 機能 | 内容 | 設定 |
| --- | --- | --- |
| メモリ | 会話から大事なことを覚え、次の会話で活かす。全プランで初期設定オン | Settings → Your Claude →「Generate memory from chats」 |
| チャット検索 | 「前に話した○○の件」で過去の会話を探して参照（Pro 以上） | 同じ場所の「Search and reference chats」 |
| シークレットチャット | 履歴・メモリに残らず、学習にも使われない会話（全プラン、30日保管） | 右上のゴーストアイコン。プロジェクト内では不可 |
| この会話だけメモリオフ | 履歴には残すが、記憶の読み書きをしない | 最初のメッセージの前に「＋」→ Memory オフ |

#### メモリを上手に使う

- **見る・直す**：「Your memory」の横の「Manage」。会話で「○○を覚えて」「○○は忘れて」「○○はこう変わった」と言ってもOK
- **一時停止（Pause）**：今の記憶は残し、使うのも増やすのも止める
- **リセット（Reset）**：プロジェクトの記憶も含めて完全に消す（過去の会話は消えない）
- **センシティブな話題**（健康・政治・宗教など）は初期設定では保存されません。「Include sensitive topics in memory」でオンにできます
- マイナンバーのような公的な番号や口座番号は保存されません

#### 他のAIから記憶を引っ越す

1. 前のAIに、公式ヘルプにある書き出し用の依頼文を送って記憶を出してもらう
2. Settings → Your Claude →「Import」に貼り付け、「Add to memory」

全プランで使える実験的な機能で、仕事に関する内容が中心に取り込まれます。Claude の記憶を書き出すこともできます。

<p class="src">出典：<a href="https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context">チャット検索とメモリ</a>／<a href="https://support.claude.com/en/articles/12260368-use-incognito-chats">シークレットチャット</a>／<a href="https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude">メモリの取り込みと書き出し</a></p>

### 16. コネクタ：普段のアプリとつなぐ {#ch16}

コネクタをつなぐと、Gmail・Googleカレンダー・Googleドライブ・Slack・Notion・Outlook などの中身を、Claude が読んだり書き込んだりできます。コピペで資料を渡す手間がなくなります。全プランで使えます。

#### つなぎ方

1. 「＋」→「Connectors」→「Manage connectors」（または claude.ai/connectors）
2. 使いたいサービスを探して「接続」
3. 相手のサービスでログインして許可

#### 自作・外部のコネクタ（リモートMCP）

コネクタの画面の「+ Add」→「Add custom connector」で、MCPサーバーのURLを登録できます。全プランで使えますが、**Free は1つまで**。デスクトップアプリに設定したローカルのMCPサーバーは、Web版やクラウドの作業では使えません。

#### 頼み方の例

- 「今週のカレンダーを見て、集中作業に使える空き時間を教えて」
- 「ドライブの『来年度計画』と先月の議事録を比べて、進み具合をまとめて」
- 「未読メールから返信が必要なものだけ選んで、返信の下書きを」

#### 注意

- **信頼できる開発元のものだけ**つなぎます
- 「Interactive」の印があるコネクタは、会話の中に操作画面を出せます
- Team・Enterprise では、管理者がツールごとに「常に許可／毎回確認／禁止」を決められます
- つないだアプリはいつでも切断できます

<p class="src">出典：<a href="https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities">コネクタ</a>／<a href="https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp">カスタムコネクタ</a></p>

### 17. スキル：「いつものやり方」を教える {#ch17}

スキルは、特定の作業の手順やルールをまとめた**作業マニュアル**です。登録しておくと、関係する依頼のときに Claude が自動で読み込み、毎回同じやり方で仕上げます。

- 全プランで使えます。「Code execution and file creation」がオンである必要があります
- Excel・Word・PowerPoint・PDF の公式スキルは最初から入っています
- 個人は Settings → Capabilities でオン・オフ。Team・Enterprise は管理者が有効にします
- 自動で使われないときは「○○スキルを使って」と名指しします

#### 作り方（3通り）

1. **Claude に作ってもらう**：一緒に作業したあと「今のやり方をスキルにして」
2. **画面を録画して作る**：自分の作業を録画するとスキル案ができます（Pro・Max・Ultra・Team、Mac の Cowork）
3. **自分で書く**：フォルダに skill.md を置き、フォルダごと ZIP にしてアップロード。一覧は claude.ai/customize/skills/yours

#### skill.md の最小形

```markdown
---
name: monthly-report
description: 月次報告書を作るときに使う。導入・実績表・課題・来月の計画の順で作る
---

# 月次報告書の作り方
1. 実績には前月比を必ず付ける
2. 課題は「事実 → 原因 → 対策」の順
3. A4で2ページ以内
```

| 項目 | 決まり |
| --- | --- |
| name | 64文字以内 |
| description | 1,024文字以内。「何をするか」と「いつ使うか」を書く。Claude はこれを見て使うかどうか決めるので一番大事 |
| ZIP の作り方 | フォルダそのものが ZIP の一番上に来るように |

- 他人が作ったスキルは、外部への接続や不審な処理がないか確かめてから使います
- ディレクトリのスキルは閲覧専用です。変えたいときはダウンロードして自分用に直し、アップロードします

<p class="src">出典：<a href="https://support.claude.com/en/articles/12512180-use-skills-in-claude">スキルの使い方</a>／<a href="https://support.claude.com/en/articles/12512198-how-to-create-custom-skills">スキルの作り方</a></p>

### 18. プラグインとディレクトリ {#ch18}

**プラグイン**は、スキル・コネクタ・サブエージェントをひとまとめにした「業務セット」です。全プランで、Web・デスクトップのチャット・Cowork で使え、Claude Code にも同期されます。

- 入れ方：Customize → Plugins → Discover →「Add」
- 使い方：入力欄で「/」を打つと、プラグインのスキルを呼び出せます
- 自作もできます。「Plugin Create」プラグインが作るのを手伝ってくれます
- 対応するプラグインには、Claude のアカウントでログインできます（ベータ）

**ディレクトリ**（claude.ai/customize の Discover タブ）では、スキル・コネクタ・プラグインを一か所で探せます。

<p class="src">出典：<a href="https://support.claude.com/en/articles/13837440-use-plugins-in-claude">プラグイン</a>／<a href="https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory">ディレクトリ</a>／<a href="https://claude.com/changelog">Changelog</a></p>

### 19. Office・Google・Slackの中で使う {#ch19}

| アプリ | 状況（2026年12月） |
| --- | --- |
| Excel・PowerPoint・Word | Claude をアプリの中から使える。12月には PowerPoint で複数スライドの一括作成、Word で修正履歴付きの提案（赤入れ）が加わった |
| Outlook | 11月17日に正式版。有料プラン全部で使える。個人の Outlook.com・Hotmail は無料プランでもつなげる |
| Google Workspace | アドオンが有料プランで公開ベータ（10月6日〜） |
| Slack | Slack の中から使える。Claude Code も Slack から動かせる |

普段のアプリを離れずに、「この表から異常値を探して」「このメールに返信の下書きを」と頼めるのが利点です。

<p class="src">出典：<a href="https://claude.com/download">ダウンロードページ</a>／<a href="https://claude.com/changelog">Changelog</a></p>

<p class="back-toc"><a href="#toc">▲ 目次へ戻る</a></p>

<h2 class="part-head" id="part3">上級編：任せる・自動化する・作る</h2>

### 20. 仕事を丸ごと任せる（統合されたClaude） {#ch20}

2026年9月16日から、**チャットとCoworkが一つの入力欄に統合**されました。簡単な質問か、何段階もある作業かを Claude が判断します。Pro・Max・Ultra には段階的に届いており、入力欄にまだ「Chat」と「Cowork」の切り替えがあれば、まだ届いていません（届くと元には戻せません）。Team・Enterprise は管理者の設定によります。

#### 作業はクラウドで進む

- 2026年10月6日から、Pro・Max・Ultra の新しい作業は**どの端末から頼んでもクラウドで動きます**。PCを閉じても続き、スマホで結果を見られます
- PC内のファイル、内蔵ブラウザ、コンピュータ操作を使うときだけ、デスクトップアプリを開いておく必要があります
- 作業は「Tasks」一覧で確認でき、途中で止めたり方向を変えたりできます

#### 大きな仕事を頼む型

1. **ゴール**：「○○を比較して、上司に出す提案書に」
2. **材料**：添付ファイル、つないだアプリ、調べる範囲
3. **仕上がり**：「Docsで」「10枚のスライドで」「出典付きで」
4. **判断の任せ方**：「迷ったら妥当な方で進めて、最後にまとめて報告して」

#### 承認モード：どこまで自分で進めさせるか

| モード | 動き | 向いている場面 |
| --- | --- | --- |
| Manual | 操作のたびに確認を求める | 慣れるまで、大事なアカウントを扱うとき |
| Auto | 自動の安全チェックで危ない操作を止めながら進める（見落としはあり得る） | 調査や資料作りなど、取り返しのつく作業 |
| Skip | 止まらず、チェックもしない | 安全な環境で、内容を理解している上級者のみ |

Auto は Pro・Max・Ultra・Team で初期設定になりつつあり、Enterprise は Manual が初期設定です。コネクタのツールごとに「Always ask（毎回確認）」も設定できます。つないだフォルダのファイルを完全に削除する前には確認が入ります。

<p class="src">出典：<a href="https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude">チャットとCoworkの統合</a>／<a href="https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork">Cowork を始める</a>／<a href="https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile">Web・デスクトップ・スマホでのCowork</a></p>

### 21. スケジュールタスクで定期作業を自動化 {#ch21}

有料プランなら、決まった時間に作業を自動で実行できます。

- **作り方**：会話で内容を伝えて「Schedule」を押す、または「Scheduled」→「New task」→「Create with Claude」か「Set up manually」
- **頻度**：毎時・毎日・毎週・平日・手動
- **PCがスリープ中でもクラウドで動きます**。フォルダを選ぶと「Require this computer」（このPCが必要）になります
- 一時停止・再開・削除・今すぐ実行ができます
- 毎回が別の作業なので、**指示はそれだけで完結するように**書きます（「前回の続き」は通じません）

#### 例

- 「平日の朝8時、前日のメールとSlackから対応が必要なものをまとめて」
- 「毎週金曜、業界ニュースを5本選んで要約し、Docsにまとめて」
- 「毎月1日、先月の売上ファイルを集計してグラフ付きの報告に」

頻度を上げすぎると使用量を消費します。

<p class="src">出典：<a href="https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork">スケジュールタスク</a></p>

### 22. ブラウザ操作とコンピュータ操作 {#ch22}

| 機能 | できること | 使えるプラン |
| --- | --- | --- |
| 内蔵ブラウザ | デスクトップアプリ内のブラウザでサイトを開き、読む・入力する。自分のタブやログインには触れない | Pro・Max・Ultra（Team・Enterprise は管理者が止めていなければ） |
| Claude in Chrome | 普段の Chrome の横のパネルから、ページを読む・クリック・入力。ショートカットや予定実行も | 有料プラン。Google Chrome のみ（他のChromium系ブラウザ・スマホは不可） |
| コンピュータ操作 | 画面を見ながら、許可したアプリをクリックや入力で操作 | Pro・Max・Ultra。Team・Enterprise はベータ |

#### 内蔵ブラウザ

- Chrome・Edge・Brave・Chromium・Firefox からクッキーを取り込めます（Safari は不可）
- どのブラウザを使うかは Settings → Cowork →「Preferred browser」
- パスワード・カード番号・確認コードなどを見ないように作られていますが、完全ではありません
- 危険度の高いサイトはブロック。初めてのサイトで操作する前には確認があります

#### Claude in Chrome の安全な使い方

- **使えない・しない操作**：株などの売買、画像認証（CAPTCHA）の突破、機密情報の入力 など
- 金融サイトは事前の許可が必要。ダウンロードや機密情報の入力は確認が入ります
- サイドパネルは初期設定が「自動で承認」なので、慣れるまでは見守りながら
- **ブラウザのプロフィールを分ける**、信頼できるサイトから始める、おかしいと思ったら止める
- ブラウザでの購入なども含め、操作の責任は自分にあります
- 1Password でのログイン（ベータ、Mac）に対応。Claude はパスワードを見ません

#### コンピュータ操作

- Settings → Capabilities →「Enable computer use」でオン
- ブラウザや多くの取引・暗号資産アプリは「見るだけ」、ターミナルやエディタは「クリックのみ」、音楽・動画・電子書籍アプリは初期設定でブロック
- 隔離された環境（サンドボックス）ではありません。スクリーンショットは会話に保存されます
- 止めるときは Stop か Esc

<p class="src">出典：<a href="https://support.claude.com/en/articles/16607400-use-the-built-in-browser-in-claude-cowork">内蔵ブラウザ</a>／<a href="https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome">Claude in Chrome</a>／<a href="https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely">Claude in Chrome を安全に使う</a>／<a href="https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork">コンピュータ操作</a></p>

### 23. Claude Code 入門 {#ch23}

Claude Code は、**プログラムのフォルダを丸ごと読んで、修正・テスト・実行まで自分で進める**開発用のエージェントです。Claude の有料プランか、Console（API）アカウントで使えます。

#### 使える場所

- ターミナル
- VS Code・Cursor・JetBrains
- デスクトップアプリの Code タブ（有料プラン）
- Web（claude.ai/code。iPhone・Android アプリからも）
- Slack

#### インストール

```bash
# macOS・Linux・WSL
curl -fsSL https://claude.ai/install.sh | bash

# Windows（PowerShell）
irm https://claude.ai/install.ps1 | iex

# 入ったか確認
claude --version
```

Homebrew（`brew install --cask claude-code`）や WinGet（`winget install Anthropic.ClaudeCode`）でも入れられます。プログラムのフォルダに移動して `claude` と打てば始まります。

#### 最初に覚えること

1. **目的を伝えるだけでいい**：「このバグを直して、テストも通して」「この機能を追加して」
2. **CLAUDE.md**：フォルダに置くと、毎回最初に読まれる「このプロジェクトのルール」。AGENTS.md にも対応
3. **権限モード**：どこまで勝手に進めるかを Shift＋Tab で切り替え

| モード | 動き |
| --- | --- |
| default（手動） | ファイル変更やコマンドのたびに確認 |
| acceptEdits | ファイルの編集は確認なし |
| plan | まず計画だけ立てる。`/plan` を先頭に付けても同じ |
| auto | 分類器が危ない操作を見張りながら進める（新しい版では初期設定） |
| dontAsk・bypassPermissions | 確認なし。隔離した環境でのみ |

<p class="callout">プログラムを書かない人は、通常の Claude で「○○するツールを作って」と頼むだけでも十分実用的です（12章）。</p>

<p class="src">出典：<a href="https://code.claude.com/docs/en/overview">Claude Code 概要</a>／<a href="https://code.claude.com/docs/en/permission-modes">権限モード</a></p>

### 24. Claude Code 応用 {#ch24}

| 機能 | 何ができるか |
| --- | --- |
| スキル・スラッシュコマンド | よく使う作業を `/名前` で呼び出す。通常の Claude で作ったスキルも使える |
| フック（hooks） | 「ファイルを保存したら整形する」など、決まった時点で自動処理を挟む |
| MCP | 外部のツールやデータにつなぐ。有料プランなら、Claude Code からリモートMCPを通常のClaudeのコネクタとして追加できる |
| サブエージェント | 調査やレビューなどを別の担当に分けて並行して進める |
| バックグラウンド実行 | 長い作業を裏で進める |
| `claude -p` | 一回きりの指示を実行して結果を出す（スクリプトに組み込む） |
| GitHub Actions | プルリクエストなどをきっかけに動かす |
| 音声での会話（ベータ） | Web とデスクトップで、声で指示（Pro・Max・Ultra・Team） |
| SSH 接続 | デスクトップの Code タブから別のマシンで作業 |

#### スケジュールタスク（旧ルーチン）

- クラウドで、**予定・API 呼び出し・GitHub のイベント**をきっかけに動きます（研究プレビュー）
- 作り方：claude.ai/code/routines か `/schedule`
- 最短1時間ごと。1アカウント1時間100回まで。プランの使用量を使います

#### Remote Control

自分のPCで動いている Claude Code を、スマホやWebから操作する機能です。

- 開始：`claude remote-control`、または会話中に `/remote-control`（`/rc`）
- Pro・Max・Ultra・Team・Enterprise。API キーでは使えません
- 外向きの HTTPS 通信だけを使い、PCの受信ポートは開けません

<p class="src">出典：<a href="https://code.claude.com/docs/en/overview">Claude Code 概要</a>／<a href="https://code.claude.com/docs/en/routines">スケジュールタスク</a>／<a href="https://code.claude.com/docs/en/remote-control">Remote Control</a>／<a href="https://claude.com/changelog">Changelog</a></p>

### 25. Claude Duet：先回りするアシスタント {#ch25}

Claude Duet は、**自分から声をかけてくる**アシスタントアプリです。2026年10月21日に研究プレビューとして始まり、**12月10日に待機リストなしの提供に移りました**。

| 項目 | 内容 |
| --- | --- |
| 使えるプラン | Pro・Max・Ultra・Team（Team は12月17日から自動でオン）。Enterprise は限定ベータ、Free は対象外 |
| 使える国 | 支払い地域で153か国。英国・スイス・EEA は待機リスト |
| アプリ | iPhone・Android・Mac（Apple シリコン、macOS 26.5 以降）、Web |
| 料金 | 追加料金なし。プランの使用量を使う（朝のまとめと声かけは週の上限にだけ数える） |

#### できること

- **毎朝のまとめ（モーニングブリーフ）と、日中の声かけ**
- メインの会話と、話題ごとの「チャンネル」（記憶は共有）
- タスクの一覧、定期実行とリマインダー
- 資料などを作る「Make」
- クラウドのブラウザでの作業（必要なときは自分が操作を代われる）
- Claude Code の作業を始める、音声での会話

#### 安全のしくみ

- **メール送信や支払いなど、大事な操作の前には確認**を求めます。決まりごとは Settings → Rules で
- 買い物には、承認した金額だけ使える使い捨てカードを使います（Link・Shop Pay は米国のみ）
- 電話やSMS送信、証券の売買、口座間の資金移動、他人のアカウントの操作はしません

Duet のどこに何を頼むかは、[Claude Duet、どこに頼む？ 使い分けガイド]({{ '/claude-duet-guide/' | relative_url }})にまとめています。

<p class="src">出典：<a href="https://support.claude.com/en/articles/17631495-get-started-with-claude-duet">Claude Duet を始める</a>／<a href="https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac">Mac 版 Claude Duet</a>／<a href="https://claude.com/changelog">Changelog</a></p>

### 26. API と Agent SDK（開発者向け） {#ch26}

自分のアプリや業務システムに Claude を組み込むなら API を使います。**アプリのプランとは別料金**（使った分だけ）です。Max・Ultra・Team に付く毎月のAPIクレジットはここで使えます。

#### 始め方

1. platform.claude.com でアカウントを作り、APIキーを発行
2. キーを環境変数 `ANTHROPIC_API_KEY` に入れる
3. SDK を入れる：`pip install anthropic`（Python）／`npm install @anthropic-ai/sdk`（TypeScript）

#### いまのモデルID と料金（100万トークンあたり、入力／出力）

| モデル | ID | 料金 |
| --- | --- | --- |
| Opus 5.5（最初に選ぶならこれ） | `claude-opus-5-5` | $4／$20 |
| Fable 5.2 | `claude-fable-5-2` | $8／$40 |
| Sonnet 5.5 | `claude-sonnet-5-5` | $2／$10 |
| Haiku 5.5 | `claude-haiku-5-5` | $0.10／$0.50〜 |

どれも最大100万トークンの文脈と、最大12万8千トークンの出力に対応しています。

#### Agent SDK

Claude Code と同じ道具立て（ファイル操作、コマンド実行など）を、Python や TypeScript のライブラリとして使えます。自分専用のエージェントを作る土台になります。APIキーで認証します。

<p class="src">出典：<a href="https://platform.claude.com/docs/en/get-started">API を始める</a>／<a href="https://platform.claude.com/docs/en/models/overview">モデル一覧</a>／<a href="https://code.claude.com/docs/en/agent-sdk/overview">Agent SDK</a></p>

### 27. プロンプト上級テクニック {#ch27}

6章の基本に慣れたら、次を試してください。

1. **役割と読み手を分けて書く**：「あなたは○○の専門家」より「読み手は○○で、△△を判断するために読む」の方が効きます
2. **材料と指示を区切る**：長い資料は「―資料ここから―」「―資料ここまで―」のように区切り、指示は最後に
3. **完成の条件を書く**：「次の3点を満たしたら完成：①… ②… ③…」
4. **自分で確認させる**：「書き終えたら、元の資料と数字が合っているか見直して、違えば直して」
5. **案を複数出させてから選ぶ**：「方向性の違う案を3つ。それぞれの長所と短所も」
6. **反対意見を求める**：「この計画の弱点を、厳しめに5つ挙げて」
7. **推測と事実を分けさせる**：「確認できたことと推測を分けて書いて」
8. **うまくいった会話をスキルにする**：同じ頼みを3回したらスキル化の合図（17章）
9. **長い仕事は任せ方まで書く**：「迷ったら止まらず妥当な方で進め、最後に判断した点を一覧にして」（20章）
10. **スケジュール用の指示は単体で完結**：毎回まっさらな状態で動くので、前提をすべて書く（21章）

<p class="back-toc"><a href="#toc">▲ 目次へ戻る</a></p>

<h2 class="part-head" id="part4">共通：困ったとき・調べたいとき</h2>

### 28. 使用量を長持ちさせるコツ {#ch28}

1. **用事に合うモデルを選ぶ**：翻訳・要約は Sonnet や Haiku で十分
2. **Effort を下げる**：定型作業は Low／Medium
3. **話題が変わったら新しい会話に**：長い会話は毎回それまでの内容を読み直します
4. **使わないコネクタはオフ**：コネクタなどのツールは多く消費します
5. **検索が不要なら「Webは調べないで」**と書く
6. **プロジェクトの指示は短く、使わない資料は外す**
7. **大きなファイルは必要な部分だけ**
8. **一度で伝わる頼み方を**：やり直しの往復が一番の無駄（6章）
9. **スケジュールタスクの頻度は控えめに**
10. **それでも足りなければ**：上位プランか利用クレジット（4章）

<p class="src">出典：<a href="https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work">使用量と長さの上限のしくみ</a></p>

### 29. 安全・プライバシーの注意点 {#ch29}

#### 学習への利用とデータの保存

- Free・Pro・Max（その上での Claude Code も含む）では、Settings → Privacy の「Help Improve our AI models」で、会話を学習に使うかどうかを選べます。オフにすると、今後の学習に新しい会話も保存済みの会話も使われません（安全のために問題とされた会話は別）
- 削除した会話は30日以内に保存先から消えます
- 学習への利用をオンにしている場合、会話は個人が特定されない形で最長5年保存されることがあります
- シークレットチャットは学習に使われません
- Team は初期設定で内容を学習に使いません

#### 使うときの心得

- **答えは確かめる**：数字・法律・医療・お金は、出典や専門家で裏を取る
- **秘密情報を入れない**：パスワード、カード番号、マイナンバーなどは原則入力しない。勤務先の規定に従う
- **公開範囲を意識**：作ったものは最初は自分だけ。リンク共有すると他の人も見られます
- **外部の文章に潜む「指示」に注意**：Webページやメールに、AIを操ろうとする文章が仕込まれていることがあります（プロンプトインジェクション）。対策はされていますが危険はゼロではありません。大事な操作は Manual モードで
- **スキル・コネクタ・プラグインは出どころを確認**
- **記憶を管理**：メモリの中身は確認・削除できます。残したくない話はシークレットチャットで

<p class="src">出典：<a href="https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings">学習への利用の設定</a>／<a href="https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data">データの保存期間</a>／<a href="https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely">Claude in Chrome を安全に使う</a></p>

### 30. よくある困りごとQ&A {#ch30}

<div class="manual-faq-list" markdown="1">

<details markdown="1">
<summary>入力欄にまだ「Chat」と「Cowork」の切り替えがある</summary>
統合版がまだ届いていません。段階的な展開中なので、それまでは従来どおり使えます（20章）。
</details>

<details markdown="1">
<summary>「上限に達しました」と出る</summary>
5時間枠なら時間がたてば回復します。頻繁なら、モデルと Effort を見直すか（11章）、上位プランか利用クレジットを検討します（4章、28章）。
</details>

<details markdown="1">
<summary>前に話したことを覚えていない</summary>
メモリとチャット検索がオンか確認します（15章）。プロジェクトの中と外では記憶が分かれる点にも注意。「前に話した○○の件を探して」と頼むのも手です。
</details>

<details markdown="1">
<summary>スキルが使われない</summary>
スキルと「Code execution and file creation」がオンか確認し、「○○スキルを使って」と名指しします。description に「いつ使うか」を具体的に書き直すと改善します（17章）。
</details>

<details markdown="1">
<summary>コネクタが出てこない・つながらない</summary>
相手のサービスへのログイン状態を確認します。Team・Enterprise は管理者が許可しているか確認。無料プランのカスタムコネクタは1つまでです（16章）。
</details>

<details markdown="1">
<summary>返答が長すぎる・硬すぎる</summary>
「Claudeへの指示」に「簡潔に、結論から」などと書きます（13章）。
</details>

<details markdown="1">
<summary>途中で方向がずれた</summary>
作業を止めて「○○ではなく△△の方向で」と伝えます。長くこじれたら、要点をまとめて新しい会話でやり直す方が早いです。
</details>

<details markdown="1">
<summary>思考（Thinking）の切り替えが見つからない</summary>
新しいモデルでは思考は常にオンで、切り替えはありません。深さは Effort で調整します（11章）。
</details>

<details markdown="1">
<summary>Fable が選べない</summary>
Pro では利用クレジットでの利用です。音声モードでも使えません（4章、9章）。
</details>

<details markdown="1">
<summary>設定の場所が見つからない</summary>
画面の構成は時期や端末で変わります。公式ヘルプセンター（support.claude.com）で機能名を検索するのが確実です。
</details>

</div>

### 31. 目的別レシピ早見表 {#ch31}

| やりたいこと | 使う機能 | 一言で頼むなら |
| --- | --- | --- |
| メールの下書き | 通常の会話 | 「この内容で丁寧なお詫びメールを」 |
| 会議資料 | Slides | 「この資料をもとに10枚のスライドに」 |
| 報告書・手順書 | Docs＋スキル | 「いつもの形式で今月の報告書を」 |
| 集計・グラフ | Sheets・Data・ファイル作成 | 「このCSVを月別に集計してグラフに」 |
| 調べもの | Web検索・リサーチ | 「○○を出典付きで比較表に」 |
| 毎朝の情報整理 | コネクタ＋スケジュールタスク | 「平日の朝にメールと予定をまとめて」 |
| 繰り返す作業 | スキル | 「今のやり方をスキルにして」 |
| テーマ別の相談窓口 | プロジェクト | 資料とルールを入れたプロジェクトを作る |
| 小さな業務ツール | アーティファクト／Claude Code | 「○○を計算するツールを作って」 |
| ポスター・画面案 | Design | 「A3横のポスター案を3つ」 |
| Webでの手続きの下調べ | 内蔵ブラウザ／Claude in Chrome | 「このサイトで必要な書類を調べて一覧に」 |
| 先回りの声かけ | Claude Duet | 朝のまとめを受け取る |
| 自作アプリにAIを入れる | API | モデルID と APIキーで呼び出す |

### 32. 用語集 {#ch32}

| 用語 | 意味 |
| --- | --- |
| プロンプト | Claude への頼みごとの文章 |
| モデル | Claude の頭脳の種類（Fable・Opus・Sonnet・Haiku） |
| Effort | 1回の返答にかける手間の量 |
| トークン | AIが文章を数える単位。使用量や料金の基準 |
| コンテキスト（文脈） | 会話や資料など、Claude が一度に見ている情報の量 |
| アーティファクト | Claude が作った文書・スライド・ツールなどの成果物 |
| プロジェクト | テーマ専用の部屋。資料と指示を置ける |
| メモリ | 会話から覚えた、あなたについての情報 |
| コネクタ | Gmail やカレンダーなど、外部のアプリとつなぐしくみ |
| MCP | コネクタを作るための共通のつなぎ方（Model Context Protocol） |
| スキル | 作業の手順書。関係する依頼で自動的に使われる |
| プラグイン | スキル・コネクタなどをまとめた業務セット |
| Cowork | 何段階もある作業を任せる機能。今はチャットと統合 |
| スケジュールタスク | 決まった時間に自動で動く作業 |
| エージェント | 自分で計画し、道具を使いながら作業を進めるAI |
| プロンプトインジェクション | Webページなどに仕込まれた、AIを操ろうとする文章 |
| API | プログラムから Claude を呼び出すための窓口 |

### 33. 参考リンク（公式） {#ch33}

- [Claude Changelog（変更履歴）](https://claude.com/changelog)
- [料金プラン](https://claude.com/pricing)
- [ダウンロード](https://claude.com/download)
- [モデル一覧（Anthropic）](https://www.anthropic.com/news/models)
- [Claude ヘルプセンター](https://support.claude.com/)
- [チャットとCoworkの統合](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)
- [使用量と長さの上限](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)
- [モデル・Effort・思考の設定](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings)
- [チャット検索とメモリ](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)
- [スキルの使い方](https://support.claude.com/en/articles/12512180-use-skills-in-claude)／[スキルの作り方](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- [スケジュールタスク](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)
- [Claude Code ドキュメント](https://code.claude.com/docs/en/overview)
- [Claude Duet を始める](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet)
- [API を始める](https://platform.claude.com/docs/en/get-started)

<p class="back-toc"><a href="#toc">▲ 目次へ戻る</a></p>

<p class="note">料金・機能・提供地域は変更されることがあります。利用前に公式ページで最新情報を確認してください。情報の基準日：2026年12月17日。本ページは個人が書いた非公式のまとめで、Anthropic社の公式文書ではありません。</p>

</div>
