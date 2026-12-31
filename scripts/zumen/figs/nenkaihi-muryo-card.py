"""年会費無料カードの選び方の図。実行：python3 scripts/zumen/figs/nenkaihi-muryo-card.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
# 1 ねじの送り：1回転（1万円）で進む量＝ポイント（1ポイント=k）
def neji(x,y,p,L_,d,c=INK,head=46):
    """x=首の位置 p=1回転の送り L_=ねじ部の長さ d=太さ"""
    b=R(x-head,y-d*.86,head,d*1.72,4,c,HAI)+L(x-head*.5,y-d*.86,x-head*.5,y+d*.86,1.6,c)
    b+=R(x,y-d/2,L_,d,0,fill='#fff');n=int(L_/p)
    t=p*.5
    for i in range(n+1):
        a=x+i*p
        if a+t*.2>x+L_: break
        e=min(a+p*.5,x+L_)
        b+=f'<path d="M{a},{y-d/2} L{e},{y+d/2}" stroke="{c}" stroke-width="{7 if p>40 else 5}" stroke-linecap="round"/>'
    return b+R(x,y-d/2,L_,d,4,c)
def okuri():
    W=720;H=664;k=1.5;x=92;b=T(24,46,'1万円の買い物（1回転）で進む量',28,w=700)
    for i,(n,pt,s,c) in enumerate((('リクルートカード',120,'1.2%',RED),('JCB カード W',100,'1.0%',INK),('エポスカード',50,'0.5%',INK))):
        y=172+i*160
        b+=T(46,y-56,n,27,w=700,c=c)+neji(x,y,pt*k,540,56,c)
        b+=hdim(x,x+pt*k,y+50,'',ext=y+28,c=c)
        b+=T(x+pt*k+14,y+60,f'{pt}ポイント（{s}）',28,w=700,c=c,bg='#fff')
    return sheet(W,H,b,[(28,'図名','ポイントの進み'),(48,'条件','基本の率だけで比べる'),(22,'出典','各社の公式')])
# 2 型合わせ：使い方の穴に合うカード
def kata():
    W=720;H=640;b=T(24,46,'いちばん多い使い方の穴に、合う1枚',28,w=700)
    def katachi(s,x,y,r,**k):
        if s=='o': return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{k["f"]}" stroke="{k["c"]}" stroke-width="4"/>'
        n={'t':3,'s':4,'h':6}[s];a0={'t':-90,'s':-45,'h':0}[s];rr=r*{'t':1.18,'s':1.2,'h':1.06}[s]
        p=' '.join(f'{x+rr*math.cos(math.radians(a0+360*i/n)):.1f},{y+rr*math.sin(math.radians(a0+360*i/n)):.1f}' for i in range(n))
        return f'<polygon points="{p}" fill="{k["f"]}" stroke="{k["c"]}" stroke-width="4" stroke-linejoin="round"/>'
    rows=[('o','どこでも同じに','固定費もまとめる','リクルートカード','どこでも1.2%'),('s','Amazon・コンビニ','39歳以下で申し込む','JCB カード W','提携の店で上乗せ'),('h','マルイ・優待店','海外旅行にも','エポスカード','優待と旅行保険'),('t','楽天市場','','楽天カード','市場で＋2倍')]
    b+=R(24,74,292,468,4,INK,'url(#h)')
    for i,(s,a1,a2,c1,c2) in enumerate(rows):
        y=74+58.5+i*117
        b+=katachi(s,66,y,33,f='#fff',c=INK)
        b+=f'<rect x="108" y="{y-36}" width="200" height="72" fill="#fff"/>'+(T(114,y-4,a1,24,w=700)+T(114,y+25,a2,21) if a2 else T(114,y+9,a1,26,w=700))
        b+=L(322,y,372,y,2.6,RED)+arrow(326,y,180,RED,20,8)
        b+=R(384,y-46,312,92,4,INK,'#fff','rx="10"')+katachi(s,436,y,31,f=AKA,c=RED)
        b+=T(484,y-4,c1,25,w=700)+T(484,y+27,c2,21)
    return sheet(W,H,b,[(27,'図名','使い方で選ぶ'),(45,'条件','4枚とも年会費は永年無料'),(28,'確認','2026年12月')],hatch('h',45,11,THIN,1.2))
# 3 段つきの軸：dカードの還元率（太さ＝率）
def jiku():
    W=720;H=628;k=64;x0=40;b=T(24,46,'dカード（一般）の還元率＝軸の太さ',28,w=700)
    x=lambda m:x0+m*78   # m=0 が2026年11月初め
    X1=x(2.1);X2=x(6);X3=W-30
    b+=L(X1,72,X1,498,2.4,RED,'14 7')+L(X2,72,X2,498,1.6,THIN,'10 7')
    b+=T(X1+8,92,'2027年1月4日',25,w=700,c=RED)+T(X2+8,92,'5月利用分から',22)
    for i,(n,seg) in enumerate((('カードをそのまま出す・ネットで払う',[(x0,X1,1),(X1,X3,.5)]),('スマホのタッチ決済（対象の番号だけ）',[(x0,X1,1),(X1,X2,.5),(X2,X3,1)]),('d払い（支払い方法をdカードに）',[(x0,X3,1)]))):
        y=190+i*132
        b+=T(x0,y-46,n,24,w=700,bg='#fff')
        for a,e,r in seg:
            low=r<1
            b+=R(a,y-r*k/2,e-a,r*k,4,RED if low else INK,AKA if low else HAI)
            b+=T((a+e)/2,y+10,f'{r:g}%' if low else '1%',28,'middle',700,RED if low else INK)
        b+=L(x0-14,y,X3+12,y,1.4,THIN,'22 6 5 6')
    b+=T(x0,526,'GOLD U・GOLD・PLATINUMは変わらない',22,c=THIN)
    return sheet(W,H,b,[(30,'図名','dカードの改定'),(42,'条件','太さは率に比例'),(28,'出典','dカード公式')])
def eye():
    W,H=1200,630;b=T(54,124,'年会費無料のカード',86,w=700)+T(56,196,'どれが合う？　1万円で進むポイント',42)
    for i,(n,pt,s,c) in enumerate((('リクルート',120,'1.2%',RED),('JCB W',100,'1.0%',INK),('エポス',50,'0.5%',INK))):
        y=262+i*88
        b+=T(54,y+16,n,44,w=700,c=c)+neji(400,y,pt*1.45,500,54,c,40)+T(930,y+20,f'{pt}pt',58,w=700,c=c)
    return sheet(W,H,b,[(48,'図名','カードごとのポイントの進み'),(46,'条件','基本の還元率だけで比べる')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,92,'年会費無料',74,'middle',700)+T(240,164,'カードの選び方',58,'middle',700)
    for i,(s,pt,c) in enumerate((('1.2%',120,RED),('1.0%',100,INK),('0.5%',50,INK))):
        y=226+i*84
        b+=neji(66,y,pt*.9,230,46,c,32)+T(452,y+20,s,56,'end',700,c)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('nenkaihi-muryo-card',{'okuri':(okuri(),2),'kata':(kata(),2),'dcard':(jiku(),2),'eye':(eye(),1),'sq':(sq(),1)})
