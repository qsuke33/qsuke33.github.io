"""ふるさと納税の年明けの手続きの図。実行：python3 scripts/zumen/figs/furusato-nenmatsu.py（金額は assets/js/tax2026.js と同じ計算）"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
def belt(x1,x2,y,h=22,sw=3.4):
    r=h/2;b=f'<path d="M{x1+r} {y}H{x2-r}A{r} {r} 0 0 1 {x2-r} {y+h}H{x1+r}A{r} {r} 0 0 1 {x1+r} {y}Z" fill="#fff" stroke="{INK}" stroke-width="{sw}"/>'
    n=max(2,int((x2-x1)/64))
    for i in range(n): b+=f'<circle cx="{x1+r+(x2-x1-h)*i/(n-1):.1f}" cy="{y+r}" r="{r-4}" fill="{HAI}" stroke="{INK}" stroke-width="2"/>'
    return b
# 1 2本のベルト：ワンストップと確定申告、どちらも6月の住民税へ
def nagare():
    W=720;H=680;b=T(24,46,'年明けの手続きは、2本のうちどちらか1本',28,w=700)
    def lane(y,n,bw,t1,t2,c,f):
        return T(28,y-96,n,28,w=700,c=c)+R(36,y-80,bw,80,4.4,c,f)+T(36+bw/2,y-46,t1,28,'middle',700,c)+T(36+bw/2,y-14,t2,24,'middle',400,c)+belt(24,464,y)
    b+=lane(216,'ワンストップ特例',250,'1月10日まで','寄付先に申請書を出す',RED,AKA)
    b+=lane(408,'確定申告',300,'2月16日〜3月15日','戻るだけの人は1月から',INK,HAI)
    b+=R(330+20,408-80,100,80,3.4,INK,'#fff')+T(400,374,'所得税',24,'middle',700)+T(400,402-4,'が戻る',24,'middle')
    b+=f'<path d="M472 227H520V419H472" fill="none" stroke="{INK}" stroke-width="4"/>'+L(520,323,540,323,4)+arrow(552,323,0,INK,24,10)
    b+=R(556,236,140,174,5,INK,'#fff')+T(626,282,'6月',42,'middle',700)+T(626,326,'から',26,'middle')+T(626,364,'住民税が',26,'middle',700)+T(626,396,'安くなる',26,'middle',700)
    b+=L(24,474,696,474,1.4,THIN,'10 6')+T(28,516,'何も出さないと、ここで止まる',28,w=700)+T(28,556,'寄付しただけでは、税金は安くならない',25)
    b+=belt(556,696,520)+R(590,472+6,72,42,3,INK,'#fff')+T(626,508,'寄付',24,'middle')
    return sheet(W,H,b,[(44,'図名','寄付のあとの手続き'),(26,'年分','2026年分'),(30,'出典','総務省・国税庁')])
# 2 同じ長さの棒：切り口だけがちがう（4万円寄付、年収400万円・独身。38,000円）
def onaji():
    W=720;H=570;k=.0168;x=36;w=38000*k;b=T(24,46,'どちらを選んでも、安くなる合計はほぼ同じ',29,w=700)
    y=124;b+=T(x,y-16,'ワンストップ特例',28,w=700)+R(x,y,w,72,4.6,INK,HAI)+T(x+w/2,y+46,'住民税が38,000円安くなる',29,'middle',700)
    y=266;z=1900*k;b+=T(x,y-16,'確定申告',28,w=700)+R(x+z,y,w-z,72,4.6,INK,HAI)+R(x,y,z,72,4.6,RED,AKA)+T(x+z+(w-z)/2,y+46,'住民税が約36,100円安くなる',29,'middle',700)
    b+=L(x+z/2,y+40,x+z/2,y+96,2.4,RED)+f'<circle cx="{x+z/2}" cy="{y+40}" r="5.5" fill="{RED}"/>'+L(x+z/2,y+96,x+44,y+96,2.4,RED)+T(x+52,y+105,'所得税が約1,900円戻る',28,w=700,c=RED)
    b+=hdim(x,x+w,y+150,'',ext=y+72)+T(x+w/2,y+186,'合計 38,000円（寄付4万円−2,000円）',26,'middle',700,bg='#fff')
    return sheet(W,H,b,[(26,'図名','安くなる税金'),(74,'条件','年収400万円・独身が4万円を寄付した例')])
# 3 はみ出し寸法：上限と、寄付した額
def hamidashi():
    W=720;H=452;k=.0125;x=36;b=T(24,46,'上限からはみ出した分は、ほとんど自己負担',28,w=700)
    a,g=42000*k,50000*k;y=130
    b+=R(x,y,a,92,4.6,INK,HAI)+R(x+a,y,g-a,92,4.6,RED,'url(#a)')+T(x+a/2,y+58,'上限の目安 約4.2万円',32,'middle',700)
    b+=L(x+a,y-30,x+a,y+116,3.4,INK,'12 6')+hdim(x,x+g,y+156,'',ext=y+92)+T(x+g/2,y+190,'寄付した額 5万円の例',28,'middle',700)
    b+=T(x+g+6,y-36,'はみ出し 約8,000円',28,'end',700,RED,bg='#fff')
    return sheet(W,H,b,[(28,'図名','上限と寄付の額'),(50,'条件','年収400万円・独身の目安'),(22,'年分','2026年')],hatch('a',45,10,RED,1.8))
def eye():
    W,H=1200,630;b=T(54,120,'ふるさと納税',76,w=700)+T(54,214,'年明けにやること',84,w=700)
    for i,(t,s,c,f) in enumerate((('1月10日まで','ワンストップ特例',RED,AKA),('2月16日〜3月15日','確定申告',INK,HAI),('6月から','住民税が安くなる',INK,'#fff'))):
        x=56+i*364;b+=R(x,262,344,164,6,c,f)+T(x+172,328,t,40 if i==1 else 50,'middle',700,c)+T(x+172,394,s,40,'middle',700,c)
    b+=belt(40,1160,430,54,5)
    return sheet(W,H,b,[(52,'図名','寄付のあとの手続き'),(48,'年分','2026年に寄付した分')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,86,'ふるさと納税',66,'middle',700)+T(240,160,'年明けの手続き',60,'middle',700)
    b+=R(64,192,352,166,6,RED,AKA)+T(240,262,'1月10日',78,'middle',700,RED)+T(240,330,'ワンストップ',52,'middle',700,RED)+belt(36,444,362,40,4.4)+T(240,452,'間に合わない人は申告',38,'middle',700)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('furusato-nenmatsu',{'nagare':(nagare(),2),'onaji':(onaji(),2),'jogen':(hamidashi(),2),'eye':(eye(),1),'sq':(sq(),1)})
