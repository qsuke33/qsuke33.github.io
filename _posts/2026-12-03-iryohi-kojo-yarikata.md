---
title: "医療費控除のやり方【2026年分】いくら戻る？対象・計算・確定申告の手順"
category: 税金・制度
section: money
topic: zeikin
description: "2026年（令和8年）分の医療費控除を、会社員向けにまとめました。10万円を超えなくても使える条件、家族の分の合算、対象になるもの・ならないもの、セルフメディケーション税制との選び方、マイナポータル連携を使った確定申告の手順、還付の目安まで。"
thumb_text: "医療費控除|いくら戻る？"
thumb_icon: "medical"
thumb_sub: "2026年分の確定申告"
image: /assets/images/thumbs/iryohi-kojo-yarikata.png
thumb: /assets/images/thumbs/iryohi-kojo-yarikata-sq.png
last_modified_at: 2026-12-27
---
{%- assign aff = site.affiliate -%}
{%- assign rakuten_search = "https://search.rakuten.co.jp/search/mall/%E3%82%BB%E3%83%AB%E3%83%95%E3%83%A1%E3%83%87%E3%82%A3%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%A8%8E%E5%88%B6%E5%AF%BE%E8%B1%A1/" -%}
{%- if aff.rakuten_id != "" -%}
  {%- capture rakuten_link -%}https://hb.afl.rakuten.co.jp/hgc/{{ aff.rakuten_id }}/?pc={{ rakuten_search | cgi_escape }}{%- endcapture -%}
{%- else -%}
  {%- assign rakuten_link = rakuten_search -%}
{%- endif -%}

**「2026年は病院代がかさんだけど、医療費控除って自分も使えるの？」と迷っていませんか？**

結論から書くと、**家族全員の医療費の合計が10万円を超えた人**は、確定申告をすると税金が戻ってきます。所得が200万円未満の人は、10万円を超えていなくても対象になることがあります。

<div class="summary" markdown="1">
<p class="summary-ttl">この記事のポイント</p>

- 家族全員の医療費が**10万円**（所得200万円未満なら所得の5%）を超えたら対象
- 会社員も年末調整では受けられないので、**自分で確定申告**が必要
- 市販薬が多い年は**セルフメディケーション税制**と比べる（使えるのはどちらか一方）
</div>

会社員は年末調整では受けられないので、**自分で確定申告**が必要です。この記事では、2026年（1〜12月）に払った医療費について、対象・計算・手続きの順にまとめます。

<p class="cta-inline"><a class="btn" href="{{ '/tools/iryohi/' | relative_url }}">医療費控除でいくら戻るか計算する（無料）</a></p>

## 医療費控除はいくら戻る？計算のしかた

控除される金額は、次の式で決まります（上限200万円）。

<p class="formula">医療費控除の額 ＝ 払った医療費 − 保険などで補てんされた額 − 10万円</p>

- 「10万円」は、**その年の所得が200万円未満の人は「所得×5%」**になります。たとえば所得150万円の人なら7万5,000円です。
- 「保険などで補てんされた額」は、生命保険の入院給付金、健康保険の高額療養費、出産育児一時金などです。

戻ってくる税金は、**控除の額 × 所得税率（5〜45%）＋ 控除の額 × 住民税率（10%）**が目安です。

| 例 | 計算 | 戻る・安くなる目安 |
|---|---|---|
| 医療費20万円、所得税率5% | 控除10万円 × (5% ＋ 10%) | **約1万5,000円** |
| 医療費30万円、所得税率10% | 控除20万円 × (10% ＋ 10%) | **約4万円** |

<div class="bars">
<p class="bars-ttl">払った医療費ごとの、戻る・安くなる目安</p>
<div class="bar"><span>20万円</span><span class="bar-track"><span class="bar-fill alt" style="width:38%">約1.5万円</span></span></div>
<div class="bar"><span>30万円</span><span class="bar-track"><span class="bar-fill" style="width:100%">約4万円</span></span></div>
<p class="bars-note">医療費20万円は所得税率5%、30万円は所得税率10%の場合（所得税＋住民税10%）</p>
</div>

所得税は確定申告のあとに口座へ振り込まれ（還付）、住民税は**翌年6月からの分が安く**なります。

## 家族の分は1人にまとめられる

医療費控除は、**生計を一にする家族（配偶者・子・親など）の分を合算**できます。共働きで財布が別でも、生活費を一緒にしていれば合算できます。

<div class="point"><p><span class="point-ttl">ポイント</span>まとめる人は、<strong>所得税率がいちばん高い人</strong>にすると、戻る額が大きくなります。ただし、その人が実際に払ったことが前提です。</p></div>

## 対象になるもの・ならないもの

| 対象になる（例） | 対象にならない（例） |
|---|---|
| 病院の診察・治療費、処方された薬 | 健康診断・人間ドック（病気が見つかり治療した場合を除く） |
| 入院費、出産の費用 | 予防接種 |
| 歯の治療（一般的なもの） | 美容目的の治療 |
| 通院の電車・バス代（領収書がなくても記録があればOK） | 自家用車のガソリン代・駐車場代 |
| 治療目的の市販薬、マッサージ・はり・きゅう | ビタミン剤など健康維持のためのもの |

通院の交通費は見落としやすいので、日付・区間・金額をメモしておきましょう。

## 10万円に届かないなら「セルフメディケーション税制」

病院にはあまり行かず、**市販薬をよく買う年**は、セルフメディケーション税制のほうが得なことがあります。

- 対象の市販薬（パッケージに「セルフメディケーション税控除対象」のマークがあるもの）の購入額から**1万2,000円を引いた額**を控除できます（上限8万8,000円）。
- 健康診断や予防接種など、健康のための取り組みをしていることが条件です。
- **医療費控除とはどちらか一方しか使えません**。申告したあとは**もう一方に変えられない**ので、出す前に[どちらが得かを比べて]({{ '/tools/iryohi/' | relative_url }}#erabi)おきましょう。

ドラッグストアのレシートには、対象の薬に印が付いていることが多いので、捨てずにとっておきましょう。通販で買うときも、商品ページの「セルフメディケーション税制対象」の表示が目印です。

<p class="cta-inline"><a class="btn btn-rakuten" href="{{ rakuten_link }}" target="_blank" rel="sponsored noopener">楽天市場で「セルフメディケーション税制対象」の薬を探す</a></p>

## 確定申告の手順（会社員の場合）

### 1. 医療費を集計する
- 病院・薬局の領収書を、**人ごと・病院ごと**にまとめて合計します。
- 健康保険組合などから届く「**医療費のお知らせ（医療費通知）**」があれば、そのまま使えます。

### 2. 確定申告書を作る
- 国税庁の「**[確定申告書等作成コーナー](https://www.keisan.nta.go.jp/){:target="_blank" rel="noopener"}**」で、画面の案内どおりに入力します。源泉徴収票の数字と、医療費の合計を入れるだけです。
- **マイナンバーカードがあれば、マイナポータル連携**で、医療費の情報を自動で取り込めます（2026年分の医療費の情報は、翌年2月ごろにそろいます）。
- 領収書の提出はいりません。代わりに「医療費控除の明細書」を付けます。**領収書は5年間保管**します。

### 3. 提出する
- e-Tax（スマホ・パソコン）か、税務署への郵送・持参で提出します。
- e-Taxなら、還付は**3週間ほど**が目安です。

### いつまでに出す？
{: #itsumade}
2026年分の確定申告の期間は、**2027年2月16日（火）〜3月15日（月）**です。税金が戻ってくるだけの申告（還付申告）なら、**2027年1月から**出せます。

出し忘れても、還付申告は**翌年の1月1日から5年間**出せます。会社員など確定申告をする義務がなく、その年の申告をまだしていない人が対象です。源泉徴収票の「源泉徴収税額」が0円の年は、申告しても戻る所得税はありません。

{%- assign build_day = site.time | date: "%Y%m%d" | plus: 0 -%}
{%- if build_day <= 20261231 %}

<div class="caution" id="deadline-kanpu2021" data-until="2027-01-01T00:00:00+09:00"><p><span class="point-ttl">注意</span>2021年分の期限は<strong>2026年12月31日</strong>です。<strong>e-Taxは12月29日〜31日が休み</strong>で、26日も午前10時まで使えません。28日の夜はマイナポータルなどのメンテナンスもあるので、27日までに送るつもりで進めると安心です。紙で郵送するときは、<strong>消印の日付</strong>が提出日になります。</p></div>
<script>(function(){var e=document.getElementById("deadline-kanpu2021");if(e&&Date.now()>=Date.parse(e.getAttribute("data-until")))e.style.display="none";})();</script>
{%- endif %}

その年にもう確定申告をしていた人は、還付申告ではなく「更正の請求」という手続きになります（→[さかのぼれる年と期限の一覧]({% post_url 2026-12-24-ideco-kakutei-shinkoku %}#sakanobori)）。

年末調整でiDeCoを出し忘れた人は、[iDeCoの分も同じ申告書で]({% post_url 2026-12-24-ideco-kakutei-shinkoku %})取り戻せます。

## ふるさと納税をしている人は注意

<div class="caution"><p><span class="point-ttl">注意</span>ワンストップ特例を出していても、<strong>確定申告をするとワンストップ特例は無効</strong>になります。医療費控除で確定申告をするときは、その年の<strong>ふるさと納税の寄付もすべて</strong>申告書に書いてください。</p></div>

詳しくは「[ふるさと納税はワンストップ特例と確定申告どっち？]({{ '/posts/2026/12/03/furusato-onestop-kakuteishinkoku/' | relative_url }})」にまとめています。

## まとめ：まずは戻る額を計算してみよう

- 家族の医療費の合計が**10万円（所得200万円未満なら所得の5%）を超えたら**、医療費控除を使えます
- 市販薬が多い年は、**セルフメディケーション税制**と比べる
- 還付申告は**2027年1月から**出せる。マイナポータル連携を使えば入力もかんたん

年が明けて医療費のお知らせが届く前に、2026年の領収書を1つの袋にまとめておくだけでも、申告がぐっと楽になります。

<p class="cta-inline"><a class="btn" href="{{ '/tools/iryohi/' | relative_url }}">医療費控除シミュレーターで計算する</a></p>

- [ふるさと納税の上限額シミュレーター]({{ '/tools/furusato/' | relative_url }})（医療費控除がある年は上限が少し下がります）
- [手取り計算シミュレーター]({{ '/tools/tedori/' | relative_url }})

<p class="note">※2026年12月時点の制度にもとづく一般的な説明です。対象になるかの判断や手続きの詳細は、国税庁のタックスアンサー（<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1120.htm" target="_blank" rel="noopener">No.1120 医療費を支払ったとき</a>、<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1129.htm" target="_blank" rel="noopener">No.1129 セルフメディケーション税制</a>、<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2030.htm" target="_blank" rel="noopener">No.2030 還付申告</a>、<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2036.htm" target="_blank" rel="noopener">No.2036 確定申告書の税務署への送付</a>）や、<a href="https://www.e-tax.nta.go.jp/info_center/index.html" target="_blank" rel="noopener">e-Taxの利用可能時間</a>で確認してください。</p>
