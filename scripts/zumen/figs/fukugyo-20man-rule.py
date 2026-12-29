"""副業の20万円ルールの図。実行：python3 scripts/zumen/figs/fukugyo-20man-rule.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
# 1 限界ゲージ：20万円のすき間を通るか（1万円=k）
def gauge():
    W=720;H=622;k=8.6;b='';base=420;g=20*k
    b+=T(24,46,'売上30万円の副業を、20万円のすき間に通す',26,w=700)
    for i,(kei,sho) in enumerate(((12,18),(5,25))):
        x=36+i*346;ok=sho<=20;c=INK if ok else RED;hs=30*k
        # 材料（売上30万）から経費を削る
        px=x;pw=104
        b+=R(px,base-hs,pw,kei*k,2.4,THIN,'url(#h)','stroke-dasharray="8 6"')
        b+=R(px,base-sho*k,pw,sho*k,0,fill='#dfe3e8' if ok else '#fbd9cf')+R(px,base-sho*k,pw,sho*k,4,c)
        ky=base-hs+kei*k/2
        b+=T(px+pw/2,ky+9,f'経費{kei}万',24,'middle',700,bg='#fff')
        b+=T(px+pw/2,base-sho*k/2-8,'所得',25,'middle',c=c)+T(px+pw/2,base-sho*k/2+26,f'{sho}万円',30,'middle',700,c)
        # ゲージ（コの字）
        gx=x+168;gw=118
        b+=f'<path d="M{gx},{base+22} V{base} H{gx+gw-34} V{base-g} H{gx} V{base-g-44} H{gx+gw} V{base+22} Z" fill="url(#g)" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        b+=L(gx-14,base-g,px+pw+6,base-g,1.6,THIN,'8 6')
        b+=L(px+pw+10,base-sho*k*.5,gx-12,base-sho*k*.5,3,c)+arrow(gx-6,base-sho*k*.5,0,c,20,8)
        b+=vdim(base-g,base,gx+28,'',c=INK)+T(gx+36,base-g/2-4,'20',28,w=700,bg='#fff')+T(gx+36,base-g/2+24,'万',24,w=700,bg='#fff')
        b+=T(x+148,base+62,'通る' if ok else '通らない',30,'middle',700,c)+T(x+148,base+98,'確定申告は'+('いらない' if ok else 'いる'),27,'middle',700,c)
    b+=L(24,base,W-20,base,1.4,THIN)
    b+=T(36,base-30*k-18,'売上30万円',25)+T(382,base-30*k-18,'売上30万円',25)
    b+=L(360,84,360,base+104,1.4,THIN,'26 6 6 6')
    return sheet(W,H,b,[(37,'図名','20万円の限界ゲージ'),(43,'条件','年末調整を受けた会社員'),(18,'出典','国税庁')],hatch('h',45,10,THIN,1.2)+hatch('g',-45,9))
# 2 配管図：所得税と住民税の行き先
def ben(x,y,s,op,c):
    f=c if op==0 else '#fff'
    b=f'<polygon points="{x-s},{y-s*.8} {x-s},{y+s*.8} {x+s},{y-s*.8} {x+s},{y+s*.8}" fill="{f}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
    return b+L(x,y,x,y-s*1.25,4,c)+L(x-s*.6,y-s*1.25,x+s*.6,y-s*1.25,6,c)
def pipe(pts,w=26,c=INK,fill='#fff'):
    d='M'+' L'.join(f'{x},{y}' for x,y in pts)
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{fill}" stroke-width="{w-8}" stroke-linejoin="round"/>'
def box(x,y,w,h,l1,l2='',c=INK,fill='#fff'):
    b=R(x,y,w,h,4,c,fill)
    return b+(T(x+w/2,y+h/2-6,l1,26,'middle',700,c)+T(x+w/2,y+h/2+25,l2,24,'middle',c=c) if l2 else T(x+w/2,y+h/2+10,l1,27,'middle',700,c))
def haikan():
    W=720;H=774;b=''
    def one(y,ttl,over):
        o=T(24,y,ttl,28,w=700)
        yt=y+76;yb=y+204
        o+=pipe([(200,yt),(400,yt)])+pipe([(120,yt+36),(120,yb),(400,yb)],fill='#fbd9cf' if not over else '#fff')
        o+=box(24,yt-40,192,80,'副業の所得')
        if over:
            o+=box(400,yt-40,296,80,'税務署','確定申告をする',RED,'#fbd9cf')+ben(300,yt,24,1,RED)
            o+=pipe([(548,yt+40),(548,yb-40)])+arrow(548,yb-42,90,INK,26,13)
            o+=box(400,yb-40,296,80,'市区町村','情報が自動で届く')+ben(300,yb,24,0,INK)+T(386,yb+50,'住民税の申告は不要',24,'end')
        else:
            o+=box(400,yt-40,296,80,'税務署','確定申告はいらない')+ben(300,yt,24,0,INK)
            o+=box(400,yb-40,296,80,'市区町村','住民税の申告をする',RED,'#fbd9cf')+ben(300,yb,24,1,RED)+T(386,yb+50,'ここを忘れやすい',24,'end',c=RED)
        return o
    b+=one(52,'所得が20万円以下（確定申告をしない人）',False)
    b+=L(4,330,W-4,330,1.6)
    b+=one(384,'所得が20万円を超える（確定申告をする人）',True)
    b+=T(24,H-104,'▶◀ 黒い弁＝閉じている（出さなくてよい）',23,c=THIN)
    return sheet(W,H,b,[(34,'図名','申告書の行き先'),(38,'対象','年末調整を受けた人'),(26,'出典','国税庁など')])
# 3 寸法の取り方：所得と売上
def sunpo():
    W=720;H=520;k=17.6;x0=96;y=196;h=104;b=''
    x=lambda v:x0+v*k
    b+=T(24,46,'同じ副業でも、測る場所がちがう',26,w=700)
    b+=R(x(0),y,18*k,h,0,fill='#dfe3e8')+R(x(18),y,12*k,h,0,fill='url(#h)')+R(x(0),y,30*k,h,4.4)+L(x(18),y,x(18),y+h,3.4)
    b+=T(x(9),y+62,'所得 18万円',30,'middle',700)+T(x(25.1),y+61,'経費12万円',26,'middle',700,bg='#fff')
    # 20万円の線
    b+=L(x(20),y-92,x(20),y+h+118,3,RED,'14 7')+T(x(20)+10,y-74,'20万円の線',26,w=700,c=RED,bg='#fff')
    b+=hdim(x(0),x(18),y-34,'',ext=y)+T(x(9),y-46,'確定申告がいるか：18万円',26,'middle',700,bg='#fff')
    b+=hdim(x(0),x(30),y+h+58,'',ext=y+h)+T(x(0)+4,y+h+46,'書類の保存がいるか：30万円',26,'start',700)
    b+=T(x(0)+4,y+h+94,'→ 2028年分から（改正案）',24)
    b+=T(x(0)+4,y-82,'→ いらない',24)+T(x(30),y+h+94,'→ いる',26,'end',700,RED)
    return sheet(W,H,b,[(30,'図名','所得か、売上か'),(37,'条件','売上30万・経費12万'),(29,'出典','国税庁・財務省')],hatch('h',45,12))
def eye():
    W,H=1200,630
    b=T(54,130,'副業の',72,w=700)+T(50,262,'20万円ルール',104,w=700)+T(56,346,'売上ではなく、所得で決まる',42)
    b+=T(56,440,'住民税の申告は別',50,w=700,c=RED)
    base=440;g=230;gx=900
    b+=f'<path d="M{gx-60},{base+42} V{base} H{gx+176} V{base-g} H{gx-60} V{base-g-84} H{gx+250} V{base+42} Z" fill="url(#g)" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    b+=R(730,base-g*.9,150,g*.9,0,fill='#dfe3e8')+R(730,base-g*.9,150,g*.9,6)+T(805,base-118,'所得',44,'middle',700)+T(805,base-62,'18万',54,'middle',700)
    b+=L(890,base-104,934,base-104,6)+arrow(958,base-104,0,INK,34,15)
    b+=vdim(base-g,base,976,'')+T(988,base-g/2+16,'20万',43,w=700,c=RED)
    return sheet(W,H,b,[(44,'図名','副業の20万円ルール'),(52,'条件','年末調整を受けている会社員')],hatch('g',-45,16,INK,2),big=True)
def sq():
    b=f'<defs>{hatch("g",-45,14,INK,2)}</defs>'+R(5,5,470,470,6,INK,'#fff')
    b+=T(240,96,'副業の',72,'middle',700)+T(240,186,'20万円ルール',74,'middle',700)
    base=430;g=128
    b+=f'<path d="M210,{base+22} V{base} H380 V{base-g} H210 V{base-g-50} H436 V{base+22} Z" fill="url(#g)" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    b+=R(44,base-g*.9,120,g*.9,0,fill='#dfe3e8')+R(44,base-g*.9,120,g*.9,5)+T(104,base-66,'所得',40,'middle',700)+T(104,base-20,'18万',46,'middle',700)
    b+=L(172,base-58,196,base-58,5)+arrow(214,base-58,0,INK,26,12)+T(300,base-46,'20万',54,'middle',700,RED)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('fukugyo-20man-rule',{'gauge':(gauge(),2),'haikan':(haikan(),2),'sunpo':(sunpo(),2),'eye':(eye(),1),'sq':(sq(),1)})
