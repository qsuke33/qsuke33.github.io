"""SBI証券と楽天証券の比較の図。実行：python3 scripts/zumen/figs/nisa-sbi-rakuten.py"""
import datetime,os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
# 1 対称図：中心線をはさんで見くらべる
def taisho():
    W=720;H=752;cx=360;b='';x1,x2=28,692;y0=84;rh=140
    b+=T(194,56,'SBI証券',34,'middle',700)+T(526,56,'楽天証券',34,'middle',700)
    rows=[('NISAの売買手数料',('0円','投信・国内株・米国株'),('0円','投信・国内株・米国株'),0),
          ('eMAXIS Slim（S&amp;P500）を持つと',('年0.028%','のポイント'),('0','楽天・プラスなら0.028%'),-1),
          ('クレカ積立（年会費無料カード）',('0.5%','年10万円以上使う人'),('0.5%','使う額の条件なし'),1),
          ('つないだ銀行の普通預金',('年0.61%','2027年1月1日から'),('年0.68%','2月1日から・1,000万円まで'),1)]
    hb=len(rows)*rh
    b+=R(x1,y0,x2-x1,hb,4.2)
    for i,(t,a,c,win) in enumerate(rows):
        y=y0+i*rh
        if i: b+=L(x1,y,x2,y,1.6)
        for s,(v,n) in((-1,a),(1,c)):
            X=cx+s*166;hit=(win==s)
            if hit: b+=R(min(cx,cx+s*332)+(0 if s>0 else 0)+2,y+44,328,rh-46,0,fill='#fbd9cf')
            b+=T(X,y+88,v,38,'middle',700,RED if hit else INK)+(T(X,y+122,n,22,'middle',c=RED if hit else INK) if n else '')
        b+=L(cx,y+44,cx,y+rh,1.6,THIN,'26 6 6 6')+R(x1+2,y+2,x2-x1-4,42,0,fill='#eceef1')+T(cx,y+32,t,25,'middle',700)
    b+=L(cx,y0-52,cx,y0,1.6,THIN,'26 6 6 6')
    b+=R(x1,y0,x2-x1,hb,4.2)
    return sheet(W,H,b,[(36,'図名','左右の見くらべ図'),(26,'時点','2026年12月'),(36,'出典','各社の公式サイト')])
# 2 クレカ積立：月10万円でもらえるポイント（中心から左右へ。1ポイント=k）
def card():
    W=720;H=782;k=.078;b='';cy=0
    b+=T(24,46,'毎月10万円の積立で、毎月もらえるポイント',26,w=700)
    def grp(y,name,rows):
        o=T(24,y,name,28,w=700); y+=20
        for a,cond,p,r in rows:
            o+=T(28,y+32,a,25,w=700)+T(28,y+62,cond,22,c=THIN if not r else RED)
            o+=R(372,y+10,p*k*2.6 if p else 3,50,0,fill='#fbd9cf' if r else 'url(#h)')+R(372,y+10,p*k*2.6 if p else 3,50,3.4,RED if r else INK)
            o+=T(372+p*k*2.6+14,y+46,f'{p:,}',32,w=700,c=RED if r else INK)
            y+=84
        return o+L(372,y-len(rows)*84,372,y-10,4),y
    o,y=grp(96,'SBI証券（三井住友カード）',[('一般（NL）','年10万円以上使う',500,0),('ゴールド（NL）','年10万円以上使う',750,0),('ゴールド（NL）','年100万円以上使う',1000,0)]); b+=o
    b+=L(4,y+8,W-4,y+8,1.6)
    o,y=grp(y+52,'楽天証券（楽天カード）',[('楽天カード（一般）','使う額の条件なし',500,1),('ゴールドカード','使う額の条件なし',750,1),('プレミアムカード','使う額の条件なし',1000,1)]); b+=o
    return sheet(W,H,b,[(39,'図名','クレカ積立のポイント'),(34,'条件','低コストの投信'),(27,'時点','2026年12月')],hatch('h',45,10))
# 3 届け出の期間と、買付で締まる所（1日=k）
def todoke():
    W=720;H=440;D=datetime.date;d0=D(2026,10,1);k=640/365;x0=40;b='';y=196;h=84
    x=lambda m,d,yy=2027:x0+(D(yy,m,d)-d0).days*k
    e=x(10,1);j=x(1,1)
    b+=T(24,46,'2027年のNISAを、別の証券会社で使うには',26,w=700)
    b+=R(x0,y,e-x0,h,0,fill='#fff')+R(j,y,e-j,h,0,fill='url(#r)')+R(x0,y,e-x0,h,4.2)+L(j,y-26,j,y+h+14,3)
    b+=T((x0+j)/2,y+52,'届け出できる',25,'middle',700)
    b+=R(j+36,y+8,432,h-16,0,fill='#fff')+T((j+e)/2,y+37,'まだ買っていなければ届け出できる',25,'middle',700)+T((j+e)/2,y+67,'1回でも買うと、2027年は変えられない',24,'middle',700,RED)
    b+=hdim(x0,e,y-56,'届け出の期間',ext=y,w=700)
    b+=T(x0,y+h+44,'2026/10/1',25)+T(j,y+h+44,'1/1',25,'middle')+T(e,y+h+44,'2027/9/30',25,'end')
    return sheet(W,H,b,[(36,'図名','届け出の期間'),(40,'対象','2027年分のNISA'),(24,'出典','金融庁')],hatch('r',45,12,RED,1.3))
def eye():
    W,H=1200,630
    b=L(600,120,600,H-130,2.4,THIN,'40 8 8 8')
    b+=T(600,96,'新NISAの口座選び',52,'middle',700,bg='#fff')
    b+=T(300,250,'SBI証券',100,'middle',700)+T(900,250,'楽天証券',100,'middle',700)
    for X,a,c,r in((300,'eMAXIS Slimを','持つだけでポイント',1),(900,'楽天カード・楽天銀行を','使う人に合う',0)):
        b+=R(X-262,300,524,152,5,RED if r else INK,'#fbd9cf' if r else '#fff')+T(X,364,a,44,'middle',700,RED if r else INK)+T(X,424,c,44,'middle',700,RED if r else INK)
    return sheet(W,H,b,[(56,'図名','SBI証券と楽天証券、どっち？'),(44,'出典','各社の公式サイト')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,84,'新NISAは',60,'middle',700)
    b+=L(240,112,240,326,2.4,THIN,'30 7 7 7')
    b+=R(26,140,200,170,5,RED,'#fbd9cf')+T(126,214,'SBI',84,'middle',700,RED)+T(126,284,'証券',60,'middle',700,RED)
    b+=R(254,140,200,170,5,INK)+T(354,214,'楽天',78,'middle',700)+T(354,284,'証券',60,'middle',700)
    b+=T(240,410,'どっち？',92,'middle',700,bg='#fff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('nisa-sbi-rakuten',{'taisho':(taisho(),2),'card':(card(),2),'todoke':(todoke(),2),'eye':(eye(),1),'sq':(sq(),1)})
