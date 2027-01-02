"""固定費の見直しの図。実行：python3 scripts/zumen/figs/nenmatsu-koteihi-minaoshi.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
# 1 シム（薄い板）を12枚重ねる：1枚＝1か月の差額
def shim(x,yb,w,t,c=INK,f=HAI,sw=2.2):
    return ''.join(R(x+(0 if i%2 else 5),yb-(i+1)*t,w,t,sw,c,f) for i in range(12))
def kasane():
    W=720;H=620;yb=476;k=.0092;b=T(24,46,'毎月の差額は、12枚重なって1年分になる',28,w=700)
    for i,(m,y) in enumerate(((3000,'36,000'),(1000,'12,000'),(500,'6,000'))):
        x=48+i*222;h=m*12*k;c=RED if i==0 else INK
        b+=shim(x,yb,164,m*k,c,AKA if i==0 else HAI,2.4 if i==0 else 1.8 if i==1 else 1.2)
        b+=T(x+84,yb-h-16,f'年{y}円',34,'middle',700,c)+T(x+84,yb+38,f'月{m:,}円の差',27,'middle',700)
    b+=L(24,yb,696,yb,4)+T(236,128,'1枚＝1か月分',26)+L(232,120,212,138,2)+f'<circle cx="212" cy="160" r="0"/>'+arrow(212,150,110,INK,16,6)
    return sheet(W,H,b,[(38,'図名','月の差額と1年の合計'),(28,'枚数','12枚＝12か月'),(34,'縮尺','高さは金額に比例')])
# 2 しずくと目盛りつきの筒：月2,000円が3年たまると72,000円
def shizuku():
    W=720;H=640;b=T(24,46,'使わない月2,000円は、3年で72,000円',29,w=700);x,w=250,200;yb=520;k=.0044
    b+=R(190,84,160,30,4,INK,HAI)+R(322,84,40,44,4,INK,HAI)+R(160,76,30,46,4,INK,HAI)
    for i,y in enumerate((146,178)): b+=f'<path d="M342 {y-14}Q352 {y+2} 342 {y+6}Q332 {y+2} 342 {y-14}Z" fill="{RED}"/>'
    b+=T(376,120,'月2,000円ずつ落ちる',26,w=700)
    b+=R(x,yb-72000*k,w,72000*k,0,fill=AKA)+f'<path d="M{x} 198V{yb}H{x+w}V198" fill="none" stroke="{INK}" stroke-width="5"/>'
    for n in range(1,37):
        y=yb-n*2000*k;big=n%12==0;b+=L(x+w-(64 if big else 26),y,x+w,y,3 if big else 1.4)
        if big: b+=T(x+w+18,y+10,f'{n//12}年 {n*2000:,}円',34 if n==36 else 27,w=700,c=RED if n==36 else INK)
    return sheet(W,H,b,[(34,'図名','払い続けた金額'),(66,'出典','国民生活センターの相談事例から計算')])
def eye():
    W,H=1200,630;yb=466;b=T(54,138,'固定費の見直し',112,w=700)+T(56,230,'スマホ・電気・サブスク',52)+T(56,310,'1日で点検',60,w=700)+T(56,410,'月3,000円の差で',44)+T(56,466,'',10)
    b+=shim(760,yb,300,16.5,RED,AKA,4)+L(700,yb,1150,yb,6)+T(915,240,'年36,000円',76,'middle',700,RED)
    return sheet(W,H,b,[(50,'図名','月の差額の12か月分'),(50,'枚数','1枚＝1か月')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,104,'固定費',104,'middle',700)+T(240,178,'の見直し',62,'middle',700)
    b+=shim(110,372,256,13,RED,AKA,3.2)+L(60,372,420,372,5)+T(240,448,'年36,000円',70,'middle',700,RED)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('nenmatsu-koteihi-minaoshi',{'sagaku':(kasane(),2),'sabusuku':(shizuku(),2),'eye':(eye(),1),'sq':(sq(),1)})
