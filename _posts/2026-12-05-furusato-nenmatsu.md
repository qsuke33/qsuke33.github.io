---
title: "ふるさと納税は年明けに何をする？2026年分の手続き（1月10日・確定申告）と2027年分の始め方"
category: 税金・制度
section: money
topic: zeikin
description: "2026年に寄付したふるさと納税は、年明けの手続きをして初めて税金が安くなります。ワンストップ特例の期限（2027年1月10日）、間に合わないときの確定申告、源泉徴収票での上限額の確かめ方、12月31日に間に合わなかった寄付の扱い、2027年分の始め方まで、公式の情報でまとめました。"
thumb_text: "ふるさと納税|年明けの手続き"
thumb_icon: "gift"
thumb_sub: "1月10日と確定申告"
image: /assets/images/zu/furusato-nenmatsu/eye.png
thumb: /assets/images/zu/furusato-nenmatsu/sq.png
last_modified_at: 2027-01-02
---
{%- assign aff = site.affiliate -%}
{%- assign rakuten_furusato = "https://event.rakuten.co.jp/furusato/" -%}
{%- if aff.rakuten_id != "" -%}
  {%- capture rakuten_link -%}https://hb.afl.rakuten.co.jp/hgc/{{ aff.rakuten_id }}/?pc={{ rakuten_furusato | cgi_escape }}{%- endcapture -%}
{%- else -%}
  {%- assign rakuten_link = rakuten_furusato -%}
{%- endif -%}
{%- assign build_day = site.time | date: "%Y%m%d" | plus: 0 -%}

**寄付しただけでは、税金は安くなりません**。2026年に寄付した人は、**ワンストップ特例の申請（2027年1月10日まで）か、確定申告**のどちらかが必要です。2027年1月1日以降に支払いが終わった寄付は、**2027年分**になります。

{% if build_day > 20270112 -%}
**2026年分のワンストップ特例は、申請の受付が終わりました。** まだの人は、下の「やること4」の確定申告に進んでください。

{% endif -%}
<p class="cta-inline"><a class="btn" href="{{ '/posts/2026/12/03/furusato-onestop-kakuteishinkoku/' | relative_url }}">ワンストップ特例と確定申告、どっちにするか確かめる</a></p>

![寄付のあとの手続きの流れ図。ワンストップ特例は1月10日までに寄付先へ申請書を出す。確定申告は2月16日から3月15日で、税金が戻るだけの人は1月から出せて所得税が戻る。どちらも6月から住民税が安くなる。何も出さないと税金は安くならない](/assets/images/zu/furusato-nenmatsu/nagare.png)

## やること1：その寄付が「2026年分」か確かめる

どちらの年の分になるかは、申し込んだ日ではなく**支払いが終わった日**で決まります。

| 支払いが終わった日 | どの年の分か | 手続きの時期 |
|---|---|---|
| 2026年1月1日〜12月31日 | **2026年分** | 2027年の1月〜3月 |
| 2027年1月1日以降 | **2027年分** | 2028年の1月〜3月 |
{: .t-left}

12月31日までに支払いが終わらなかった寄付は、消えるのではなく**2027年分**として控除を受けられます。銀行振込や郵便振替は、**入金が確認された日**で決まります。年末に申し込んだ人は、寄付先から届く受領証明書の日付を見てください。

## やること2：寄付先の数を数えて、手続きを決める

- 会社員で、寄付先が**5自治体以内**、ほかに確定申告をする理由がない → **ワンストップ特例**
- 寄付先が**6自治体以上** → 確定申告
- **医療費控除**や**住宅ローン控除の1年目**、**副業**などで申告する → 確定申告

同じ自治体に何回寄付しても、数えるのは1自治体です。

## やること3：ワンストップ特例は1月10日までに届ける

- **オンライン申請**：1月10日の23時59分までに送信を終える。郵便の日数を気にしなくてよいので、いちばん確実
- **郵送**：1月10日は日曜日。普通郵便は土日祝に届かないので、**1月8日（金）までに届くように**送る。速達なら土日も届く。締切を1月12日（火）としている自治体もあるので、寄付先の案内で確かめる

<div class="caution"><p><span class="point-ttl">注意</span>寄付したあとに<strong>引っ越した人</strong>は、1月10日までに寄付先へ変更の届け出が必要です。2027年1月1日の住所と申請書の住所がちがうままだと、特例が使えません。</p></div>

## やること4：間に合わない人・申告する人は確定申告

1月10日を過ぎても、**確定申告をすれば控除を受けられます**。

- 2026年分の確定申告の期間は、**2027年2月16日（火）〜3月15日（月）**。税金が戻ってくるだけの申告（還付申告）なら、**1月から出せます**
- 寄付先から届く**受領証明書**か、ふるさと納税サイトなどが発行する「寄附金控除に関する証明書」を使う
- 国税庁の「確定申告書等作成コーナー」なら、マイナポータルとつないで証明書のデータを自動で入れられる

<div class="caution"><p><span class="point-ttl">注意</span>確定申告をすると、<strong>出していたワンストップ特例の申請はすべて無効</strong>になります。申請した分も含めて、2026年の寄付を全部書いてください。</p></div>

医療費も多かった人は、いっしょに申告できます（→[医療費控除のやり方]({{ '/posts/2026/12/03/iryohi-kojo-yarikata/' | relative_url }})）。

## やること5：源泉徴収票で、上限を超えていないか確かめる

2026年分の上限は、**2026年の年収**で決まります。年末にもらった**源泉徴収票の「支払金額」**を入れれば、見込みではなく実際の年収で確かめられます。

![上限と寄付した額を重ねた図。年収400万円・独身の上限の目安は約4.2万円。5万円を寄付すると約8,000円はみ出し、その分はほとんど自己負担になる](/assets/images/zu/furusato-nenmatsu/jogen.png)

たとえば年収400万円・独身の人の上限の目安は約4.2万円です。5万円を寄付していたら、**はみ出した約8,000円はほとんど自己負担**になります。上限までの分は、ふつうに控除されます。

<p class="cta-inline"><a class="btn" href="{{ '/tools/furusato/' | relative_url }}">源泉徴収票の年収で上限額を計算する（無料）</a></p>

源泉徴収票の読み方は「[源泉徴収票の見方]({{ '/posts/2026/12/18/gensen-choshuhyo-mikata/' | relative_url }})」にまとめています。

## 税金はいつ安くなる？

![安くなる税金を同じ長さの棒で比べた図。年収400万円・独身の人が4万円を寄付した例。ワンストップ特例は住民税が38,000円安くなる。確定申告は所得税が約1,900円戻り、住民税が約36,100円安くなる。合計はどちらも38,000円](/assets/images/zu/furusato-nenmatsu/onaji.png)

- **ワンストップ特例**：**2027年6月からの住民税**が、まとめて安くなる
- **確定申告**：先に**所得税**が戻ってきて、残りは**2027年6月からの住民税**が安くなる

住民税は12回に分けて給料から引かれるので、毎月の手取りが少しずつ増える形です。6月ごろに会社でもらう住民税の決定通知書で、寄付の分が引かれているかを確かめると安心です。

## 2027年分のふるさと納税は、もう始められる

1月1日からの寄付は2027年分です。年末にまとめてするより、**食べきれる量を何回かに分けて**頼めるのが、早く始めるよさです。

- 上限は**2027年の年収**で決まる。年の初めはまだ見込みなので、**上限の目安より少なめ**から始める
- ワンストップ特例の「5自治体まで」は、**1月から数え直し**
- 2027年分のワンストップ特例の期限は、**2028年1月10日**

返礼品は、お米・お肉・日用品など**どうせ買うもの**から選ぶと、家計の出費が減ったのを実感しやすくなります。

<p class="cta-inline"><a class="btn btn-rakuten" href="{{ rakuten_link }}" target="_blank" rel="sponsored noopener">楽天ふるさと納税で返礼品を探す</a></p>

- [ワンストップ特例と確定申告どっち？]({{ '/posts/2026/12/03/furusato-onestop-kakuteishinkoku/' | relative_url }})
- [iDeCoの掛金上限が月6.2万円に]({{ '/posts/2026/12/05/ideco-jogen-hikiage/' | relative_url }})（iDeCoを増やすと、ふるさと納税の上限は少し下がります）

<p class="note">※2027年1月2日に確かめた制度にもとづく一般的な説明です。上限額の計算ツールは2026年の税制で計算しています。締切の扱いは寄付先の自治体の案内で確認してください。</p>

<p class="note">参考（公式の情報）：<a href="https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/furusato/mechanism/deduction.html" target="_blank" rel="noopener">総務省 ふるさと納税ポータルサイト「税金の控除について」</a>・<a href="https://www.soumu.go.jp/main_sosiki/jichi_zeisei/czaisei/czaisei_seido/furusato/file/20160818.pdf" target="_blank" rel="noopener">同「ワンストップ特例を申請する皆様へ」（PDF）</a>／<a href="https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/1155.htm" target="_blank" rel="noopener">国税庁 No.1155</a>・<a href="https://www.nta.go.jp/publication/pamph/gensen/nencho2026/pdf/310.pdf" target="_blank" rel="noopener">同「還付申告に当たっての注意事項」（PDF）</a>／<a href="https://www.city.chino.lg.jp/site/furusato/9999991.html" target="_blank" rel="noopener">茅野市「2026-2027 年末年始のふるさと納税のご案内」</a>／<a href="https://www.post.japanpost.jp/notification/productinformation/2022/1228_02.html" target="_blank" rel="noopener">日本郵便「到着日に締め切りがある郵便物」</a>／<a href="https://www.city.tsuru.yamanashi.jp/shigai/furusatonozei/1714.html" target="_blank" rel="noopener">都留市（紙は1月12日必着）</a></p>
