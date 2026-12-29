"""令和9年度 税制改正大綱の図。実行：python3 scripts/zumen/figs/zeisei-kaisei-taiko-2027.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
# 1 工程表：何がいつ始まるか（1か月=k）
def kotei():
    W=720;H=800;x0=30;k=660/72;b='';y0=106   # 2027/1〜2032/12 の72か月
    x=lambda y,m:x0+((y-2027)*12+m-1)*k
    rows=[('住宅資金の贈与の非課税','2027年1月〜（3年延長）',(2027,1),(2030,1),0),
          ('ふるさと納税の仲介費用の上限','2027年10月〜 9%→6%→3%',(2027,10),(2033,1),0),
          ('家事支援・シッター代の減税','2028年1月〜2032年12月',(2028,1),(2033,1),1),
          ('副業の領収書などの保存','2028年分の所得税から',(2028,1),(2033,1),0),
          ('EV・PHVの車検で上乗せ','2028年5月〜',(2028,5),(2033,1),0),
          ('EV・ハイブリッドの新車の自動車税','2028年10月〜',(2028,10),(2033,1),0)]
    rh=94;yb=y0+len(rows)*rh+6
    for i in range(7):
        X=x0+i*12*k; b+=L(X,60,X,yb,1.3,THIN,'' if i in(0,6) else '5 6')
        if i<6: b+=T(X+6*k,88,f'{2027+i}',27,'middle',700)
    b+=L(x0,y0-6,x0+660,y0-6,2.4)
    b+=T(x0,44,'始まる時期の工程表（年）',26,w=700)
    for i,(a,c,s,e,r) in enumerate(rows):
        y=y0+i*rh;X=x(*s);X2=x(*e);col=RED if r else INK
        b+=R(X,y+66,X2-X,17,0,fill=RED if r else 'url(#h)')+R(X,y+66,X2-X,17,2.8,col)
        if e==(2033,1) and not r: b+=f'<polygon points="{X2-1},{y+60} {X2+17},{y+74.5} {X2-1},{y+89}" fill="{INK}"/>'
        b+=T(x0+6,y+26,a,26,w=700,c=col,bg='#fff')+T(x0+6,y+55,c,24,c=col,bg='#fff')
    return sheet(W,H,b,[(30,'図名','大綱の工程表'),(66,'出典','財務省「令和9年度税制改正の大綱」')],hatch('h',45,8,INK,1.6))
# 2 分解図：利用料50万円から20%を抜き取る（1万円=k）
def kaji():
    W=720;H=640;x0=70;k=11.6;b='';w=50*k
    b+=T(24,46,'1年に払った利用料から、2割を抜き取る',26,w=700)
    # 上：2つの部品を合わせて50万円まで
    ya=84;h=74;a=30*k
    b+=R(x0,ya,a-8,h,3.6,fill='#fff')+R(x0+a+8,ya,w-a-8,h,3.6,fill='#fff')
    b+=T(x0+a/2-4,ya+34,'家事支援サービス',26,'middle',700)+T(x0+a/2-4,ya+62,'掃除・洗濯・炊事など',23,'middle')
    b+=T(x0+a+(w-a)/2+4,ya+34,'ベビーシッター',26,'middle',700)+T(x0+a+(w-a)/2+4,ya+62,'居宅訪問型の保育',23,'middle')
    yb=238
    for X in(x0,x0+w): b+=L(X,ya+h+6,X,yb-6,1.4,THIN,'20 5 5 5')
    b+=T(x0+w/2,206,'合わせて',25,'middle',c=THIN)
    # 本体：20%が抜ける
    h2=112;t=10*k
    b+=R(x0,yb,w-t,h2,0,fill='url(#h)')
    b+=f'<path d="M{x0+w},{yb} H{x0} V{yb+h2} H{x0+w}" fill="none" stroke="{INK}" stroke-width="4"/>'+L(x0+w-t,yb,x0+w-t,yb+h2,4)
    b+=R(x0+w-t,yb,t,h2,2,THIN,'#fff','stroke-dasharray="9 7"')
    b+=R(x0+110,yb+22,250,68,0,fill='#fff')+T(x0+235,yb+48,'利用料',25,'middle')+T(x0+235,yb+82,'年50万円まで',30,'middle',700)
    # 抜いた部品
    yc=410
    for X in(x0+w-t,x0+w): b+=L(X,yb+h2+6,X,yc-6,1.6,RED,'9 6')
    b+=R(x0+w-t,yc,t,h2,0,fill='#fbd9cf')+R(x0+w-t,yc,t,h2,4.4,RED)
    b+=T(x0+w-t/2,yc+50,'20%',36,'middle',700,RED)+T(x0+w-t/2,yc+88,'10万円',29,'middle',700,RED)
    b+=T(x0+w-t-26,yc+42,'所得税から、そのまま引く',29,'end',700,RED)+T(x0+w-t-26,yc+82,'（最大で年10万円）',26,'end',c=RED)
    return sheet(W,H,b,[(35,'図名','新しい減税の大きさ'),(39,'対象','2028〜2032年の支払い'),(24,'出典','財務省の大綱')],hatch('h',45,13))
# 3 立面図：贈与の非課税の上限（1万円=k）
def ie():
    W=720;H=590;k=.21;base=426;b='';w=172
    b+=T(24,46,'親や祖父母からの住宅資金は、いくらまで非課税か',26,w=700)
    for i,(a1,a2,v,r) in enumerate((('新築','良質な住宅',1500,1),('中古・増改築','良質な住宅',1200,0),('そのほか','一般の住宅',700,0))):
        x=62+i*206;h=v*k;y=base-h;c=RED if r else INK;rf=min(56,h*.42)
        b+=f'<path d="M{x},{base} V{y+rf} L{x+w/2},{y} L{x+w},{y+rf} V{base} Z" fill="{"#fbd9cf" if r else "#fff"}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
        b+=f'<path d="M{x-14},{y+rf+9} L{x+w/2},{y-1} L{x+w+14},{y+rf+9}" fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round"/>'
        b+=T(x+w/2,y+rf+42,f'{v:,}',38,'middle',700,c)+T(x+w/2,y+rf+72,'万円',26,'middle',700,c)
        b+=T(x+w/2,base+34,a1,26,'middle',700,c)+T(x+w/2,base+64,a2,24,'middle',c=c)
    b+=L(24,base,W-24,base,4)
    for i in range(0,46): b+=L(28+i*15,base+2,20+i*15,base+11,1.2)
    b+=vdim(base-1500*k,base,40,'',ext=62,c=RED)
    return sheet(W,H,b,[(38,'図名','贈与の非課税の上限'),(41,'条件','子育て世帯・若い夫婦'),(26,'出典','財務省の大綱')])
def eye():
    W,H=1200,630
    b=T(54,132,'2027年度',74,w=700)+T(50,252,'税制改正大綱',98,w=700)+T(56,330,'会社員の家計で変わるところ',42)
    b+=T(56,440,'新しい減税は',42)+T(320,444,'2028年から',62,w=700,c=RED)
    x=760;y=52;w=366;h=430
    b+=R(x,y,w,h,5,fill='#fff')+L(x,y+66,x+w,y+66,3)
    for i in range(1,4): b+=L(x+w*i/4,y,x+w*i/4,y+h,2,THIN)
    for i,s in enumerate(("'27","'28","'29","'30")): b+=T(x+w*(i+.5)/4,y+48,s,40,'middle',700)
    for i,(s,r) in enumerate(((0,0),(.75,0),(1,1),(1.33,0),(1.75,0))):
        X=x+w*s/4;yy=y+92+i*68; b+=R(X,yy,x+w-X,40,0,fill=RED if r else 'url(#h)')+R(X,yy,x+w-X,40,4,RED if r else INK)
    return sheet(W,H,b,[(40,'図名','令和9年度 税制改正大綱'),(56,'出典','財務省（2026年12月25日 閣議決定）')],hatch('h',45,13,INK,2),big=True)
def sq():
    b=f'<defs>{hatch("h",45,12,INK,2)}</defs>'+R(5,5,470,470,6,INK,'#fff')
    b+=T(240,100,'2027年度',78,'middle',700)+T(240,190,'税制改正大綱',72,'middle',700)
    x=40;w=400;y=226
    b+=R(x,y,w,216,4,fill='#fff')
    for i in range(1,4): b+=L(x+100*i,y,x+100*i,y+216,2,THIN)
    for i,s in enumerate(("'27","'28","'29","'30")): b+=T(x+50+100*i,y+44,s,40,'middle',700)
    for i,(s,r) in enumerate(((0,0),(100,1),(175,0))): b+=R(x+s,y+66+i*48,w-s,32,0,fill=RED if r else 'url(#h)')+R(x+s,y+66+i*48,w-s,32,4,RED if r else INK)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('zeisei-kaisei-taiko-2027',{'kotei':(kotei(),2),'kaji':(kaji(),2),'ie':(ie(),2),'eye':(eye(),1),'sq':(sq(),1)})
