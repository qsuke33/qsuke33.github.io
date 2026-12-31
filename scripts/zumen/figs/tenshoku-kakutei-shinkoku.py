"""転職した年の確定申告の図。実行：python3 scripts/zumen/figs/tenshoku-kakutei-shinkoku.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
from zu import HERE
AKA='#fbd9cf'; MIZU='#dfe3e8'; AO='#1d3f8f'
F=img64(os.path.join(HERE,'sozai','gensen-form.png')); FW,FH=1363,881  # 国税庁 F1-1 受給者交付用（2026-12-28 取得）
def crop(id,sx,sy,sw,sh,x,y,s):
    return f'<clipPath id="{id}"><rect x="{x}" y="{y}" width="{sw*s}" height="{sh*s}"/></clipPath><g clip-path="url(#{id})"><image href="{F}" x="{x-sx*s}" y="{y-sy*s}" width="{FW*s}" height="{FH*s}"/></g>'
# 1 今の会社の源泉徴収票で見る2か所＋判定表
def miru():
    W=720;H=956;s=.505;ox,oy=22,66;b=''
    b+=T(24,46,'今の会社の源泉徴収票で、2か所を見る',28,w=700)
    fx=lambda x:ox+(x-12)*s; fy=lambda y:oy+(y-8)*s
    b+=crop('o',12,8,1340,850,ox,oy,s)
    b+=R(fx(568),fy(291),521*s,117*s,4.8,RED)+R(fx(19),fy(692),1325*s,166*s,4.8,RED)
    b+=balloon(fx(828),fy(196),'1',fx(828),fy(291))+balloon(fx(1270),fy(640),'2',fx(1230),fy(692))
    b+=T(fx(130),fy(762),'前の会社の名前・退職日 2026年6月30日',22,c=AO)+T(fx(130),fy(828),'支払 1,800,000円／税 37,920円／社会保険料',22,c=AO)
    y=522;b+=L(4,y,W-4,y,1.6)
    y+=26;xs=(24,190,412,696);rh=88
    b+=R(24,y,672,44,2.4,INK,MIZU)
    for x,t in zip(xs,('1 の欄','2 の欄','確定申告')): b+=T(x+14,y+31,t,25,w=700)
    rows=[(('空欄',),('―',),('する','（年末調整がまだ）'),1),(('数字あり',),('前の会社の','名前がある'),('いらない','（合算ずみ）'),0),(('数字あり',),('前の会社の','名前がない'),('する','（前の給与が20万円超）'),1)]
    for i,(p,q,r,red) in enumerate(rows):
        yy=y+44+i*rh;b+=R(24,yy,672,rh,1.8,INK,AKA if red else '#fff')
        b+=T(xs[0]+14,yy+54,p[0],27,w=700)
        for j,t in enumerate(q): b+=T(xs[1]+14,yy+(54 if len(q)==1 else 38+j*32),t,26)
        b+=T(xs[2]+14,yy+40,r[0],31,w=700,c=RED if red else INK)+T(xs[2]+8,yy+73,r[1],24)
    for x in xs[1:3]: b+=L(x,y,x,y+44+3*rh,1.8)
    return sheet(W,H,b,[(30,'図名','合算の見分け方'),(52,'出典','国税庁（受給者交付用）を加工')])
# 2 削りしろ：天引きされた税金（素材）と、本来の税金（仕上がり寸法）
def kezuri():
    W=720;H=744;x0=136;k=520/75840;b=''
    b+=T(24,46,'天引きが多すぎた分（赤）が、申告で戻る',28,w=700)
    rows=[('3か月','で退職',18960,0),('6か月','で退職',37920,0),('8か月','で退職',50560,10500),('12か月','働いた',75840,44400)]
    for i,(p,q,t,h) in enumerate(rows):
        y=112+i*132;hh=62;x1=x0+h*k;x2=x0+t*k
        b+=T(24,y+28,p,29,w=700)+T(24,y+58,q,24)
        b+=R(x1,y,x2-x1,hh,0,fill=AKA)+R(x1,y,x2-x1,hh,0,fill='url(#k)')
        b+=R(x0,y,x2-x0,hh,3,INK,'none','stroke-dasharray="12 6"')
        if h: b+=R(x0,y,x1-x0,hh,4.6,INK,'#fff')
        else: b+=L(x0,y-6,x0,y+hh+6,5)
        if h>40000: b+=T((x0+x1)/2,y+40,'本来の税 4.4万円',26,'middle')
        elif h: b+=T((x0+x1)/2,y+40,'1.1万',24,'middle')
        m=f'{(t-h)/10000:.1f}万円'
        b+=T((x1+x2)/2,y+42,m,30,'middle',700,RED,bg='#fff')
        b+=hdim(x0,x2,y+hh+30,'',ext=y+hh,c=THIN)+T(x2+10,y+hh+38,f'天引き {t/10000:.1f}万円',23,c=THIN) if x2<470 else hdim(x0,x2,y+hh+30,'',ext=y+hh,c=THIN)+R((x0+x2)/2-92,y+hh+16,184,28,0,fill='#fff')+T((x0+x2)/2,y+hh+38,f'天引き {t/10000:.1f}万円',23,'middle',c=THIN)
    b+=T(24,642,'※「12か月」は、前の会社と今の会社の合計。年末調整なし',22,c=THIN)
    return sheet(W,H,b,[(24,'図名','戻る税金'),(52,'条件','月給30万円・独身・賞与なし'),(20,'年分','2026年')],hatch('k',45,12,RED,1.8))
# 3 工程表：いつ、何ができるか
def koutei():
    W=720;H=742;b='';x=lambda d:40+d*4.9   # d=1/1からの日数（1/1=0）
    fe,ma,ap=x(31),x(59),x(90);br=x(96);end=690
    b+=T(24,46,'2027年に、いつ何ができるか',28,w=700)
    top=74;bot=640
    b+=R(x(0),top,end-x(0),42,2.4,INK,MIZU)
    for a,c,t in((x(0),fe,'1月'),(fe,ma,'2月'),(ma,ap,'3月')): b+=T((a+c)/2,top+30,t,26,'middle',700)+L(c,top,c,bot,1.2,THIN,'6 6')
    b+=T((ap+end)/2,top+30,'その後',25,'middle')+L(x(0),top,x(0),bot,1.2,THIN,'6 6')
    def band(y,a,c,f,col=INK,go=False):
        o=R(a,y,c-a,36,3.4,col,f)
        if go:
            o=f'<path d="M{br},{y} H{a} V{y+36} H{br}" fill="{f}" stroke="{col}" stroke-width="3.4"/><path d="M{br+16},{y} H{end-22} L{end},{y+18} L{end-22},{y+36} H{br+16}" fill="{f}" stroke="{col}" stroke-width="3.4" stroke-linejoin="round"/>'
            for q in(br,br+16): o+=f'<path d="M{q},{y-7} q9,12 0,25 t0,25" fill="none" stroke="{col}" stroke-width="2"/>'
        return o
    r=[('今の会社に、年末調整を頼めるか聞く','1月末まで',x(0),fe,'#fff',INK,0),('給与データの自動入力（使える人だけ）','例年2月ごろから',fe,end,MIZU,INK,1),('税金が戻るだけの人の申告','1月〜2031年12月31日',x(0),end,'#fff',INK,1),('税金が足りない人の申告と納付','2月16日〜3月15日',x(46),x(74),'url(#k)',RED,0)]
    for i,(t,d,a,c,f,col,go) in enumerate(r):
        y=130+i*128
        b+=T(x(0)+4,y+28,t,26,w=700,c=col,bg='#fff')+T(x(0)+4,y+60,d,25,c=col,bg='#fff')
        b+=band(y+74,a,c,f,col,go)
    return sheet(W,H,b,[(24,'図名','申告の日程'),(24,'年分','2026年分'),(36,'出典','国税庁をもとに作図')],hatch('k',45,11,RED,1.8))
# 4 サムネ：2枚の源泉徴収票を、ボルトで1枚にまとめる
def hyo(x,y,w,h,t,sw=5,sz=34,red=False):
    c=RED if red else INK
    o=R(x,y,w,h,sw,c,'#fff')+T(x+w/2,y+sz*1.35,t,sz,'middle',700,c)
    o+=L(x,y+sz*1.9,x+w,y+sz*1.9,sw*.6,c)
    for i in(1,2): o+=L(x+w*i/3,y+sz*1.9,x+w*i/3,y+sz*3.1,sw*.4,c)
    return o+L(x,y+sz*3.1,x+w,y+sz*3.1,sw*.6,c)
def bolt(x,y,r):
    p=' '.join(f'{x+r*math.cos(math.radians(a)):.1f},{y+r*math.sin(math.radians(a)):.1f}' for a in range(0,360,60))
    return f'<circle cx="{x}" cy="{y}" r="{r*1.35}" fill="#fff" stroke="{INK}" stroke-width="4"/><polygon points="{p}" fill="{AKA}" stroke="{RED}" stroke-width="4.5"/>'+L(x-r*1.8,y,x+r*1.8,y,1.6,THIN,'12 4 3 4')+L(x,y-r*1.8,x,y+r*1.8,1.6,THIN,'12 4 3 4')
def eye():
    W,H=1200,630
    b=T(52,120,'2026年に転職した人',60,w=700)+T(48,236,'確定申告は',92,w=700)+T(48,346,'いる？',104,w=700,c=RED)
    b+=T(54,424,'2枚の源泉徴収票が、',38)+T(54,474,'合算されているかで決まる',38)
    b+=hyo(690,60,300,280,'前の会社')+hyo(850,206,300,250,'今の会社')
    b+=bolt(920,300,21)
    b+=T(700,416,'合算',46,w=700,c=RED)+L(800,392,884,322,3,RED)+arrow(884,322,-40,RED,24,9)
    return sheet(W,H,b,[(44,'図名','転職した年の申告'),(38,'年分','2026年（令和8年）'),(22,'出典','国税庁')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,80,'転職した年の',56,'middle',700)+T(240,152,'確定申告',68,'middle',700,RED)
    b+=hyo(40,184,240,180,'前の会社',5.5,36)+hyo(196,276,244,172,'今の会社',5.5,36)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('tenshoku-kakutei-shinkoku',{'miru':(miru(),2),'kezuri':(kezuri(),2),'koutei':(koutei(),2),'eye':(eye(),1),'sq':(sq(),1)})
