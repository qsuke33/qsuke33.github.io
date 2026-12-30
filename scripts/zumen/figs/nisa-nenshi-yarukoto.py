"""新NISAの年明けの図。実行：python3 scripts/zumen/figs/nisa-nenshi-yarukoto.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
# 1 切り取り線：つみたて投資枠120万円を12枚つづりの券にする
def tsuzuri(x,y,w,h,v,sz=24,c=INK,last=True):
    """v=12か月ぶんの額（万円、最大10）。使う分は灰で塗り、残りは斜線"""
    b=''
    for i,a in enumerate(v):
        xx=x+i*w;u=h*a/10
        if a<10:b+=R(xx,y,w,h-u,0,fill='url(#h)')
        if a:b+=R(xx,y+h-u,w,u,0,fill='#dfe3e8')
        if 0<a<10:b+=L(xx,y+h-u,xx+w,y+h-u,2)
        b+=T(xx+w/2,y+h/2+sz*.36 if a in(0,10) else y+h-u/2+sz*.36,i+1,sz,'middle',700,bg='#fff' if a==0 else None)
    b+=R(x,y,w*12,h,4)
    for i in range(1,12):
        xx=x+i*w;b+=L(xx,y+8,xx,y+h-8,2.2,INK,'7 6')
        for yy,s in((y,1),(y+h,0)): b+=f'<path d="M{xx-7},{yy} A7,7 0 0 {0 if s else 1} {xx+7},{yy}" fill="#fff" stroke="{INK}" stroke-width="2.6"/>'
    return b
def kippu():
    W=720;H=632;b=T(24,46,'120万円の枠は、月10万円の券が12枚つづり',27,w=700)
    rows=[('1月から月10万円',[10]*12,120,RED),('1月は5万円、2月から月10万円',[5]+[10]*11,115,INK),('2月から月10万円',[0]+[10]*11,110,INK),('1月から月5万円',[5]*12,60,INK)]
    for i,(s,v,t,c) in enumerate(rows):
        y=98+i*112
        b+=T(24,y-10,s,25,w=700)+tsuzuri(24,y,46,64,v)
        b+=T(700,y+44,f'{t}万',36,'end',700,c)
    b+=T(24,H-104,'灰＝使う分　斜線＝使わずに消える分（翌年へ繰り越せない）',22,c=THIN)
    return sheet(W,H,b,[(42,'図名','つみたて投資枠の使い方'),(33,'条件','2027年・毎月1回'),(18,'出典','金融庁')],hatch('h',45,9,THIN,1.3))
# 2 ものさし：締切から買付まで（1日=k）
def monosashi():
    W=720;H=560;k=15.2;x0=40;y=268;h=74;b=''
    x=lambda d:x0+d*k   # d=0 が1月1日
    b+=T(24,46,'1月の締切の設定で、2月に買う',27,w=700)
    b+=R(24,y,W-48,h,3.6,INK,'#fff')
    for d in range(43):
        l=34 if d in(0,31) else 24 if (d if d<31 else d-31) in(4,9,14,19,24,29) else 14
        b+=L(x(d),y,x(d),y+l,2.4 if l>14 else 1.5)
    for d,s in((0,'1'),(4,'5'),(9,'10'),(14,'15'),(19,'20'),(24,'25'),(31,'1'),(35,'5'),(40,'10')): b+=T(x(d),y+56,s,22,'middle')
    b+=L(x(30.5),y-6,x(30.5),y+h+6,3)+T(x(15),y+h+30,'1月',25,'middle',700)+T(x(34.5),y+h+30,'2月',25,'middle',700)
    # 締切（上）
    for d,ty,s1,s2 in((9,104,'SBI証券','1月10日（日）23時50分'),(11,186,'楽天証券','1月12日（火）')):
        b+=L(x(d),ty+14,x(d),y-4,3,RED)+arrow(x(d),y-2,90,RED,20,8)
        b+=T(x(d)+(12 if d==11 else 0)-(0 if d==11 else 8),ty,f'{s1}　{s2}',28,'start',700,RED,bg='#fff')
    b+=T(24,226,'2月分の締切',24,c=RED)
    # 買付（下）
    yb=y+h
    for d in(31,38,42): b+=L(x(d),yb+3,x(d),yb+54,3)+arrow(x(d),yb+3,270,INK,18,7)
    b+=L(x(31),yb+54,x(42),yb+54,3)
    b+=T(x(42)+6,yb+88,'楽天証券の買付日は 2月1日・8日・12日のどれか',25,'end',700)
    b+=T(x(42)+6,yb+120,'SBI証券の買付日は、自分の積立設定の画面で確かめる',23,'end')
    return sheet(W,H,b,[(27,'図名','2月分の締切'),(50,'条件','三井住友カード・楽天カード'),(22,'出典','2社の公式')])
# 3 ばね：荷重（買った額）に比例して沈む（1万円=q）
def bane(x,base,w,h,n=8,c=INK):
    p=[(x-w/2,base)]
    for i in range(n): p+=[(x+w/2,base-h*(i+.5)/n),(x-w/2,base-h*(i+1)/n)]
    d='M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in p)
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
def bane_zu():
    W=720;H=652;q=4.4;base=524;f=290;b=''
    b+=T(24,46,'1月に買った直後、20%下がったら',28,w=700)
    b+=R(24,base+10,W-48,12,0,fill='url(#h)')+L(24,base+10,W-24,base+10,4)
    b+=L(24,base-f,W-24,base-f,2,THIN,'14 8')+T(26,base-f-12,'買ったときの高さ',22,c=THIN)
    for x,man,ttl,c,s in((190,240,'一括で240万円',RED,150),(500,20,'月20万円の1回目',INK,150*(20/240)**.5)):
        z=man*.2*q;h=f-z;top=base-h
        b+=bane(x,base-4,112,h-20)+R(x-74,top-10,148,12,3,INK,'#fff')
        b+=R(x-s/2,top-10-s,s,s,4,INK,'#dfe3e8' if man<100 else '#fbd9cf')
        if man>100: b+=T(x,top-s/2-6,'240',46,'middle',700)+T(x,top-s/2+28,'万円',27,'middle',700)
        else: b+=T(x,top-s-24,'20万円',30,'middle',700)
        b+=T(x,96,ttl,28,'middle',700,c)
        xd=x+96
        if z>40: b+=vdim(base-f,top-10,xd,'',c=c)+L(x+74,top-10,xd+6,top-10,1.4,c)
        else: b+=vdim(base-f,top-4,xd,'',c=c)
        b+=T(xd+14,base-f+(z/2+4 if z>40 else 66),f'−{man*2//10}万',38,w=700,c=c,bg='#fff')
    return sheet(W,H,b,[(32,'図名','20%の値下がり'),(40,'条件','成長投資枠・縮尺は同じ'),(22,'作成','当サイト')],hatch('h',45,9,INK,1.6))
def eye():
    W,H=1200,630;b=T(54,122,'新NISA',84,w=700)+T(50,226,'年明けにやること',84,w=700)
    b+=T(56,296,'2027年の枠 360万円の使い方',42)
    b+=tsuzuri(54,336,58,112,[10]*12,34)
    b+=T(780,384,'2月分の締切',38,w=700,c=RED)+T(780,440,'SBI 1/10・楽天 1/12',38,w=700,c=RED)
    b+=hdim(54,54+58*12,478,'')
    return sheet(W,H,b,[(50,'図名','つみたて投資枠 12枚つづり'),(46,'条件','月10万円で年120万円')],hatch('h',45,14,THIN,2),big=True)
def sq():
    b=f'<defs>{hatch("h",45,12,THIN,2)}</defs>'+R(5,5,470,470,6,INK,'#fff')
    b+=T(240,98,'新NISA',84,'middle',700)+T(240,178,'年明けにやること',52,'middle',700)
    w=68;x=36
    for r in range(2):
        y=212+r*88
        b+=R(x,y,w*6,72,0,fill='#dfe3e8')+R(x,y,w*6,72,4.5)
        for i in range(6):
            b+=T(x+w*(i+.5),y+50,r*6+i+1,38,'middle',700)
            if i:b+=L(x+w*i,y+8,x+w*i,y+64,3,INK,'8 7')
    b+=T(240,440,'締切 1/10・1/12',50,'middle',700,RED)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('nisa-nenshi-yarukoto',{'kippu':(kippu(),2),'shimekiri':(monosashi(),2),'bane':(bane_zu(),2),'eye':(eye(),1),'sq':(sq(),1)})
