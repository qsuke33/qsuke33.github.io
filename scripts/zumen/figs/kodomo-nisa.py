"""こどもNISAの図。実行：python3 scripts/zumen/figs/kodomo-nisa.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
# 1 勾配図：毎月の額＝坂の急さ（1歳=kx、100万円=ky）
def kobai():
    W=720;H=664;kx=31;ky=66;x0=64;base=520;b=''
    x=lambda a:x0+a*kx; y=lambda m:base-m/100*ky
    b+=T(24,46,'月5万円なら、10年で上限に届く',28,w=700)
    b+=f'<polygon points="{x(0)},{base} {x(18)},{y(216)} {x(18)},{base}" fill="{HAI}"/>'
    for m in range(100,601,100): b+=L(x0-7,y(m),x0+7,y(m),2)
    for a in range(0,19): b+=L(x(a),base,x(a),base+(12 if a%6==0 else 7),2.2 if a%6==0 else 1.4)
    for a in(0,6,12,18): b+=T(x(a),base+36,f'{a}歳',24,'middle')
    b+=L(x0,base,x(18)+20,base,4)+L(x0,base,x0,y(600)-24,4)
    b+=L(x0,y(600),x(18)+14,y(600),2.6,RED,'14 7')+T(x(18)+10,y(600)-12,'上限 600万円',26,'end',700,RED)
    b+=L(x(0),base,x(10),y(600),5,RED)+L(x(10),y(600),x(10),base,1.6,RED,'8 6')
    b+=L(x(0),base,x(18),y(432),4.4)+L(x(0),base,x(18),y(216),4.4)
    b+=f'<circle cx="{x(10)}" cy="{y(600)}" r="7" fill="{RED}"/>'
    b+=T(x(10)+12,y(600)+40,'月5万円は10年で届く',25,w=700,c=RED,bg='#fff')
    b+=T(x(18),y(432)-16,'月2万円',25,'end',700,bg='#fff')+T(x(18)+8,y(432)+10,'432万',27,w=700)
    b+=T(x(16.4),y(216)-26,'月1万円',25,'end',700,bg='#fff')+T(x(18)+8,y(216)+10,'216万',27,w=700)
    return sheet(W,H,b,[(26,'図名','積立額と年数'),(50,'条件','0歳から・払った元本だけ'),(24,'出典','金融庁')])
# 2 建具表：年齢で変わる払い出しの扉
def tategu():
    W=720;H=626;b=T(24,46,'お金を引き出せるかは、年齢で変わる',28,w=700)
    base=420;h=250;w=170
    b+=L(16,base,W-16,base,5)
    for i,(t,s) in enumerate((('0〜11歳','原則、開かない'),('12〜17歳','条件つきで開く'),('18歳から','いつでも開く'))):
        x=42+i*232;c=RED if i==1 else INK
        b+=T(x+w/2,106,t,29,'middle',700,c)+T(x+w/2,142,s,24,'middle',c=c)
        if i==0:
            b+=R(x,base-h,w,h,4.4,INK,'url(#h)')
            b+=R(x+42,base-h/2-28,86,56,3,INK,'#fff')+T(x+85,base-h/2+10,'壁',34,'middle',700)
        elif i==1:
            b+=R(x,base-h,w,h,4.4,RED,AKA)+R(x+12,base-h+12,w-24,h-24,2,RED)
            for j in range(3):
                yy=base-h+62+j*62
                b+=balloon(x+w-34,yy,str(j+1),r=20)
        else:
            b+=R(x,base-h,w,h,4.4,INK,'#fff')
            b+=f'<polygon points="{x},{base-h} {x-34},{base-h+28} {x-34},{base+26} {x},{base}" fill="{HAI}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            b+=L(x+30,base-h/2,x+w-34,base-h/2,4)+arrow(x+w-16,base-h/2,0,INK,26,11)
    b+=T(24,484,'錠は3つ',25,w=700,c=RED)
    b+=T(134,484,'1 子どものために使う　2 子どもが書面で同意',24)+T(134,518,'3 親権者が金融機関に申出書を出す',24)
    return sheet(W,H,b,[(30,'図名','引き出しの条件'),(45,'条件','災害などのときは別'),(25,'出典','金融庁')],hatch('h',45,10))
# 3 すき間：贈与税の110万円のみぞ（1万円=k）
def mizo():
    W=720;H=430;k=5.7;x0=46;b=T(24,46,'もらう合計が年110万円までなら、贈与税なし',27,w=700)
    y=128;h=96
    b+=f'<path d="M{x0-22},{y-26} V{y+h+22} H{x0+110*k+22} V{y-26} H{x0+110*k} V{y+h} H{x0} V{y-26} Z" fill="url(#h)" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    b+=R(x0,y,60*k,h,0,fill=HAI)+R(x0,y,60*k,h,4)+T(x0+30*k,y+44,'こどもNISA',26,'middle',700)+T(x0+30*k,y+80,'年60万円まで',26,'middle',700)
    b+=R(x0+60*k,y,50*k,h,3,RED,'none','stroke-dasharray="12 8"')+T(x0+85*k,y+44,'ほかの贈与',26,'middle',700,RED)+T(x0+85*k,y+80,'残り50万円',28,'middle',700,RED)
    b+=hdim(x0,x0+110*k,y+h+62,'',ext=y+h+22)+T(x0+55*k,y+h+96,'1年に1人の子がもらう合計 110万円までは贈与税なし',24,'middle',700)
    return sheet(W,H,b,[(27,'図名','贈与の無税枠'),(48,'条件','毎年1月〜12月の合計で見る'),(25,'出典','国税庁')],hatch('h',45,9))
def eye():
    W,H=1200,630;b=T(54,150,'こどもNISA',112,w=700)+T(56,232,'2027年1月から　0歳〜17歳',48)
    b+=T(56,344,'年60万円',62,w=700)+T(56,420,'合計600万円まで',62,w=700)
    x0=690;base=470;kx=25;ky=62
    x=lambda a:x0+a*kx; y=lambda m:base-m/100*ky
    b+=f'<polygon points="{x(0)},{base} {x(10)},{y(600)} {x(18)},{y(600)} {x(18)},{base}" fill="{AKA}"/>'
    b+=L(x0,base,x(18)+20,base,7)+L(x0,base,x0,y(600)-30,7)+L(x(0),base,x(10),y(600),9,RED)+L(x(10),y(600),x(18),y(600),9,RED)
    b+=T(x(12.6),y(600)+100,'600万円',58,'middle',700,RED)+T(x(11.6),base-70,'月5万円で10年',44,'middle',700)
    return sheet(W,H,b,[(42,'図名','こどもNISAの枠'),(54,'条件','つみたて投資枠だけ・元本の額')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,104,'こどもNISA',84,'middle',700)+T(240,168,'2027年1月から',52,'middle',700)
    x0=56;base=436;kx=20.4;ky=36
    x=lambda a:x0+a*kx; y=lambda m:base-m/100*ky
    b+=f'<polygon points="{x(0)},{base} {x(10)},{y(600)} {x(18)},{y(600)} {x(18)},{base}" fill="{AKA}"/>'
    b+=L(x0,base,x(18),base,6)+L(x0,base,x0,y(600)-16,6)+L(x(0),base,x(10),y(600),7,RED)+L(x(10),y(600),x(18),y(600),7,RED)
    b+=T(x(12.2),y(600)+80,'年60万',54,'middle',700)+T(x(11.8),base-46,'計600万',54,'middle',700,RED)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('kodomo-nisa',{'kobai':(kobai(),2),'tobira':(tategu(),2),'mizo':(mizo(),2),'eye':(eye(),1),'sq':(sq(),1)})
