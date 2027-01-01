"""医療費控除の図。実行：python3 scripts/zumen/figs/iryohi-kojo-yarikata.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
MIZU='#dfe3e8'; AKA='#fbd9cf'
# 1 堰の断面：線を越えた分が控除になる（1万円=k）
def seki_one(x,base,w,k,wall,level,c=RED):
    """x から幅 w の水槽。wall=堰の高さ level=水位（万円）"""
    b='';tw=34;xw=x+w-tw;ln=max(level*k-52,4)
    b+=R(x,base-wall*k,w-tw,wall*k,0,fill=MIZU)+R(x,base-level*k,w,(level-wall)*k,0,fill=AKA)
    b+=f'<path d="M{x+w},{base-level*k} q30,2 34,40 l0,{ln} l-12,0 l0,{-ln+4} q-4,-22 -22,-24 Z" fill="{AKA}"/>'
    b+=L(x,base-level*k,x+w,base-level*k,3.4,c)
    b+=L(x,base-wall*k,xw,base-wall*k,2,THIN,'9 6')
    b+=R(xw,base-wall*k,tw,wall*k,4,INK,'url(#h)')+L(x,base-max(level,wall)*k-26,x,base,5)
    return b
def seki():
    W=720;H=688;k=16;base=566;b=''
    b+=T(24,46,'線を越えた分だけが、控除になる',28,w=700)
    b+=L(16,base,W-16,base,5)+R(16,base+2,W-32,12,0,fill='url(#h)')
    d=[(34,'所得200万円以上',10,20,'10万','20万','10万円'),(268,'所得150万円',7.5,9,'7.5万','9万','1.5万円'),(502,'市販薬の税制',1.2,3,'1.2万','3万','1.8万円')]
    for x,t,wl,lv,sw,sl,so in d:
        w=150;b+=seki_one(x,base,w,k,wl,lv)
        top=base-lv*k
        b+=T(x+4,120,t,26,w=700)
        b+=T(x+4,152,f'払った額 {sl}円',23)
        yo=(top+base-wl*k)/2
        if lv-wl>5: b+=T(x+60,yo-4,'控除',26,'middle',700,RED)+T(x+60,yo+28,so,30,'middle',700,RED)
        else: b+=T(x+8,top-16,f'控除 {so}',27,w=700,c=RED,bg='#fff')
        if wl>3: b+=T(x+58,base-wl*k/2-2,'線の高さ',22,'middle')+T(x+58,base-wl*k/2+26,sw+'円',27,'middle',700)
    b+=T(502+4,base+0-3*k-52,'線の高さ 1.2万円',23,bg='#fff')
    return sheet(W,H,b,[(27,'図名','控除になる額'),(50,'条件','保険などの補てんなしの例'),(20,'出典','国税庁')],hatch('h',45,9,INK,1.5))
# 2 棒のつぎ足し：1人では届かない分も家族で足す（1万円=k）
def tsugi():
    W=720;H=520;k=48;x0=40;b='';h=50
    x=lambda v:x0+v*k
    b+=T(24,46,'1人では10万円に届かなくても、足すと越える',27,w=700)
    y=112
    for i,(n,v) in enumerate((('本人',4),('配偶者',3),('子',5))):
        yy=y+i*66
        b+=R(x0,yy,v*k,h,0,fill=MIZU)+R(x0,yy,v*k,h,4)+T(x0+v*k/2,yy+34,f'{n} {v}万円' if v>3 else f'{n}{v}万円',25,'middle',700)
    yy=y+246;xx=0
    for n,v in (('本人',4),('配偶者',3),('子',5)):
        b+=R(x(xx),yy,v*k,h+10,0,fill=MIZU);xx+=v
    b+=R(x(10),yy,2*k,h+10,0,fill=AKA)
    for v in(4,7): b+=f'<path d="M{x(v)},{yy} v18 h12 v24 h-12 v18" fill="none" stroke="{INK}" stroke-width="3"/>'
    b+=R(x0,yy,12*k,h+10,4.4)+T(x(2),yy+40,'4万',28,'middle',700)+T(x(5.5),yy+40,'3万',28,'middle',700)+T(x(8.5),yy+40,'5万',28,'middle',700)
    b+=L(x(10),86,x(10),yy+h+22,3,RED,'14 7')+T(x(10)+12,112,'10万円の線',26,w=700,c=RED)
    b+=T(x(11),yy-14,'2万',30,'middle',700,RED)
    b+=T(x0,yy-14,'3人ぶんを1人の申告にまとめる：12万円',25,w=700,bg='#fff')
    return sheet(W,H,b,[(30,'図名','家族の分の合算'),(44,'条件','所得200万円以上の人の例'),(20,'出典','国税庁')])
# 3 順送り：手順を1本の帯の上で進める
def junokuri():
    W=720;H=756;b='';b+=T(24,46,'集める → 入力する → 出す → 戻る',28,w=700)
    yb=[92,240,388,536];X=36;w=128
    b+=R(X,80,w,588,0,fill=MIZU)+L(X,76,X,668,4)+L(X+w,76,X+w,668,4)
    b+=f'<path d="M{X},76 l22,-12 l20,14 l24,-14 l22,12 l20,-10 l20,10" fill="none" stroke="{INK}" stroke-width="3"/>'
    for i in range(9): b+=f'<circle cx="{X+14}" cy="{102+i*66}" r="7" fill="#fff" stroke="{INK}" stroke-width="2.4"/><circle cx="{X+w-14}" cy="{102+i*66}" r="7" fill="#fff" stroke="{INK}" stroke-width="2.4"/>'
    cx=X+w/2
    def step(i,t,l1,l2,c=INK):
        y=yb[i];o=balloon(cx+140,y+38,i+1,cx+34,y+56,24,RED)
        return o+T(cx+178,y+48,t,29,w=700,c=c)+T(cx+178,y+82,l1,24)+T(cx+178,y+112,l2,24)
    # 1 領収書
    y=yb[0]
    for j in(16,8,0): b+=R(cx-26-j/2+4,y+14+j,48,66,2.6,INK,'#fff')
    for j in range(3): b+=L(cx-14,y+32+j*14,cx+14,y+32+j*14,2.4)
    b+=step(0,'医療費を集計する','領収書か「医療費のお知らせ」','医療費のデータは2月9日から')
    # 2 スマホ
    y=yb[1];b+=R(cx-24,y+8,48,92,4,INK,'#fff','rx="8"')+R(cx-16,y+22,32,60,2,INK,MIZU)+L(cx-10,y+34,cx+10,y+34,2.4)+L(cx-10,y+48,cx+10,y+48,2.4)+L(cx-10,y+62,cx+4,y+62,2.4)
    b+=step(1,'申告書を作る','国税庁の作成コーナーで入力','1月4日 8時30分ごろ公開予定')
    # 3 送信
    y=yb[2];b+=R(cx-32,y+28,64,48,4,INK,'#fff')+f'<path d="M{cx-32},{y+28} L{cx},{y+56} L{cx+32},{y+28}" fill="none" stroke="{INK}" stroke-width="3.4"/>'
    b+=step(2,'提出する','還付だけの申告は1月から出せる','ふつうの期間は2月16日〜3月15日')
    # 4 入金
    y=yb[3]
    for j in range(4): b+=f'<ellipse cx="{cx}" cy="{y+76-j*14}" rx="32" ry="12" fill="{AKA if j==3 else "#fff"}" stroke="{RED}" stroke-width="3.2"/>'
    b+=step(3,'所得税が戻る','e-Taxなら3週間ほどで口座へ','住民税は6月からの分が安くなる',RED)
    return sheet(W,H,b,[(36,'図名','確定申告の順番'),(42,'年分','2026年（令和8年）分'),(22,'出典','国税庁')])
def eye():
    W,H=1200,630;b=T(54,140,'医療費控除',104,w=700)+T(56,222,'いくら戻る？　2026年分',50)
    b+=T(56,330,'10万円の線を',50,w=700)+T(56,398,'越えた分が控除になる',50,w=700)+T(56,470,'所得200万円未満は「所得の5%」',34)
    base=478;x=690;w=330;k=17.6
    b+=R(x,base-10*k,w-50,10*k,0,fill=MIZU)+R(x,base-19*k,w,9*k,0,fill=AKA)
    b+=f'<path d="M{x+w},{base-19*k} q74,6 82,96 l0,{19*k-98} l-34,0 l0,{-(19*k-118)} q-8,-50 -48,-56 Z" fill="{AKA}"/>'
    b+=L(x,base-19*k,x+w,base-19*k,6,RED)+L(x,base-10*k,x+w-50,base-10*k,3,THIN,'14 9')
    b+=R(x+w-50,base-10*k,50,10*k,6,INK,'url(#h)')+L(x,base-19*k-34,x,base,8)+L(x-20,base,W-30,base,7)
    b+=T(x+140,base-19*k/1.36+10,'控除',62,'middle',700,RED)+T(x+140,base-66,'10万円',56,'middle',700)
    return sheet(W,H,b,[(44,'図名','医療費控除のしくみ'),(52,'条件','家族の分も合わせて計算')],hatch('h',45,14,INK,2),big=True)
def sq():
    b=f'<defs>{hatch("h",45,12,INK,2)}</defs>'+R(5,5,470,470,6,INK,'#fff')
    b+=T(240,100,'医療費控除',82,'middle',700)+T(240,164,'10万円を越えた分',48,'middle',700)
    base=440;k=12.6;x=60;w=300
    b+=R(x,base-10*k,w-44,10*k,0,fill=MIZU)+R(x,base-19*k,w,9*k,0,fill=AKA)
    b+=f'<path d="M{x+w},{base-19*k} q54,6 62,76 l0,{19*k-78} l-28,0 l0,{-(19*k-94)} q-6,-40 -34,-44 Z" fill="{AKA}"/>'
    b+=L(x,base-19*k,x+w,base-19*k,5,RED)+R(x+w-44,base-10*k,44,10*k,5,INK,'url(#h)')+L(x,base-19*k-20,x,base,6)+L(34,base,446,base,6)
    b+=T(x+126,base-14*k+20,'控除',60,'middle',700,RED)+T(x+126,base-46,'10万円',52,'middle',700)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('iryohi-kojo-yarikata',{'seki':(seki(),2),'kazoku':(tsugi(),2),'tejun':(junokuri(),2),'eye':(eye(),1),'sq':(sq(),1)})
