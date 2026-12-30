"""iDeCoの確定申告の図。実行：python3 scripts/zumen/figs/ideco-kakutei-shinkoku.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AO='#1f4fa3'; AKA='#fbd9cf'
# 1 詳細図：源泉徴収票の「社会保険料等の金額」が2段か1段か
def ran(x,y,w,uchi):
    """用紙の1つの欄（見本）"""
    b=R(x,y,w,190,4,INK,'#fff')+L(x,y+46,x+w,y+46,2)+T(x+w/2,y+32,'社会保険料等の金額',24,'middle')
    b+=T(x+12,y+72,'内',20)+T(x+w-34,y+72,'円',20)
    if uchi: b+=T(x+w-20,y+112,'276,000',38,'end',700,AO,'N')
    b+=T(x+w-20,y+168,'916,000' if uchi else '640,000',38,'end',700,AO,'N')
    return b
def dan():
    W=720;H=588;b=T(24,46,'源泉徴収票の、この欄だけ見る',28,w=700)
    # 左：全体の位置（かんたんな用紙の外形）
    b+=R(24,78,W-48,92,2.6,THIN,'#fff')+T(40,132,'源泉徴収票',26,c=THIN)
    xs=[196,322,448,574]
    for i,xx in enumerate(xs): b+=R(xx,96,112,56,3.6 if i==0 else 1.8,RED if i==0 else THIN,AKA if i==0 else '#fff')
    for xx,s in zip(xs,('社会保険','生命保険','地震保険','住宅')): b+=T(xx+56,132,s,22,'middle',700 if s=='社会保険' else 400,RED if s=='社会保険' else THIN)
    b+=f'<path d="M196,152 L36,216 M308,152 L684,216" stroke="{RED}" stroke-width="1.8" stroke-dasharray="8 6" fill="none"/>'
    b+=ran(36,222,304,True)+ran(380,222,304,False)
    b+=T(188,452,'2段：反映ずみ',29,'middle',700)+T(188,484,'上の段がiDeCoの掛金',23,'middle')
    b+=T(532,452,'1段：反映なし',29,'middle',700,RED)+T(532,484,'取り戻す手続きをする',23,'middle')
    b+=f'<rect x="52" y="300" width="272" height="44" rx="20" fill="none" stroke="{RED}" stroke-width="3.4"/><rect x="396" y="300" width="272" height="44" rx="20" fill="none" stroke="{RED}" stroke-width="3.4" stroke-dasharray="10 7"/>'
    return sheet(W,H,b,[(31,'図名','2段か、1段か'),(51,'条件','月2.3万円の例・数字は見本'),(18,'出典','国税庁')])
# 2 分岐器：会社でやり直すか、確定申告か（上から見た線路）
def rail(pts,g=15,c=INK,wd=4.4,ties=True):
    b='';lines=[[],[]]
    for i in range(len(pts)):
        x,y=pts[i]
        x1,y1=pts[max(i-1,0)];x2,y2=pts[min(i+1,len(pts)-1)]
        d=math.hypot(x2-x1,y2-y1);nx,ny=-(y2-y1)/d,(x2-x1)/d
        lines[0].append((x+nx*g,y+ny*g));lines[1].append((x-nx*g,y-ny*g))
        if ties and i%2==0: b+=L(x+nx*(g+12),y+ny*(g+12),x-nx*(g+12),y-ny*(g+12),6,'#b9c0c8')
    for l in lines: b+='<path d="M'+' L'.join(f'{a:.1f},{c_:.1f}' for a,c_ in l)+f'" fill="none" stroke="{c}" stroke-width="{wd}"/>'
    return b
def bunki():
    W=720;H=776;b=T(24,46,'1月末までなら会社、過ぎたら確定申告',28,w=700)
    n=40
    a=[(170,92+i*(596-92)/n) for i in range(n+1)]
    # 分岐：y=250 から右の列へ（S字）
    c=[]
    for i in range(23):
        t=i/22;c.append((170+280*(3*t*t-2*t**3),246+t*190))
    c+=[(450,436+i*12.6) for i in range(1,14)]
    b+=rail(a)+rail(c,c=RED)
    b+=T(212,112,'出し忘れに気づいた',28,w=700)+T(212,146,'源泉徴収票が1段だけ',24)
    b+=T(212,206,'会社に「やり直せるか」を聞く',27,w=700)
    b+=balloon(118,250,'1',152,250)+balloon(560,398,'2',452,430)
    b+=T(312,304,'断られた・1月31日を過ぎた',25,w=700,c=RED,bg='#fff')
    # 標識（ラベル）
    def fuda(x,y,w,l1,l2,l3,cc):
        o=R(x,y,w,112,3.4,cc,'#fff')
        return o+T(x+14,y+34,l1,26,w=700,c=cc)+T(x+14,y+67,l2,23)+T(x+14,y+97,l3,23)
    b+=fuda(24,430,306,'会社でやり直し','2027年1月末まで','会社が計算し直す',INK)
    b+=fuda(366,452,330,'自分で確定申告','2027年1月から5年間出せる','e-Taxなら3週間ほどで戻る',RED)
    b+=L(24,602,W-24,602,5)+L(24,612,W-24,612,2)
    b+=T(W/2,652,'どちらの道でも、受けられる控除は同じ',28,'middle',700)
    return sheet(W,H,b,[(33,'図名','取り戻す道は2本'),(45,'条件','会社員・2026年分'),(22,'出典','国税庁')])
# 3 ノギス：口の開きが5年
def nogisu():
    W=720;H=530;k=104;x0=70;b='';y=196
    x=lambda v:x0+(v-2023)*k   # 年の初め
    b+=T(24,46,'2022年分は、2027年12月31日まで出せる',28,w=700)
    b+=R(30,y,W-60,62,4,INK,'#fff')
    for i in range(0,6*12):
        xx=x0+i*k/12
        if xx>W-34: break
        b+=L(xx,y+62,xx,y+62-(30 if i%12==0 else 18 if i%6==0 else 10),2.4 if i%12==0 else 1.4)
    for v in range(2023,2029): 
        if v<2028: b+=T(x(v)+5,y+27,v,23)
    # 口（下向きの爪）
    b+=f'<path d="M{x(2023)},{y+62} v116 l-14,-16 l0,-46 l-26,0 l0,-54 Z" fill="#dfe3e8" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    xr=x(2028)
    b+=f'<path d="M{xr},{y+62} v116 l14,-16 l0,-46 l40,0 l0,-54 l0,-84 l-54,0 Z" fill="{AKA}" stroke="{RED}" stroke-width="4" stroke-linejoin="round" fill-opacity="0.9"/>'
    b+=hdim(x(2023),xr,y+138,'5年間',c=RED,sz=36,w=700,dy=-12)
    b+=L(x(2023),y-6,x(2023),y-46,2)+T(x(2023)-30,y-58,'翌年の1月1日から',25,w=700)
    b+=L(xr,y-26,xr,y-46,2,RED)+T(xr+54,y-58,'2027年12月31日まで',25,'end',700,RED)
    b+=T(W/2,y+216,'2023年分は2028年末、2024年分は2029年末…と1年ずつずれる',23,'middle')
    return sheet(W,H,b,[(33,'図名','さかのぼれる年数'),(44,'条件','まだ申告していない年'),(23,'出典','国税庁')])
def eye():
    W,H=1200,630;b=T(54,138,'iDeCoの確定申告',98,w=700)+T(56,214,'年末調整で出し忘れた会社員へ',46)
    b+=R(54,262,470,212,6,INK,'#fff')+L(54,316,524,316,3)+T(289,302,'社会保険料等の金額',36,'middle')
    b+=T(76,358,'内',30)+T(500,454,'640,000',66,'end',700,AO,'N')
    b+=f'<rect x="116" y="330" width="390" height="58" rx="28" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="16 11"/>'
    b+=L(506,358,592,330,3.4,RED)
    b+=T(604,344,'ここが空なら',50,w=700,c=RED)+T(604,404,'iDeCoは入っていない',50,w=700,c=RED)
    b+=T(604,466,'確定申告で取り戻せる',44,w=700)
    return sheet(W,H,b,[(44,'図名','源泉徴収票の見るところ'),(52,'条件','2026年分・数字は見本')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,104,'iDeCo',100,'middle',700)+T(240,176,'出し忘れたら',60,'middle',700)
    b+=R(44,206,392,154,5.5,INK,'#fff')+T(62,250,'内',34)+T(418,342,'640,000',66,'end',700,AO,'N')
    b+=f'<rect x="108" y="220" width="312" height="52" rx="25" fill="none" stroke="{RED}" stroke-width="5.5" stroke-dasharray="15 10"/>'+T(264,259,'空ならまだ',36,'middle',700,RED)
    b+=T(240,434,'確定申告で戻る',58,'middle',700,RED)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('ideco-kakutei-shinkoku',{'dan':(dan(),2),'bunki':(bunki(),2),'gonen':(nogisu(),2),'eye':(eye(),1),'sq':(sq(),1)})
