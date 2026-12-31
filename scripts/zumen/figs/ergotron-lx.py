"""エルゴトロンLXモニターアームのレビューの図。実行：python3 scripts/zumen/figs/ergotron-lx.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
JU='#e6e9ed'; KI='#f0dcc0'; AKA='#fbd9cf'
def bar(x1,y1,x2,y2,w,fill='#fff',c=INK,sw=3.4,d=''):
    """太さ w の腕"""
    a=math.atan2(y2-y1,x2-x1);n=(-math.sin(a)*w/2,math.cos(a)*w/2)
    q=' '.join(f'{x:.1f},{y:.1f}' for x,y in((x1+n[0],y1+n[1]),(x2+n[0],y2+n[1]),(x2-n[0],y2-n[1]),(x1-n[0],y1-n[1])))
    return f'<polygon points="{q}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def ugoki():
    """側面図：腕が水平のとき奥行き64cm。先が上下33cm動く。1cm=7。腕の長さは一定（上げ下げすると奥行きは少し縮む）"""
    W,H,k=720,830,7.0; b=T(24,46,'高さは33cm、前へは64cmまで動く',28,w=700)
    px=100; desk=636; c=desk-24*k; ex=px+23*k; La=34*k; hd=7*k   # 柱の中心・天板の上面・腕の高さ・折れ点・腕の長さ・首の長さ
    b+=R(px-40,desk,616,30,3.4,INK,KI)+R(px-40,desk,616,30,0,fill='url(#ki)')
    b+=f'<path d="M{px-40},{desk} h-14 v92 h62 v-14 h-46 v-48" fill="{JU}" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'+R(px-8,desk+31,30,8,2.6,INK,JU)+R(px+3,desk+39,8,50,2.4,INK,'#fff')+R(px-10,desk+88,34,13,2.6,INK,INK)
    b+=R(px-42,desk-14,92,14,3.4,INK,'#fff')+R(px-10,c+10,20,desk-14-c-10,3.4,INK,'#fff')
    # 上と下の位置（想像線）
    dy=16.5*k; dx=math.sqrt(La**2-dy**2)
    for s in(-1,1):
        x,y=ex+dx,c+s*dy
        b+=bar(ex,c,x,y,24,'none',THIN,2.2,'9 6')+L(x,y,x+hd-8,y,2.2,THIN,'9 6')+f'<rect x="{x+hd-8}" y="{y-5*k}" width="8" height="{10*k}" fill="none" stroke="{THIN}" stroke-width="2.2" stroke-dasharray="9 6"/>'
    # 水平の位置
    vx=ex+La+hd
    b+=bar(px-14,c,ex+14,c,24)+bar(ex,c-4,ex+La,c-4,24)+f'<circle cx="{ex}" cy="{c-2}" r="15" fill="#fff" stroke="{INK}" stroke-width="3.4"/>'
    b+=R(ex+La-8,c-14,hd,24,3.4,INK,'#fff')+R(vx-8,c-5*k,8,10*k,2.6,INK,INK)+R(vx,c-15*k,16,30*k,3.8,INK,JU)
    # 寸法
    b+=hdim(px,vx,232,'最大64cm',None,INK,30,-12,700)+L(px,218,px,c-18,1.4)+L(vx,218,vx,c-15*k-6,1.4)
    e=ex+dx+hd; q=vx+86
    b+=L(e+6,c-dy,q+6,c-dy,1.4,RED)+L(e+6,c+dy,q+6,c+dy,1.4,RED)+vdim(c-dy,c+dy,q,'昇降33cm',None,RED,30,700)
    b+=T(px+16,102,'画面の傾き：上へ70°・下へ5°',26)+T(px+16,140,'画面の回転：縦向きにもできる',26)
    b+=T(px+62,desk-26,'台座がなく、机が空く',25,w=700,c=RED)
    return sheet(W,H,b,[(34,'図名','動く範囲'),(26,'単位','cm'),(56,'数字の出典','エルゴトロン LX 仕様書')],hatch('ki',45,12,'#c39a62',1.2))
def omosa():
    """ものさし：対応する重さ 3.2〜11.3kg と、同じモニターのスタンドあり・なし"""
    W,H=720,520; b=T(24,46,'重さは「スタンドを外した本体」で見る',28,w=700)
    x=lambda v:48+v*39; y=300
    b+=R(x(0),y-40,x(16)-x(0),40,3.4,INK,'#fff')+R(x(3.2),y-40,x(11.3)-x(3.2),40,0,fill=AKA)+R(x(0),y-40,x(16)-x(0),40,3.4)
    for v in range(17): m=v%2==0; b+=L(x(v),y,x(v),y-(24 if m else 13),2.4 if m else 1.4)+(T(x(v),y+32,str(v),24,'middle') if m else '')
    b+=T(x(16),y+62,'kg',24,'end')
    for v in(3.2,11.3): b+=L(x(v),y-40,x(v),y-150,3,RED)
    b+=L(x(3.2),y-140,x(11.3),y-140,1.6,RED)+arrow(x(3.2),y-140,180,RED)+arrow(x(11.3),y-140,0,RED)
    b+=T((x(3.2)+x(11.3))/2,y-156,'LXで支えられる 3.2〜11.3kg',29,'middle',700,RED,bg='#fff')
    for v,s1,s2,c,a in((9.2,'本体だけ 9.2kg','→ 範囲の中',INK,'end'),(14.1,'スタンド込み 14.1kg','→ この数字では見ない',THIN,'end')):
        b+=f'<polygon points="{x(v)},{y-42} {x(v)-13},{y-76} {x(v)+13},{y-76}" fill="{c}"/>'
    b+=T(x(9.2)-20,y-56,'本体だけ 9.2',25,'end',700)
    b+=T(x(14.1),y-88,'スタンド込み',24,'middle',400,THIN)+T(x(14.1)+18,y-54,'14.1',25,'start',700,THIN)
    b+=T(48,y+104,'例：LG 40U990A-W（同じモニターでも、これだけ違う）',24)
    return sheet(W,H,b,[(30,'図名','対応する重さ'),(70,'数字の出典','エルゴトロン・LGの仕様書')])
def kuranpu():
    """断面：天板の厚さで、クランプの下の金具の位置を選ぶ。1mm=2.0"""
    W,H,k=720,500,2.0; b=T(24,46,'天板の厚さで、下の金具の位置を選ぶ',28,w=700)
    cw=(W-32)/3; top=176
    for i,(t,s,jaw) in enumerate(((8,'10mm未満',30),(25,'12〜35mm',62),(50,'37〜60mm',118))):
        x=16+i*cw; hx=x+44
        b+=R(x,70,cw,326,2.2)+T(x+cw/2,112,s,29,'middle',700,INK)
        # 天板（右側は破断）
        b+=R(hx+12,top,cw-68,t*k,3.4,INK,KI)+R(hx+12,top,cw-68,t*k,0,fill='url(#ki)')
        # 台座・柱
        b+=R(hx+2,top-14,cw-76,14,3.2,INK,'#fff')+R(hx+74,top-46,22,32,3.2,INK,'#fff')
        # 背板（L形）とねじ穴
        b+=R(hx-8,top-14,12,196,3.2,INK,JU)
        for q in(30,62,118): b+=f'<circle cx="{hx-2}" cy="{top+q+12}" r="3.6" fill="{INK}"/>'
        # 下あご・締めねじ・当て板
        jy=top+jaw+4
        if i==2: jy=top+118+4
        b+=R(hx+4,jy,100,12,3.2,INK,JU)
        plate=top+t*k+2
        b+=R(hx+72,plate,10,jy+62-plate,2.4,INK,'#fff')+R(hx+44,plate,66,7,2.6,INK,JU)+R(hx+4,jy,100,12,3.2,INK,JU)+R(hx+54,jy+52,46,15,2.6,INK,INK)
        # 厚さの寸法
        dx=x+cw-18
        b+=L(hx+cw-54,top,dx+4,top,1.4,RED)+L(hx+cw-54,top+t*k,dx+4,top+t*k,1.4,RED)+vdim(top,top+t*k,dx-6,'',None,RED)
    return sheet(W,H,b,[(38,'図名','クランプの断面'),(62,'寸法の出典','エルゴトロン LX 組立説明書')],hatch('ki',45,12,'#c39a62',1.2))
if __name__=='__main__':
    save('ergotron-lx',{'ugoki':(ugoki(),2),'omosa':(omosa(),2),'kuranpu':(kuranpu(),2)})
