"""はんだこて FX-600 のレビューの図。実行：python3 scripts/zumen/figs/hakko-fx600.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
JU='#e6e9ed'; SHIN='#f3dfb4'; AKA='#fbd9cf'
def insert(x,y,k,D=4.6,Ln=5.7,cut=True):
    """インサートの断面（x=中心 y=上端 k=1mmの長さ）。外径4.6・長さ5.7・M3の穴"""
    w=D*k;h=Ln*k;r=1.5*k;n=.14*k;b=''
    for s in(-1,1):
        p=[(s*r,y),(s*w/2,y)]
        p+=[(s*w/2,y+h*.40),(s*(w/2-2.2*n),y+h*.43),(s*(w/2-2.2*n),y+h*.57),(s*w/2,y+h*.60),(s*w/2,y+h),(s*r,y+h)]
        q=' '.join(f'{x+a:.1f},{c:.1f}' for a,c in p)
        b+=f'<polygon points="{q}" fill="{SHIN}" stroke="{INK}" stroke-width="3.6" stroke-linejoin="round"/>'
        for i in range(5):
            for y0 in(0,.60): yy=y+h*(y0+.04+i*.076); b+=L(x+s*(w/2-1.6*n),yy+h*.03,x+s*(w/2-2),yy,1.8)
    m=int(h/(.5*k))
    for i in range(m): yy=y+(i+.5)*.5*k; b+=L(x-r,yy,x+r,yy,1,THIN)
    return b
def block(x1,x2,y1,y2,cx,hw,dep,pid='h'):
    """下穴のあいた樹脂の断面"""
    d=f'M{x1},{y1} H{cx-hw} V{y1+dep} H{cx+hw} V{y1} H{x2} V{y2} H{x1} Z'
    return f'<path d="{d}" fill="{JU}"/><path d="{d}" fill="url(#{pid})" stroke="{INK}" stroke-width="4.4"/>'
def danmen():
    W,H,k=720,770,40;b=T(24,46,'下穴4.1mmで、空回りしなかった',28,w=700)
    top=400;dep=6.7*k;bot=top+dep+14;c1,c2=196,532;hw=2.05*k;iy=150;r=c2+2.3*k
    # 入れる前
    b+=block(40,340,top,bot,c1,hw,dep)+insert(c1,iy,k)
    b+=hdim(c1-2.3*k,c1+2.3*k,122,'外径4.6',iy,INK,26,-10,700)
    b+=hdim(c1-hw,c1+hw,top+110,'下穴4.1',None,RED,30,-12,700)
    b+=vdim(iy,iy+5.7*k,c1-2.3*k-26,'長さ5.7',c1-2.3*k)
    b+=vdim(top,top+dep,c1+hw+44,'深さ6.7目安',c1+hw)
    b+=T(c1+2.3*k+16,iy+34,'入れる前',26,w=700)
    # 入れた後
    b+=block(376,688,top,bot,c2,hw,dep)+R(c2-2.3*k,top,4.6*k,5.7*k,0,fill='#fff')
    for q in(c2-2.3*k,r-.32*k): b+=R(q,top,.32*k,5.7*k,0,fill=AKA)
    b+=insert(c2,top,k)
    b+=T(c2,240,'入れた後',26,'middle',700)
    b+=T(c2,300,'溶けた樹脂が、みぞに',26,'middle',700,RED)+T(c2,335,'食い込んで固まる',26,'middle',700,RED)
    b+=L(664,346,r-5,top+2.85*k,2.6,RED)+f'<circle cx="{r-5}" cy="{top+2.85*k}" r="6.5" fill="{RED}"/>'
    b+=L(c2,top-18,c2,bot,1.4,THIN,'18 5 4 5')
    return sheet(W,H,b,[(35,'図名','ねじ穴の断面'),(20,'単位','mm'),(45,'条件','M3・PETG・A1 mini')],hatch('h',45,13,'#aab2bc',1.3))
def ondo():
    W,H=720,440;b=T(24,46,'250℃は、200と270の目盛りの間',28,w=700)
    x=lambda t:60+(t-200)*2.0; y=260
    b+=R(x(200),y-46,600,46,4,INK,JU)
    for t in range(210,500,10): m=t%50==0; b+=L(x(t),y,x(t),y-(26 if m else 13),2.4 if m else 1.4)
    b+=f'<polygon points="{x(250)},{y-2} {x(250)-15},{y-50} {x(250)+15},{y-50}" fill="{RED}"/>'
    for t in(200,270,320,370,420,500): b+=L(x(t),y,x(t),y+20,3.4)+T(x(t),y+50,str(t),27,'middle',700)
    b+=T(x(200)-20,y+86,'下の数字がダイヤルの目盛り（℃）',23)
    b+=L(x(250),y-52,x(250),158,2.6,RED)+T(x(250)-46,112,'私の設定 250℃',34,w=700,c=RED)+T(x(250)-46,146,'PETGの試験片に埋め込んだとき',24,c=RED,bg='#fff')
    return sheet(W,H,b,[(42,'図名','FX-600の設定温度'),(58,'目盛りの出典','白光（パッケージ）')])
def tejun():
    W,H=720,840;b=T(24,46,'温める → のせる → 沈める → 冷ます',28,w=700);cw,ch=344,336
    cell=[(16,68),(360,68),(16,68+ch),(360,68+ch)]
    tx=[('こてを温める','LEDが点滅したら設定温度'),('下穴にのせる','まっすぐ立っているか見る'),('こてを当てて沈める','力まかせに押さない'),('面がそろったら冷ます','冷えてからねじを入れる')]
    for i,((x,y),(t,s)) in enumerate(zip(cell,tx)):
        b+=R(x,y,cw,ch,2.4)
        b+=balloon(x+34,y+34,i+1)+T(x+66,y+44,t,27,w=700)+T(x+18,y+ch-18,s,24)
    g=196;k=15
    def base(x,y): cx=x+cw/2+0;return cx,y+g
    def kote(cx,ty,hot=False):
        o=f'<polygon points="{cx-7},{ty+26} {cx+7},{ty+26} {cx+7},{ty} {cx+20},{ty} {cx+20},{ty-34} {cx-20},{ty-34} {cx-20},{ty} {cx-7},{ty}" fill="{SHIN}" stroke="{INK}" stroke-width="3.4"/>'
        return o+R(cx-15,ty-86,30,52,3.4,INK,'#fff')
    # 1 こて全体
    x,y=cell[0];cx=x+cw/2-34;cy=y+170
    b+=f'<g transform="translate({cx-94},{cy}) rotate(0)"><rect x="70" y="-15" width="52" height="30" fill="#fff" stroke="{INK}" stroke-width="3.4"/><rect x="28" y="-20" width="42" height="40" fill="{SHIN}" stroke="{INK}" stroke-width="3.4"/><rect x="4" y="-7" width="24" height="14" fill="{SHIN}" stroke="{INK}" stroke-width="3.4"/><path d="M122,-34 h16 q12,12 30,12 h92 v44 h-92 q-18,0 -30,12 h-16 z" fill="#fff" stroke="{INK}" stroke-width="3.8"/><circle cx="200" cy="0" r="14" fill="{JU}" stroke="{INK}" stroke-width="3"/><circle cx="164" cy="0" r="6" fill="{RED}"/><path d="M260,0 h26" stroke="{INK}" stroke-width="5"/></g>'
    lx=cx-94+164
    for a in(-120,-90,-60): r=math.radians(a); b+=L(lx+12*math.cos(r),cy+12*math.sin(r),lx+22*math.cos(r),cy+22*math.sin(r),2.6,RED)
    b+=L(lx,cy-28,lx,cy-52,2,RED)+T(lx,cy-60,'LED',25,'middle',700,RED)
    b+=T(cx-94+200,cy+62,'ダイヤル',23,'middle')
    # 2〜4 断面
    def sec(i,sink):
        x,y=cell[i];cx=x+cw/2;tp=y+206
        o=block(x+46,x+cw-46,tp,tp+86,cx,2.0*k,5.0*k,'h2')
        o+=insert(cx,tp-5.0*k*(1-sink),k,4.6,4.6) if sink<1 else insert(cx,tp,k,4.6,4.6)
        return o,cx,tp
    o,cx,tp=sec(1,0);b+=o
    o,cx,tp=sec(2,0.62);ty=tp-5*k*.38;b+=o+kote(cx,ty)+L(cx+58,ty-70,cx+58,ty-14,3,RED)+arrow(cx+58,ty-6,90,RED,20,8)+T(cx+72,ty-34,'ゆっくり',24,w=700,c=RED)
    o,cx,tp=sec(3,1);b+=o+L(cx-126,tp,cx+126,tp,3,RED)+T(cx,tp-18,'面がそろう',25,'middle',700,RED)
    return sheet(W,H,b,[(38,'図名','埋め込みの手順'),(62,'出典','白光・QIDIの説明をもとに作図')],hatch('h2',45,11,'#aab2bc',1.2))
if __name__=='__main__':
    save('hakko-fx600',{'danmen':(danmen(),2),'ondo':(ondo(),2),'tejun':(tejun(),2)})
