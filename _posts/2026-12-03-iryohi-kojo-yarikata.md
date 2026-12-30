---
title: "医療費控除のやり方【2026年分】いくら戻る？対象・計算・確定申告の手順"
category: 税金・制度
section: money
topic: zeikin
description: "2026年（令和8年）分の医療費控除を、会社員向けにまとめました。10万円を超えなくても使える条件、家族の分の合算、対象になるもの・ならないもの、セルフメディケーション税制との選び方、マイナポータル連携を使った確定申告の手順、還付の目安まで。"
thumb_text: "医療費控除|いくら戻る？"
thumb_icon: "medical"
thumb_sub: "2026年分の確定申告"
image: /assets/images/zu/iryohi-kojo-yarikata/eye.png
thumb: /assets/images/zu/iryohi-kojo-yarikata/sq.png
last_modified_at: 2026-12-30
---
{%- assign aff = site.affiliate -%}
{%- assign rakuten_search = "https://search.rakuten.co.jp/search/mall/%E3%82%BB%E3%83%AB%E3%83%95%E3%83%A1%E3%83%87%E3%82%A3%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E7%A8%8E%E5%88%B6%E5%AF%BE%E8%B1%A1/" -%}
{%- if aff.rakuten_id != "" -%}
  {%- capture rakuten_link -%}https://hb.afl.rakuten.co.jp/hgc/{{ aff.rakuten_id }}/?pc={{ rakuten_search | cgi_escape }}{%- endcapture -%}
{%- else -%}
  {%- assign rakuten_link = rakuten_search -%}
{%- endif -%}

2026年（1〜12月）に払った**家族全員の医療費が10万円を超えたら**、確定申告をすると税金が戻ってきます。所得が200万円未満の人は、10万円に届かなくても使えることがあります。会社員も年末調整では受けられないので、**自分で確定申告**をします。

<p class="cta-inline"><a class="btn" href="{{ '/tools/iryohi/' | relative_url }}">医療費控除でいくら戻るか計算する（無料）</a></p>

## いくら戻る？10万円の線を越えた分が控除になる

<p class="formula">医療費控除の額 ＝ 払った医療費 − 保険などで補てんされた額 − 10万円</p>

![堰の断面で見る控除の図。所得200万円以上で医療費20万円なら、線の高さ10万円を越えた10万円が控除。所得150万円で医療費9万円なら、線は7.5万円で控除は1.5万円。市販薬の税制で3万円なら、線は1.2万円で控除は1.8万円](/assets/images/zu/iryohi-kojo-yarikata/seki.png)

- **線の高さ**：その年の所得が200万円未満の人は、10万円ではなく**「所得×5%」**です。所得150万円なら7万5,000円なので、医療費が9万円でも1万5,000円を控除できます
- **保険などで補てんされた額**：生命保険の入院給付金、健康保険の高額療養費、出産育児一時金などです
- **上限**：控除できるのは200万円までです

戻ってくる税金は、**控除の額 × 所得税率（5〜45%）＋ 控除の額 × 住民税率（10%）**が目安です。

| 例 | 計算 | 戻る・安くなる目安 |
|---|---|---|
| 医療費20万円、所得税率5% | 控除10万円 × (5% ＋ 10%) | **約1万5,000円** |
| 医療費30万円、所得税率10% | 控除20万円 × (10% ＋ 10%) | **約4万円** |

所得税は確定申告のあとに口座へ振り込まれ（還付）、住民税は**翌年6月からの分が安く**なります。

## 家族の分は1人にまとめられる

![家族の医療費をつぎ足す図。本人4万円、配偶者3万円、子5万円は、1人ずつでは10万円の線に届かない。3人ぶんを1人の申告にまとめると12万円で、2万円が控除になる](/assets/images/zu/iryohi-kojo-yarikata/kazoku.png)

**生計を一にする家族（配偶者・子・親など）の分を合算**できます。共働きで財布が別でも、生活費を一緒にしていれば合算できます。たとえば本人4万円・配偶者3万円・子5万円なら合計12万円で、線を越えた2万円が控除になります。

まとめる人は、**所得税率がいちばん高い人**にすると、戻る額が大きくなります。ただし、その人が実際に払ったことが前提です。

## 対象になるもの・ならないもの

| 対象になる（例） | 対象にならない（例） |
|---|---|
| 病院の診察・治療費、処方された薬 | 健康診断・人間ドック（病気が見つかり治療した場合を除く） |
| 入院費、出産の費用 | 予防接種 |
| 歯の治療（一般的なもの） | 美容目的の治療 |
| 通院の電車・バス代（領収書がなくても記録があればOK） | 自家用車のガソリン代・駐車場代 |
| 治療目的の市販薬、マッサージ・はり・きゅう | ビタミン剤など健康維持のためのもの |
{: .t-left}

通院の交通費は見落としやすいので、日付・区間・金額をメモしておきましょう。

## 10万円に届かないなら「セルフメディケーション税制」

病院にはあまり行かず、**市販薬をよく買う年**は、こちらのほうが得なことがあります。

- 対象の市販薬の購入額から**1万2,000円を引いた額**を控除できます（上限8万8,000円）
- 健康診断や予防接種など、健康のための取り組みを**申告する本人が**その年にしていることが条件です
- **医療費控除とはどちらか一方しか使えません**。申告したあとは**もう一方に変えられない**ので、出す前に[どちらが得かを比べて]({{ '/tools/iryohi/' | relative_url }}#erabi)おきましょう

対象の薬は、パッケージの「セルフメディケーション税控除対象」のマークで見分けます。ドラッグストアのレシートにも印が付いていることが多いので、捨てずにとっておきましょう。通販なら、商品ページの「セルフメディケーション税制対象」の表示が目印です。

<p class="cta-inline"><a class="btn btn-rakuten" href="{{ rakuten_link }}" target="_blank" rel="sponsored noopener">楽天市場で「セルフメディケーション税制対象」の薬を探す</a></p>

## 確定申告の手順（会社員の場合）

![確定申告の順番を1本の帯で見せた図。1 医療費を集計する。領収書か医療費のお知らせを使い、医療費のデータは2月9日から。2 申告書を作る。国税庁の作成コーナーは1月4日8時30分ごろ公開予定。3 提出する。還付だけの申告は1月から、ふつうの期間は2月16日〜3月15日。4 所得税が戻る。e-Taxなら3週間ほどで口座へ、住民税は6月からの分が安くなる](/assets/images/zu/iryohi-kojo-yarikata/tejun.png)

### 1. 医療費を集計する
- 病院・薬局の領収書を、**人ごと・病院ごと**にまとめて合計します
- 健康保険組合などから届く「**医療費のお知らせ（医療費通知）**」があれば、そのまま使えます

### 2. 確定申告書を作る
- 国税庁の「**[確定申告書等作成コーナー](https://www.keisan.nta.go.jp/){:target="_blank" rel="noopener"}**」で、源泉徴収票の数字と、医療費の合計を入れます。2026年分は**2027年1月4日（月）午前8時30分ごろ**に公開される予定です
- **マイナンバーカードがあれば、マイナポータル連携**で医療費の情報を自動で取り込めます。1月〜12月の全部がそろうのは**2月9日以降**なので、1月に出すなら領収書から入力します
- 領収書の提出はいりません。代わりに「医療費控除の明細書」を付けます。**領収書は5年間保管**します

### 3. 提出する
- e-Tax（スマホ・パソコン）か、税務署への郵送・持参で提出します
- e-Taxなら、還付は**3週間ほど**が目安です

### いつまでに出す？
{: #itsumade}
2026年分の確定申告の期間は、**2027年2月16日（火）〜3月15日（月）**です。税金が戻ってくるだけの申告（還付申告）なら、**2027年1月から**出せます。

出し忘れても、還付申告は**翌年の1月1日から5年間**出せます。会社員など確定申告をする義務がなく、その年の申告をまだしていない人が対象です。源泉徴収票の「源泉徴収税額」が0円の年は、申告しても戻る所得税はありません。

{%- assign build_day = site.time | date: "%Y%m%d" | plus: 0 -%}
{%- if build_day <= 20261231 %}

<div class="caution" id="deadline-kanpu2021" data-until="2027-01-01T00:00:00+09:00"><p><span class="point-ttl">注意</span>2021年分の期限は<strong>2026年12月31日</strong>です。<strong>e-Taxは12月29日から1月3日まで休み</strong>なので、今から出すなら紙の申告書を郵送します。<strong>消印の日付</strong>が提出日になるので、12月31日の消印がもらえるように、郵便局の窓口で出してください。</p></div>
<script>(function(){var e=document.getElementById("deadline-kanpu2021");if(e&&Date.now()>=Date.parse(e.getAttribute("data-until")))e.style.display="none";})();</script>
{%- endif %}

その年にもう確定申告をしていた人は、還付申告ではなく「更正の請求」という手続きになります（→[さかのぼれる年と期限の一覧]({% post_url 2026-12-24-ideco-kakutei-shinkoku %}#sakanobori)）。

年末調整でiDeCoを出し忘れた人は、[iDeCoの分も同じ申告書で]({% post_url 2026-12-24-ideco-kakutei-shinkoku %})取り戻せます。

## ふるさと納税をしている人は注意

<div class="caution"><p><span class="point-ttl">注意</span>ワンストップ特例を出していても、<strong>確定申告をするとワンストップ特例は無効</strong>になります。医療費控除で確定申告をするときは、その年の<strong>ふるさと納税の寄付もすべて</strong>申告書に書いてください。</p></div>

詳しくは「[ふるさと納税はワンストップ特例と確定申告どっち？]({{ '/posts/2026/12/03/furusato-onestop-kakuteishinkoku/' | relative_url }})」にまとめています。

まずは2026年の領収書を1つの袋にまとめて、いくら戻るかを計算してみてください。

<p class="cta-inline"><a class="btn" href="{{ '/tools/iryohi/' | relative_url }}">医療費控除シミュレーターで計算する</a></p>

- [ふるさと納税の上限額シミュレーター]({{ '/tools/furusato/' | relative_url }})（医療費控除がある年は上限が少し下がります）
- [手取り計算シミュレーター]({{ '/tools/tedori/' | relative_url }})

<p class="note">※2026年12月時点の制度にもとづく一般的な説明です。対象になるかの判断や手続きの詳細は、国税庁のタックスアンサー（<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1120.htm" target="_blank" rel="noopener">No.1120 医療費を支払ったとき</a>、<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1129.htm" target="_blank" rel="noopener">No.1129 セルフメディケーション税制</a>、<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1122.htm" target="_blank" rel="noopener">No.1122 医療費控除の対象となる医療費</a>、<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2030.htm" target="_blank" rel="noopener">No.2030 還付申告</a>、<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2036.htm" target="_blank" rel="noopener">No.2036 確定申告書の税務署への送付</a>）や、<a href="https://www.e-tax.nta.go.jp/info_center/index.html" target="_blank" rel="noopener">e-Taxの利用可能時間</a>、<a href="https://www.nta.go.jp/taxes/tetsuzuki/mynumberinfo/mnp_junbi/kakutei.htm" target="_blank" rel="noopener">マイナポータル連携の対象</a>で確認してください。</p>
