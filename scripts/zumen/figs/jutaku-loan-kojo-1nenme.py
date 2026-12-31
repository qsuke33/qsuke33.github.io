"""住宅ローン控除1年目の図。実行：python3 scripts/zumen/figs/jutaku-loan-kojo-1nenme.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
MIZU='#dfe3e8'; AKA='#fbd9cf'
def ie(x,g,w,sw=4,hid='h'):
    """家の立面図。x=左の壁 g=地面の高さ w=家の幅。基礎は地面の下に描く"""
    u=w/10;h=u*5;b=''
    b+=R(x,g-h,w,h,sw,INK,'#fff')
    b+=f'<path d="M{x-u},{g-h} L{x+w/2},{g-h-u*3.6} L{x+w+u},{g-h} Z" fill="#fff" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
    b+=R(x,g-h,u*.6,h,sw*.6,INK,f'url(#{hid})')+R(x+w-u*.6,g-h,u*.6,h,sw*.6,INK,f'url(#{hid})')
    b+=R(x+u*4.1,g-u*3.4,u*1.8,u*3.4,sw*.75)+f'<circle cx="{x+u*5.5}" cy="{g-u*1.7}" r="{u*.12}" fill="{INK}"/>'
    for wx in(1.5,6.7): b+=R(x+u*wx,g-u*3.6,u*1.8,u*1.7,sw*.75)+L(x+u*(wx+.9),g-u*3.6,x+u*(wx+.9),g-u*1.9,sw*.5)
    return b
# 1 家の立面図に部品番号：どの書類が、家のどこを証明するか
def shorui():
    W=720;H=944;g=360;x=190;w=340;u=w/10;b=''
    b+=T(24,46,'書類は、家のこの部分を証明するもの',28,w=700)
    b+=R(60,g,W-120,96,0,fill='url(#t)')+L(40,g,W-40,g,5)
    b+=R(x-14,g+3,w+28,46,3.4,INK,AKA)+T(x+w/2,g+36,'ローン',28,'middle',700,bg=AKA)
    b+=ie(x,g,w)
    b+=T(x+w/2,g-u*5-24,'契約した値段',24,'middle')
    b+=hdim(x,x+w,g+82,'',ext=g+49)+T(x+w/2,g+91,'床面積',25,'middle',700,bg='#fff')
    b+=balloon(96,g+30,1,x-6,g+28)+balloon(640,g+72,2,x+w-30,g+82)+balloon(92,150,3,x+w/2-92,g-u*5-32)
    b+=balloon(640,212,4,x+w-10,g-u*3.4)+balloon(96,272,5,130,g+6)
    y=496;rh=64
    b+=R(24,y,W-48,44,2.4,INK,MIZU)+T(108,y+31,'書類',24,w=700)+T(452,y+31,'わかること',24,w=700)
    rows=[('年末残高等証明書','ローンの残り'),('家の登記事項証明書','床面積'),('工事や売買の契約書','家の値段'),('省エネなどの証明書','家の性能'),('土地の登記と契約書','土地も買った人だけ')]
    for i,(p,q) in enumerate(rows):
        yy=y+44+i*(rh-4);b+=R(24,yy,W-48,rh-4,1.8)
        b+=balloon(62,yy+30,i+1,r=21)+T(108,yy+39,p,27,w=700)+T(452,yy+39,q,26)
    b+=L(92,y,92,y+44+5*(rh-4),1.8)+L(436,y,436,y+44+5*(rh-4),1.8)
    return sheet(W,H,b,[(34,'図名','書類と家の対応'),(40,'条件','家を買った・建てた人'),(26,'出典','国税庁')],hatch('h',45,8)+hatch('t',-45,15,'#b9bfc7',1.2))
# 2 配管図：残高の知らせが通る道は2つ
def haikan():
    W=720;H=730;b='';bw=150;bh=84
    b+=T(24,46,'ローンの残高は、2つの道のどちらかで届く',28,w=700)
    def box(x,y,s,c=INK,f='#fff'): return R(x,y,bw,bh,4.4,c,f)+T(x+bw/2,y+53,s,31,'middle',700,c)
    def pipe(x1,x2,y,c=INK,f=MIZU):
        o=R(x1,y-13,x2-x1,26,3,c,f)
        for x in(x1,x2-9): o+=R(x,y-20,9,40,2.6,c,'#fff')
        return o+arrow((x1+x2)/2+11,y,0,c,24,9)
    xs=(30,285,540)
    y=136
    b+=T(30,y-24,'A 銀行から残高証明書が届く人',27,w=700)
    for x,s in zip(xs,('銀行','あなた','税務署')): b+=box(x,y,s)
    b+=pipe(180,285,y+42)+pipe(435,540,y+42)
    b+=T(232,y+122,'紙やWebの証明書',24,'middle')+T(487,y+122,'申告書に付けて出す',24,'middle')
    b+=T(30,y+168,'1月から申告できる',29,w=700)
    b+=L(24,336,W-24,336,1.8,THIN,'18 6 4 6')
    y=424
    b+=T(30,y-36,'B 証明書が届かない人（新しい方式）',27,w=700)
    for x,s in zip(xs,('銀行','税務署','あなた')): b+=box(x,y,s)
    b+=pipe(180,285,y+42)+pipe(435,540,y+42,RED,AKA)
    vx=487; b+=f'<path d="M{vx-24},{y+22} L{vx+24},{y+62} L{vx+24},{y+22} L{vx-24},{y+62} Z" fill="#fff" stroke="{RED}" stroke-width="3.6" stroke-linejoin="round"/>'+L(vx,y+42,vx,y+2,3.6,RED)+L(vx-20,y+2,vx+20,y+2,6,RED)
    b+=T(232,y+122,'残高のデータ',24,'middle')+T(487,y+122,'弁を開ける＝事前準備',25,'middle',700,RED)
    b+=T(30,y+172,'マイナアプリで事前準備をすると、',26)+T(30,y+210,'データが2月中旬に届く',29,w=700,c=RED)
    return sheet(W,H,b,[(36,'図名','残高の知らせの道'),(38,'年分','2026年（令和8年）分'),(26,'出典','国税庁')])
# 3 升：払った税金の分までしか入らない（1万円=k）
def masu():
    W=720;H=704;k=17;base=560;b='';w=150
    b+=T(24,46,'14万円の控除も、払った税金の分しか引けない',28,w=700)
    d=[(76,400,5.65,5.65,'11.3'),(300,500,8.92,8.92,'17.8'),(524,600,14.62,9.75,'24.4')]
    ly=base-14*k
    for x,s,a,j,t in d:
        top=base-(a+j)*k;fill=min(a,14);fj=min(j,14-fill)
        b+=R(x,base-fill*k,w,fill*k,0,fill=AKA)
        if fj>0: b+=R(x,base-(fill+fj)*k,w,fj*k,0,fill='url(#j)')
        b+=L(x,base-a*k,x+w,base-a*k,2.4,INK,'10 6')
        b+=f'<path d="M{x},{top} V{base} H{x+w} V{top}" fill="none" stroke="{INK}" stroke-width="6"/>'
        b+=T(x+w/2,base-a*k/2+(-2 if a>7 else 4),'所得税',25,'middle',700,bg=AKA)+T(x+w/2,base-a*k/2+(28 if a>7 else 33),f'{a:.1f}万',25,'middle',bg=AKA)
        jy=base-a*k-j*k/2+(34 if s==500 else 0)  # 控除の線と重ならない高さ
        b+=T(x+w/2,jy-2,'住民税',25,'middle',700,bg='#fff')+T(x+w/2,jy+27,f'{"9.8" if j==9.75 else f"{j:.1f}"}万',25,'middle',bg='#fff')
        b+=T(x+w/2,base+40,f'年収{s}万円',27,'middle',700)
        if s!=400: b+=T(x+w/2,top-16,f'計{t}万円',26,'middle')
    b+=L(24,ly,W-20,ly,3.4,RED,'14 7')
    x=76;top=base-11.3*k
    b+=T(24,ly-58,'控除',26,w=700,c=RED)+T(24,ly-20,'14万円',32,w=700,c=RED)
    b+=R(x+3,ly,w-6,top-ly-3,0,fill='#fff')+T(x+w/2,(ly+top)/2+9,'2.7万円余る',24,'middle',700,RED)
    return sheet(W,H,b,[(32,'図名','引ける税金の量'),(46,'条件','独身か共働き・賞与なし'),(22,'年分','2026年')],hatch('j',45,11,RED,2))
def eye():
    W,H=1200,630;g=430;b=T(50,138,'住宅ローン控除',92,w=700)+T(54,236,'1年目は確定申告',68,w=700,c=RED)
    b+=T(54,330,'必要な書類・いつから・',46)+T(54,394,'いくら戻るか',46)+T(54,466,'2026年に住み始めた人へ',38)
    x=790;w=300
    b+=R(720,g,W-740,78,0,fill='url(#t)')+L(716,g,W-20,g,7)+R(x-12,g+4,w+24,54,5,INK,AKA)+T(x+w/2,g+44,'ローン',40,'middle',700,bg=AKA)
    b+=ie(x,g,w,6)
    for n,a in((3,(860,92,x+w/2-34,g-222)),(4,(1144,206,x+w-10,g-90)),(1,(752,g-66,x-2,g+26))): b+=balloon(a[0],a[1],n,a[2],a[3],32)
    return sheet(W,H,b,[(44,'図名','1年目の申告の書類'),(40,'年分','2026年（令和8年）'),(22,'出典','国税庁')],hatch('h',45,10,INK,2)+hatch('t',-45,18,'#b9bfc7',2),big=True)
def sq():
    b=f'<defs>{hatch("h",45,10,INK,2)}{hatch("t",-45,16,"#b9bfc7",2)}</defs>'+R(5,5,470,470,6,INK,'#fff')
    b+=T(240,82,'住宅ローン控除',60,'middle',700)+T(240,150,'1年目の申告',56,'middle',700,RED)
    g=394;x=110;w=260
    b+=R(30,g,420,60,0,fill='url(#t)')+L(26,g,454,g,6)+R(x-10,g+4,w+20,50,5,INK,AKA)+T(240,g+42,'ローン',38,'middle',700,bg=AKA)+ie(x,g,w,5.5)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('jutaku-loan-kojo-1nenme',{'shorui':(shorui(),2),'haikan':(haikan(),2),'masu':(masu(),2),'eye':(eye(),1),'sq':(sq(),1)})
