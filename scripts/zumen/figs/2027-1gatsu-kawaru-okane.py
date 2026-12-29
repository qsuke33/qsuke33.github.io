"""2027年1月から変わるお金の図。実行：python3 scripts/zumen/figs/2027-1gatsu-kawaru-okane.py"""
import datetime,os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
D0=datetime.date(2027,1,1)
def day(m,d): return (datetime.date(2027,m,d)-D0).days
def monosashi(x,y0,k,w,fs,red=True):
    """2027年の目盛り（縦）。1日=k px。1月だけ朱の斜線"""
    b=R(x,y0,w,365*k,0,fill='#fff')
    if red: b+=R(x,y0,w,31*k,0,fill='url(#r)')
    b+=R(x,y0,w,365*k,4)
    for m in range(1,13):
        y=y0+day(m,1)*k
        if m>1: b+=L(x,y,x+w*.42,y,2.6)
        n=(datetime.date(2027+m//12,m%12+1,1)-datetime.date(2027,m,1)).days
        if n*k>30:
            for i in (1,2): b+=L(x,y+n*k*i/3,x+w*.2,y+n*k*i/3,1.4)
        b+=T(x+w-10,y+n*k/2+fs*.36,m,fs,'end',700,RED if m==1 else INK,bg='#fff' if m==1 else None)
    return b
# 1 1年のものさし
def nenkan():
    W=720;H=860;y0=74;k=1.78;x=30;w=92;b=''
    b+=T(x,48,'2027年（月）',26,w=700)
    b+=monosashi(x,y0,k,w,26)
    xe=x+w;xt=196
    items=[('給料の天引きが減る','1月に支払われる給料から',1,1,1),
           ('防衛特別所得税が始まる','上乗せの合計は2.1%のまま',1,1,1),
           ('NISAの新しい枠・こどもNISA','こどもは0〜17歳、年60万円まで',1,1,1),
           ('iDeCoの上限が上がる','1月26日の引き落とし分から',1,26,1),
           ('電気・都市ガスの値引き','1月と2月の使用分',1,31,1),
           ('相続登記の期限','3月31日（前に相続した土地・建物）',3,31,0),
           ('食料品の消費税が8%→1%','4月1日から2年間',4,1,0),
           ('厚生年金の上限が上がる','9月から。月65万円→68万円',9,1,0),
           ('パートの社会保険が広がる','10月から。従業員36人以上の会社',10,1,0)]
    ys=[92,170,248,326,404,490,568,646,724]
    for i,((a,c,m,d,r),y) in enumerate(zip(items,ys)):
        col=RED if r else INK
        yy=y0+day(m,d)*k+(3 if d==1 and m==1 else 0)
        if m==1 and d==1: yy=y0+6+i*9
        b+=f'<circle cx="{xe}" cy="{yy}" r="5" fill="{col}"/>'+f'<path d="M{xe},{yy} L{xt-26},{y-8} H{xt-8}" fill="none" stroke="{col}" stroke-width="2"/>'
        b+=T(xt,y,a,29,w=700,c=col)+T(xt,y+32,c,24)
    return sheet(W,H,b,[(38,'図名','2027年に変わるお金'),(44,'出典','国税庁・金融庁・厚労省など')],hatch('r',45,11,RED,1.5))
# 2 はめあい：天引きの合計（穴）と1年分の税金（軸）。すきまが12月に戻る
def sukima():
    W=720;H=726;k=600/88680;x0=60;b=''
    tax=57700
    for y,yr,mon,tot in((110,'2026年','7,390',88680),(400,'2027年','7,230',86760)):
        w=tot*k;t=tax*k
        b+=T(x0,y-52,yr,30,w=700)+T(x0+112,y-52,f'毎月 {mon}円 × 12か月',26)
        # 穴の側（ハッチングの壁）
        b+=R(x0-22,y-22,w+44,154,3,fill='url(#h)')+R(x0,y,w,110,3.4,fill='#fff')
        # 軸＝税金
        b+=R(x0,y+5,t,100,0,fill='#dfe3e8')+R(x0,y+5,t,100,3.4)
        b+=T(x0+t/2,y+46,'1年分の所得税',27,'middle',700)+T(x0+t/2,y+84,'57,700円',32,'middle',700)
        b+=T(x0+t+(w-t)/2,y+46,'12月に戻る',26,'middle',c=RED)+T(x0+t+(w-t)/2,y+84,f'{tot-tax:,}円',32,'middle',700,RED)
        b+=hdim(x0,x0+w,y+170,'',ext=y+134)+T(x0+w/2,y+162,f'天引きの合計 {tot:,}円',26,'middle',bg='#fff')
        if tot<88680:
            xa=x0+w;xb=x0+88680*k
            b+=L(xb,110+134,xb,y-30,1.6,RED,'8 6')
    b+=T(24,H-100,'※税金の大きさは同じ。毎月の天引きが減った分、12月に戻る分も減る',21,c=THIN)
    return sheet(W,H,b,[(27,'図名','天引きと年末調整'),(43,'条件','年収400万円・独身・賞与なし')],hatch('h',45,10))
# 3 上乗せの税：同じ高さの2つの部品
def uwanose():
    W=720;H=520;k=.12;b='';y1=366
    xs=(120,430);w=170
    b+=T(24,48,'所得税が10万円の人に、上乗せされる税金',26,w=700)
    h=2100*k
    b+=R(xs[0],y1-h,w,h,0,fill='url(#a)')+R(xs[0],y1-h,w,h,4)
    hb=1100*k;ha=1000*k
    b+=R(xs[1],y1-hb,w,hb,0,fill='url(#a)')+R(xs[1],y1-h,w,ha,0,fill='#fbd9cf')+R(xs[1],y1-h,w,h,4)+L(xs[1],y1-hb,xs[1]+w,y1-hb,3)
    def lab(x,y,a,v,c=INK,f='#fff'):
        return R(x+14,y-34,w-28,74,0,fill=f)+T(x+w/2,y-6,a,24,'middle',700,c)+T(x+w/2,y+28,v,28,'middle',700,c)
    b+=lab(xs[0],y1-h/2,'復興特別','2,100円')
    b+=lab(xs[1],y1-hb/2,'復興特別','1,100円')+lab(xs[1],y1-h+ha/2,'防衛特別','1,000円',RED,'#fbd9cf')
    b+=T(xs[0]+w/2,y1+42,'2026年',28,'middle',700)+T(xs[1]+w/2,y1+42,'2027年',28,'middle',700)
    b+=L(xs[0]-10,y1-h,xs[1]+w+70,y1-h,1.4,THIN,'26 6 6 6')
    b+=vdim(y1-h,y1,xs[1]+w+52,'合計2.1%',ext=xs[1]+w,sz=26,w=700)
    b+=vdim(y1-h,y1,xs[0]-34,'合計2.1%',ext=xs[0],sz=26,w=700)
    return sheet(W,H,b,[(40,'図名','上乗せの合計は同じ'),(44,'出典','国税庁をもとに作図')],hatch('a',45,12))
# 4 こどもNISA：年齢の管と弁
def ben(x,y,s,op,c):
    """弁の記号（向かい合う三角）。op: 0=閉 1=条件つき 2=開"""
    f={0:c,1:'#fff',2:'#fff'}[op]
    b=f'<polygon points="{x-s},{y-s*.8} {x-s},{y+s*.8} {x+s},{y-s*.8} {x+s},{y+s*.8}" fill="{f}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
    return b+L(x,y,x,y-s*1.25,4,c)+L(x-s*.6,y-s*1.25,x+s*.6,y-s*1.25,6,c)
def nenrei():
    W=720;H=520;k=29.5;x0=50;y=226;r=40;b=''
    x=lambda a:x0+a*k
    end=x(21)
    b+=R(x(0),y-r,12*k,2*r,0,fill='url(#h)')+R(x(12),y-r,6*k,2*r,0,fill='#fbd9cf')
    b+=f'<path d="M{end},{y-r} H{x(0)} V{y+r} H{end}" fill="none" stroke="{INK}" stroke-width="4"/>'
    b+=f'<path d="M{end},{y-r-8} C{end+16},{y-20} {end-16},{y+20} {end},{y+r+8}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    for a in(12,18): b+=L(x(a),y-r-10,x(a),y+r+10,4)
    # 引き出し口
    for a,op,c in((6,0,INK),(15,1,RED),(19.5,2,INK)):
        X=x(a); b+=R(X-13,y+r,26,86,3.4,fill='#fff')+f'<g transform="translate({X},{y+r+44}) rotate(90)">'+ben(0,0,25,op,c)+'</g>'
    b+=R(x(6)-140,y-22,280,44,0,fill='#fff')+T(x(6),y+10,'原則 引き出せない',28,'middle',700)
    b+=T(x(15),y+10,'条件つき',28,'middle',700,RED)
    b+=T(x(19.5)+2,y+10,'自由',27,'middle',700)
    for a in(0,12,18): b+=T(x(a),y-r-24,f'{a}歳',28,'middle' if a else 'start',700)
    b+=T(24,48,'こどもNISAのお金は、いつ引き出せるか',26,w=700)
    b+=T(24,92,'0〜17歳：年60万円・合計600万円まで積み立て',24)
    b+=T(x(6),y+r+116,'災害などは別',24,'middle')+T(x(15)-6,y+r+116,'子どものために',24,'middle',c=RED)+T(x(15)-6,y+r+146,'使う場合など',24,'middle',c=RED)
    b+=T(x(20),y+r+116,'大人の',24,'middle')+T(x(20),y+r+146,'NISAへ',24,'middle')
    return sheet(W,H,b,[(40,'図名','こどもNISAの引き出し'),(38,'出典','金融庁をもとに作図')],hatch('h',45,12,THIN,1.1))
def eye():
    W,H=1200,630;d=hatch('r',45,18,RED,2.4)
    b=T(54,134,'2027年1月から',74,w=700)+T(50,262,'変わるお金',116,w=700)
    for i,s in enumerate(('給料の天引き','こどもNISA','iDeCo・電気代')):
        b+=balloon(80,330+i*62,i+1,r=25)+T(122,344+i*62,s,44,w=700)
    # 横向きの目盛り：1月を拡大
    x=760;y=40;w=380;h=444
    b+=R(x,y,w,h,0,fill='#fff')+R(x,y,w,196,0,fill='url(#r)')+R(x,y,w,h,6)
    for i in range(1,24):
        yy=y+196*i/10
        if yy<y+h-4: b+=L(x,yy,x+(150 if i%10==0 else 84 if i%5==0 else 50),yy,5 if i%10==0 else 3)
    b+=T(x+w-26,y+140,'1月',112,'end',700,RED,bg='#fff')+T(x+w-26,y+338,'2月',112,'end',700)
    return sheet(W,H,b,[(44,'図名','2027年に変わるお金'),(56,'出典','国税庁・金融庁・厚労省など')],d,big=True)
def sq():
    b=f'<defs>{hatch("r",45,16,RED,2.2)}</defs>'+R(5,5,470,470,6,INK,'#fff')
    b+=T(240,96,'2027年1月から',62,'middle',700)+T(240,186,'変わるお金',86,'middle',700)
    x,y,w,h=40,222,400,212
    b+=R(x,y,w,h,0,fill='#fff')+R(x,y,w*.62,h,0,fill='url(#r)')+R(x,y,w,h,5)
    for i in range(1,16):
        X=x+w*.62*i/10
        if X<x+w-3: b+=L(X,y,X,y+(92 if i%10==0 else 52 if i%5==0 else 30),4 if i%5==0 else 2.6)
    b+=T(x+w*.31,y+180,'1月',104,'middle',700,RED,bg='#fff')+T(x+w*.82,y+180,'2月',62,'middle',700)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('2027-1gatsu-kawaru-okane',{'nenkan':(nenkan(),2),'sukima':(sukima(),2),'uwanose':(uwanose(),2),'nenrei':(nenrei(),2),'eye':(eye(),1),'sq':(sq(),1)})
