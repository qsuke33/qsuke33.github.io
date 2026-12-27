"""源泉徴収票の見方の図。実行：python3 scripts/zumen/figs/gensen-choshuhyo-mikata.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
from zu import HERE
# 1 札束の図面
def satsu():
    k=5.7; W=720;H=742; x0=122; w=76*k; y0=72
    h1,h2,h3=12.4*k,16.29*k,11.31*k; y1=y0+h1;y2=y1+h2;y3=y2+h3
    d=hatch('a',45,13)+hatch('b',-45,8)
    b=''
    b+=R(x0,y0,w,h1,0,fill='url(#a)')+R(x0,y1,w,h2,0,fill='url(#b)')+R(x0,y2,w,h3,0,fill='#fbd9cf')
    # 紙の重なり（10万円ごとに細い線）
    for i in range(1,12):
        yy=y3-i*k
        if yy>y2+3:b+=L(x0,yy,x0+w,yy,.8,'#e79c8a')
    tax=0.577*k
    b+=R(x0,y3-tax,w,tax,0,fill=RED)
    b+=R(x0,y0,w,y3-y0,4.2)+L(x0,y1,x0+w,y1,3)+L(x0,y2,x0+w,y2,3)
    cx=x0+w/2
    for ya,yb,s,v in((y0,y1,'給与所得控除','124万円'),(y1,y2,'所得控除','約163万円'),(y2,y3,'税率がかかる分','約113万円')):
        m=(ya+yb)/2; red=s.startswith('税率')
        b+=R(cx-186,m-22,372,44,0,fill='#fbd9cf' if red else '#fff')
        b+=T(cx-176,m+10,s,26,w=700 if red else 400,c=RED if red else INK)+T(cx+176,m+10,v,29,'end',700,RED if red else INK)
    b+=vdim(y0,y3,66,'年収400万円＝40mm',ext=x0,sz=25)
    for ya,yb,s in((y0,y1,'12.4'),(y1,y2,'16.3'),(y2,y3,'11.3')): b+=vdim(ya,yb,x0+w+36,s,ext=x0+w,rot=False,sz=26)
    b+=T(x0+w+22,y0-22,'(mm)',24,c=THIN)
    b+=T(x0,y0-24,'1万円札 400枚を横から見た図',25)
    # A部詳細 10:1
    cx2,cy2,r=250,468,112
    ax,ay=x0+58,y3-2
    b+=f'<circle cx="{ax}" cy="{ay}" r="19" fill="none" stroke="{RED}" stroke-width="2.6"/>'
    b+=L(ax-6,ay+18,cx2-78,cy2-82,2,RED)+T(ax+26,ay+31,'A',28,w=700,c=RED)
    b+=f'<clipPath id="c"><circle cx="{cx2}" cy="{cy2}" r="{r}"/></clipPath><g clip-path="url(#c)">'+R(cx2-r,cy2-r,2*r,2*r,0,fill='#fff')
    kk=57; base=cy2+58; tt=0.577*kk
    b+=R(cx2-r,cy2-r,2*r,base-tt-cy2+r,0,fill='#fbd9cf')
    y=base-tt
    while y>cy2-r: b+=L(cx2-r,y,cx2+r,y,1.6,'#e79c8a'); y-=kk*.1
    b+=R(cx2-r,base-tt,2*r,tt,0,fill=RED)
    for i in range(1,6): b+=L(cx2-r,base-i*kk*.1,cx2+r,base-i*kk*.1,1.1,'#fff')
    b+=L(cx2-r,base,cx2+r,base,4)+'</g>'+f'<circle cx="{cx2}" cy="{cy2}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>'
    b+=vdim(base-tt,base,cx2+r+34,'',ext=cx2+r-24,rot=False,c=RED)
    b+=T(cx2+r+56,base-tt/2-32,'所得税',27,c=RED)+T(cx2+r+56,base-tt/2+16,'約5.8万円',44,w=700,c=RED)+T(cx2+r+56,base-tt/2+54,'厚さ 0.6mm（お札6枚弱）',25,c=RED)
    b+=T(cx2+r+34,cy2-74,'A部詳細 10:1',26,w=700)
    b+=T(24,H-104,'※ほかの控除なし。復興特別所得税を含む。お札1枚約0.1mm',22,c=THIN)
    return sheet(W,H,b,[(31,'図名','年収400万円の税'),(46,'条件','独身・40歳未満・賞与なし'),(18,'年分','2026年')],d)
# 2 公式の用紙＋部品番号
F=img64(os.path.join(HERE,'sozai','gensen-form.png')); FW,FH=1363,881  # 国税庁 F1-1 受給者交付用（2026-12-28 取得）
def crop(id,sx,sy,sw,sh,x,y,s):
    return f'<clipPath id="{id}"><rect x="{x}" y="{y}" width="{sw*s}" height="{sh*s}"/></clipPath><g clip-path="url(#{id})"><image href="{F}" x="{x-sx*s}" y="{y-sy*s}" width="{FW*s}" height="{FH*s}"/></g>'
def val(x,y,s,sz=36): return T(x,y,s,sz,'end',400,'#1d3f8f','N',1.5)
def yoshi():
    W=720;H=1010; s=.5; ox,oy=22,22; b=crop('o',12,8,1340,690,ox,oy,s)
    fx=lambda x:ox+(x-12)*s; fy=lambda y:oy+(y-8)*s
    b+=R(fx(296),fy(290),1048*s,118*s,4.5,RED)
    b+=L(4,376,W-4,376,1.6)
    b+=T(24,412,'赤い枠の拡大',27,w=700,c=RED)+T(W-24,412,'青い数字は見本（年収400万円）',24,'end',c=THIN)
    k=1.25; y1=478;y2=708
    b+=crop('p',294,290,541,119,22,y1,k)+crop('q',832,290,513,119,22+13,y2,k)
    bx=lambda x,o,x0:x0+(x-o)*k
    b+=val(bx(562,294,22),y1+131,'4,000,000')+val(bx(828,294,22),y1+131,'2,760,000')
    b+=val(bx(1084,832,35),y2+131,'1,628,600')+val(bx(1322,832,35),y2+131,'57,700')
    for x,y,n,tx in((90,y1-24,'1',150),(430,y1-24,'2',480),(90,y2-24,'3',150),(430,y2-24,'4',480)):
        b+=balloon(x,y,n,tx+20,y+26)
    # ④を赤鉛筆で囲む
    b+=f'<path d="M{bx(1092,832,35)-2},{y2+100} C{bx(1100,832,35)},{y2+48} {bx(1330,832,35)},{y2+44} {bx(1346,832,35)+8},{y2+98} C{bx(1352,832,35)+6},{y2+160} {bx(1120,832,35)},{y2+166} {bx(1088,832,35)-8},{y2+112}" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
    b+=T(W-30,y2+196,'これが1年分の所得税',27,'end',700,RED)
    return sheet(W,H,b,[(30,'図名','源泉徴収票・上の段'),(52,'出典','国税庁（受給者交付用）を加工')])
def shita():
    W=720;H=800;k=1.25;b=''
    ys=[84,300,516]
    b+=crop('a1',413,406,574,178,22,ys[0]-6,1.0)   # 扶養の数
    b+=crop('a2',296,584,538,111,22,ys[1],k)
    b+=crop('a3',833,584,512,111,35,ys[2],k)
    for x,y,n,tx,ty in((52,40,'5',120,80),(90,ys[1]-24,'6',150,ys[1]+2),(420,ys[1]-24,'7',470,ys[1]+2),(90,ys[2]-24,'7',150,ys[2]+2),(420,ys[2]-24,'8',470,ys[2]+2)):
        b+=balloon(x,y,n,tx,ty)
    b+=T(612,150,'扶養の',26,w=700)+T(612,184,'人数',26,w=700)
    b+=T(22,694,'※ 控除対象配偶者の「有」の欄は、この左にあります',24,c=THIN)
    return sheet(W,H,b,[(30,'図名','源泉徴収票・下の段'),(52,'出典','国税庁（受給者交付用）を加工')])
# 3 時期の図（軸の図面。長い5年は破断線で省略）
def jiku():
    W=720;H=556;k=3.75;x=lambda d:44+d*k   # d=12/1からの日数
    cy=236;b='';d=hatch('h',45,11,RED,1.6)
    j1=x(31);j31=x(62);f16=x(77);m15=x(105);br=556;end=690
    b+=L(26,cy,W-22,cy,1.4,THIN,'26 6 6 6')
    # 細い軸（もらう時期）1/31まで。胴体の中はかくれ線
    b+=R(x(0),cy-34,j1-x(0),68,4,fill='#fff')
    # 胴体 1/1〜
    b+=f'<path d="M{br},{cy-70} H{j1} V{cy+70} H{br}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    b+=f'<path d="M{br+26},{cy-70} H{end} V{cy+70} H{br+26}" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    for q in(br,br+26): b+=f'<path d="M{q},{cy-78} C{q+22},{cy-40} {q-22},{cy-20} {q},{cy} S{q+22},{cy+40} {q},{cy+78}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b+=L(j1,cy-34,j31,cy-34,2.4,INK,'11 7')+L(j1,cy+34,j31,cy+34,2.4,INK,'11 7')+L(j31,cy-34,j31,cy+34,2.4,INK,'11 7')
    # つば（確定申告の期間）
    b+=R(f16,cy-104,m15-f16,208,4.4,RED,'#fff')+R(f16,cy-104,m15-f16,208,4.4,RED,'url(#h)')
    b+=L(26,cy,W-22,cy,1.4,THIN,'26 6 6 6')
    b+=hdim(x(0),j31,96,'',ext=cy-34)+T(x(0)-4,40,'源泉徴収票をもらう',26,w=700)+T(x(0)-4,74,'翌年1月31日まで',25)
    b+=hdim(f16,m15,96,'',ext=cy-104,c=RED)+T(f16-4,40,'申告の義務がある人',26,w=700,c=RED)+T(f16-4,74,'2/16〜3/15',26,c=RED)
    b+=hdim(j1,end,404,'',ext=cy+70)+T((j1+end)/2,390,'還付申告（税金が戻るだけの申告）',26,'middle',700)
    b+=T(j1,440,'2027年1月1日',24)+T(end,440,'2031年12月31日',24,'end')+T((j1+end)/2,440,'5年間',27,'middle',700)
    b+=T(br+13,cy-86,'省略',24,'middle',c=THIN)
    return sheet(W,H,b,[(26,'図名','時期と期限'),(26,'年分','2026年分の税金'),(32,'出典','国税庁をもとに作図')],d)
# 4 アイキャッチ 1200x630（読める大きさの記事名）
def maru(x0,y0,k):
    """④の欄を赤鉛筆で囲む"""
    b=crop('e',1088,290,257,119,x0,y0,k)+val(x0+(1322-1088)*k,y0+105*k,'57,700',40*k)
    f=lambda x,y:f'{x0+x*k:.0f},{y0+y*k:.0f}'
    return b+f'<path d="M{f(-7,77)} C{f(3,40)} {f(241,34)} {f(264,75)} C{f(272,126)} {f(36,134)} {f(-11,88)}" fill="none" stroke="{RED}" stroke-width="{4.6*k:.1f}" stroke-linecap="round"/>'
def eye():
    W,H=1200,630
    b=T(54,142,'源泉徴収票は',66,w=700)+T(50,272,'ここを見る',106,w=700)+T(56,346,'2026年分・年末調整のあと',38,c=THIN)
    x0,y0=646,120; b+=maru(x0,y0,1.95)+balloon(x0+34,y0-62,'4',x0+92,y0+2,34)
    b+=T(x0+500,y0+306,'1年分の所得税',48,'end',700,RED)+T(x0+500,y0+356,'金額は年収400万円の見本',36,'end',c=THIN)
    return sheet(W,H,b,[(36,'図名','源泉徴収票の見方'),(62,'出典','国税庁の用紙（受給者交付用）を加工')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,108,'源泉徴収票',82,'middle',700)+T(240,206,'ここを見る',82,'middle',700)
    b+=maru(38,248,1.57)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
save('gensen-choshuhyo-mikata',{'yoshi':(yoshi(),2),'satsu':(satsu(),2),'shita':(shita(),2),'jiku':(jiku(),2),'eye':(eye(),1),'sq':(sq(),1)})
