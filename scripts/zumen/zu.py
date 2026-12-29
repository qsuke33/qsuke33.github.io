"""記事の図を「図面」の絵柄で描く部品（オーナー 2026-12-28「断然Aの方向で」）。
製図の約束ごと（外形線・寸法線・引出線・部品番号・ハッチング・破断線・詳細図・表題欄）でお金を説明する。
使い方と描き方の種類は README.md。1記事分の図は figs/<slug>.py に書く。
"""
import base64,math,os,subprocess,sys,tempfile,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); FD=os.path.join(ROOT,'scripts','.fonts')
G='https://raw.githubusercontent.com/google/fonts/main/ofl/'
FILES={'BIZUDGothic-Regular.ttf':G+'bizudgothic/BIZUDGothic-Regular.ttf','BIZUDGothic-Bold.ttf':G+'bizudgothic/BIZUDGothic-Bold.ttf','MPLUS1Code.ttf':G+'mplus1code/MPLUS1Code%5Bwght%5D.ttf'}
INK='#16181c'; RED='#d8371c'; THIN='#5b6470'
FONTS=f"""@font-face{{font-family:Z;src:url(file://{FD}/BIZUDGothic-Regular.ttf);font-weight:400}}@font-face{{font-family:Z;src:url(file://{FD}/BIZUDGothic-Bold.ttf);font-weight:700}}
@font-face{{font-family:N;src:url(file://{FD}/MPLUS1Code.ttf);font-weight:100 700}}"""
def T(x,y,s,sz=26,a='start',w=400,c=INK,f='Z',ls=0,bg=None):
    t=f'<text x="{x}" y="{y}" font-family="{f}" font-size="{sz}" font-weight="{w}" text-anchor="{a}" fill="{c}" letter-spacing="{ls}"'
    if bg: t+=f' stroke="{bg}" stroke-width="9" stroke-linejoin="round" paint-order="stroke"'
    return t+f'>{s}</text>'
def L(x1,y1,x2,y2,w=1.6,c=INK,d=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
def R(x,y,w,h,sw=3,c=INK,fill='none',extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke="{c}" stroke-width="{sw}" fill="{fill}" {extra}/>'
def arrow(x,y,ang,c=INK,l=17,h=5):
    p=[(0,0),(-l,-h),(-l,h)];r=math.radians(ang)
    q=' '.join(f'{x+a*math.cos(r)-b*math.sin(r):.1f},{y+a*math.sin(r)+b*math.cos(r):.1f}' for a,b in p)
    return f'<polygon points="{q}" fill="{c}"/>'
def hdim(x1,x2,y,s,ext=None,c=INK,sz=26,dy=-9,w=400):
    o=''
    if ext is not None:
        for x in(x1,x2):
            e=6 if ext<y else -6
            o+=L(x,ext+e,x,y+e,1.4,c)
    if abs(x2-x1)>50: o+=L(x1,y,x2,y,1.4,c)+arrow(x1,y,180,c)+arrow(x2,y,0,c)
    else: o+=L(x1-30,y,x2+30,y,1.4,c)+arrow(x1,y,0,c)+arrow(x2,y,180,c)
    return o+(T((x1+x2)/2,y+dy,s,sz,'middle',w,c) if s else '')
def vdim(y1,y2,x,s,ext=None,c=INK,sz=26,w=400,rot=True):
    o=''
    if ext is not None:
        for y in(y1,y2):
            e=6 if ext<x else -6
            o+=L(ext+e,y,x+e,y,1.4,c)
    if y2-y1>44: o+=L(x,y1,x,y2,1.4,c)+arrow(x,y1,270,c)+arrow(x,y2,90,c)
    else: o+=L(x,y1-28,x,y2+28,1.4,c)+arrow(x,y1,90,c)+arrow(x,y2,270,c)
    ym=(y1+y2)/2
    if rot: o+=f'<g transform="translate({x-9},{ym}) rotate(-90)">'+T(0,0,s,sz,'middle',w,c)+'</g>'
    else: o+=T(x+12,ym+9,s,sz,'start',w,c)
    return o
def balloon(x,y,n,tx=None,ty=None,r=23,c=RED):
    o=''
    if tx is not None:
        d=math.hypot(tx-x,ty-y);o+=L(x+(tx-x)*r/d,y+(ty-y)*r/d,tx,ty,2.4,c)+f'<circle cx="{tx}" cy="{ty}" r="5.5" fill="{c}"/>'
    return o+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{c}" stroke-width="3"/>'+T(x,y+10.5,n,30,'middle',700,c)
def hatch(id,ang,gap,c=INK,w=1.3): return f'<pattern id="{id}" width="{gap}" height="{gap}" patternUnits="userSpaceOnUse" patternTransform="rotate({ang})"><line x1="0" y1="0" x2="0" y2="{gap}" stroke="{c}" stroke-width="{w}"/></pattern>'
def tw(s,sz): return sum(1 if ord(c)>0x2fff or c in '〜→％・（）「」' else .5 for c in s)*sz  # おおよその文字幅
def sheet(w,h,body,cells,defs='',big=False):
    """枠と表題欄（図名・条件・出典など）。cells=[(幅の割合, 見出し, 本文)]。big はサムネ用の大きい文字"""
    th,a1,a2,y1,y2=(118,28,38,40,92) if big else (80,21,26,27,60)
    o=R(4,4,w-8,h-8,3.4,INK,'#fff'); y=h-4-th; o+=L(4,y,w-4,y,2.4); x=4; tot=sum(c[0] for c in cells)
    for i,(k,a,b) in enumerate(cells):
        cw=(w-8)*k/tot
        if tw(b,a2)+16>cw: print(f'※表題欄からはみ出す：{b}（文字 {tw(b,a2):.0f}＋16 > 枠 {cw:.0f}）')
        if i:o+=L(x,y,x,h-4,1.6)
        o+=T(x+12,y+y1,a,a1,c=THIN)+T(x+12,y+y2,b,a2,w=700 if i==0 else 400); x+=cw
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{o}{body}</svg>'
def img64(p): return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def page(svg): return f'<!doctype html><meta charset="utf-8"><style>{FONTS}body{{margin:0}}svg{{display:block}}</style>{svg}'

def save(slug,figs):
    """figs={名前: (svg, 倍率)} を assets/images/zu/<slug>/<名前>.png に書き出す（本文の図は横720で描き倍率2、eye は1200x630・sq は480x480で倍率1）"""
    from PIL import Image
    os.makedirs(FD,exist_ok=True)
    for f,u in FILES.items():
        if not os.path.exists(os.path.join(FD,f)): urllib.request.urlretrieve(u,os.path.join(FD,f))
    out=os.path.join(ROOT,'assets','images','zu',slug); os.makedirs(out,exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        a=[]
        for n,(svg,k) in figs.items():
            h=os.path.join(t,n+'.html'); open(h,'w',encoding='utf-8').write(page(svg)); a+=[h,os.path.join(out,n+'.png'),str(k)]
        subprocess.run(['node',os.path.join(HERE,'render.mjs')]+a,check=True)
    for n in figs:
        p=os.path.join(out,n+'.png'); im=Image.open(p).convert('RGB').quantize(96,dither=Image.Dither.NONE); im.save(p,optimize=True); print(p[len(ROOT)+1:],im.size,os.path.getsize(p)//1024,'KB')
