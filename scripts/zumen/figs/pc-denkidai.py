"""パソコンの電気代の図。実行：python3 scripts/zumen/figs/pc-denkidai.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
# 1 面積：たて＝W、よこ＝時間、広さ＝電気代（1時間=23px、100W=92px）
def men():
    W=720;H=462;b=T(24,46,'電気代は、たて×よこの広さで決まる',29,w=700);yb=294;x=92
    for i,(w,h,t) in enumerate(((100,4,'12円'),(100,8,'25円'),(200,8,'50円'))):
        pw,ph=h*23,w*.92;c=RED if i==2 else INK
        b+=R(x,yb-ph,pw,ph,4.4,c,AKA if i==2 else HAI)+T(x+pw/2,yb-ph/2+12,'約'+t,31 if h>4 else 27,'middle',700,c)
        b+=vdim(yb-ph,yb,x-18,f'{w}W',ext=x,sz=25,w=700)+hdim(x,x+pw,yb+52,f'{h}時間',ext=yb,sz=26,w=700)
        x+=pw+(62 if i==0 else 66)
    return sheet(W,H,b,[(27,'図名','1日の電気代'),(36,'条件','1kWh＝31円で計算'),(37,'縮尺','たて・よことも比例')])
# 2 結線図：プラグから先につないだ物だけ測れる
def kessen():
    W=720;H=540;b=T(24,46,'測れるのは、プラグから先につないだ物だけ',28,w=700)
    b+=R(40,92,96,318,4,INK,'#fff')+T(88,440,'コンセント',24,'middle',700)
    for y in(160,326): b+=R(62,y-36,52,72,2.4)+L(78,y-16,78,y+16,5)+L(98,y-16,98,y+16,5)
    b+=R(292,84,402,166,2.6,RED,'#fff6f3','stroke-dasharray="12 7"')
    b+=L(114,160,190,160,5)+R(190,112,92,96,4.6,RED,AKA)+f'<circle cx="236" cy="150" r="25" fill="#fff" stroke="{RED}" stroke-width="3"/>'+L(236,160,250,136,3.4,RED)+T(236,198,'kWh',22,'middle',700,RED)
    b+=T(236,240,'プラグ',24,'middle',700,RED,bg='#fff')
    b+=L(282,160,520,160,5)+T(400,140,'測れる',32,'middle',700,RED,bg='#fff6f3')
    b+=R(520,98,68,136,4.4,INK,HAI)+f'<circle cx="554" cy="124" r="8" fill="none" stroke="{INK}" stroke-width="3"/>'+L(534,206,574,206,2.4)+L(534,216,574,216,2.4)+T(642,160,'本体',28,'middle',700)
    b+=L(114,326,470,326,5)+T(300,306,'測れない',30,'middle',700,THIN,bg='#fff')
    b+=R(470,276,148,94,4.4,INK,'#fff')+R(482,288,124,70,1.8,INK,HAI)+L(544,370,544,394,6)+L(508,396,580,396,6)+T(544,440,'モニター',26,'middle',700)
    return sheet(W,H,b,[(30,'図名','測れる範囲'),(70,'注意','プラグ1個の上限は1500W（15A）')])
# 3 割出盤：24時間のうち1時間を切り取る
def waridashi():
    W=720;H=500;cx,cy,r=206,240,150
    def P(h,q): t=math.radians(h*15-90); return cx+q*math.cos(t),cy+q*math.sin(t)
    b=T(24,46,'1日に1時間だけ、早く切る',29,w=700)
    b+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{HAI}" stroke="{INK}" stroke-width="4.6"/>'
    a,z=P(22,r),P(23,r); b+=f'<path d="M{cx} {cy}L{a[0]:.1f} {a[1]:.1f}A{r} {r} 0 0 1 {z[0]:.1f} {z[1]:.1f}Z" fill="{RED}" stroke="{RED}" stroke-width="3"/>'
    for h in range(24):
        p,q=P(h,r),P(h,r-(22 if h%6==0 else 12)); b+=L(*p,*q,3 if h%6==0 else 1.8)
    b+=f'<circle cx="{cx}" cy="{cy}" r="15" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    for h,t in((6,'6時'),(12,'12時'),(18,'18時'),(0,'0時')):
        x,y=P(h,r-50); b+=T(x,y+9,t,24,'middle')
    t=P(22.5,r+4); b+=L(*t,106,92,2.2,RED)+T(62,90,'1時間',27,'middle',700,RED)
    b+=T(396,162,'デスクトップ',28,w=700)+T(396,214,'年 約980円',46,w=700,c=RED)+L(396,244,690,244,1.6)+T(396,292,'ノート',28,w=700)+T(396,342,'年 約170円',42,w=700)
    return sheet(W,H,b,[(28,'図名','1時間分の節約'),(23,'単価','31円/kWh'),(49,'出典','資源エネルギー庁の電力量')])
def mado(x,y,w,h,s,sz):
    """積算電力計の数字の窓。小数の桁だけ朱"""
    b='';red=False
    for c in s:
        if c=='.': b+=f'<circle cx="{x-5}" cy="{y+h-12}" r="7" fill="{INK}"/>';red=True;x+=4;continue
        b+=R(x,y,w,h,4.5,RED if red else INK,AKA if red else '#fff')+L(x,y+h/2,x+w,y+h/2,1,THIN)+T(x+w/2,y+h/2+sz*.36,c,sz,'middle',700,RED if red else INK,'N');x+=w+10
    return b
def eye():
    W,H=1200,630;b=T(54,136,'パソコンの電気代',96,w=700)+T(56,226,'実際に測ったら',48)+T(54,376,'1日 約11円',132,w=700,c=RED)+T(56,464,'1か月 約340円・1年 約4,200円',42)
    b+=R(786,182,366,250,6,INK,HAI,'rx="14"')+mado(806,222,56,104,'07.393',70)+T(1126,394,'kWh',52,'end',700)+T(812,394,'20日で',40)
    return sheet(W,H,b,[(46,'図名','デスクトップの実測'),(54,'条件','2026年12月1日〜20日、31円/kWh')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,98,'パソコンの',62,'middle',700)+T(240,172,'電気代',72,'middle',700)
    b+=R(50,202,380,126,6,INK,HAI,'rx="12"')+mado(74,222,58,86,'07.393',62)+T(240,436,'1日11円',104,'middle',700,RED)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('pc-denkidai',{'hirosa':(men(),2),'tsunagi':(kessen(),2),'ichijikan':(waridashi(),2),'eye':(eye(),1),'sq':(sq(),1)})
