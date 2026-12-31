"""iDeCoの上限引き上げの図。実行：python3 scripts/zumen/figs/ideco-jogen-hikiage.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
# 1 伸縮する筒：太い筒＝前の上限、のびた筒＝新しい上限（1万円=k）
def tsutsu(x,y,a,n,k,h=58):
    b=''
    if n>a: b+=R(x+a*k-10,y+9,(n-a)*k+10,h-18,4,RED,AKA)+L(x+n*k-12,y+9,x+n*k-12,y+h-9,2,RED)
    b+=R(x,y,a*k,h,4.4,INK,HAI)
    if n>a: b+=R(x+a*k-14,y-6,14,h+12,3.4,INK,'#fff')
    return b
def shinshuku():
    W=720;H=676;k=76;x=36;b=T(24,46,'月の上限は、ここまでのびた',28,w=700)
    rows=[('会社員（企業年金なし）',2.3,6.2,'2.3万','6.2万'),('自営業・フリーランス',6.8,7.5,'6.8万','7.5万'),('専業主婦（夫）',2.3,2.3,'2.3万','')]
    for i,(n,a,m,s,t) in enumerate(rows):
        y=104+i*122
        b+=T(x,y-14,n,26,w=700)+tsutsu(x,y,a,m,k)+T(x+a*k/2,y+40,s,30,'middle',700)
        if t: b+=T(x+m*k+12,y+41,t+('円' if m<7 else ''),32 if m<7 else 28,w=700,c=RED)
        else: b+=T(x+a*k+16,y+40,'変わらない',26)
    y=104+3*122+4
    b+=T(x,y-14,'会社員・公務員（企業年金あり）',26,w=700)
    b+=R(x,y,2.6*k,58,4.4,INK,'url(#h)')+T(x+1.3*k,y+39,'会社の掛金',25,'middle',700,bg='#fff')
    b+=R(x+2.6*k,y+6,3.6*k,46,4,RED,AKA)+T(x+4.4*k,y+38,'iDeCoで出せる残り',26,'middle',700,RED)
    b+=hdim(x,x+6.2*k,y+82,'',ext=y+58)+T(x+6.2*k+12,y+90,'合わせて6.2万円',23,w=700)
    return sheet(W,H,b,[(27,'図名','iDeCoの上限'),(50,'条件','2027年1月の引き落としから'),(26,'出典','厚生労働省')],hatch('h',45,10))
# 2 端材：掛金の板から、税金で戻る分を切り取る（1万円=k）
def ita():
    W=720;H=560;k=8.7;x=36;b=T(24,46,'1年の掛金のうち、2割の分だけ税金が減る',27,w=700)
    for i,(t,m,r,c) in enumerate((('月2.3万円','27.6','5.5',INK),('月6.2万円','74.4','14.9',RED))):
        y=112+i*182;w=float(m)*k;h=92;z=w*.2
        b+=T(x,y-16,t,28,w=700,c=c)
        b+=R(x,y,w-z,h,0,fill=HAI)+R(x+w-z,y,z,h,0,fill='url(#a)')+R(x,y,w,h,4.4,INK)+L(x+w-z,y-12,x+w-z,y+h+12,3,RED,'12 7')
        b+=T(x+(w-z)/2,y+56,f'年{m}万円' if i else f'年{m}万',29,'middle',700)
        b+=(hdim(x+w-z,x+w,y+h+36,'',ext=y+h,c=RED)+T(x+w if i else x+w+40,y+h+(70 if i else 46),f'税金が約{r}万円減る',29,'end' if i else 'start',700,RED))
    return sheet(W,H,b,[(26,'図名','減る税金'),(54,'条件','所得税10%＋住民税10%の人'),(20,'作成','当サイト')],hatch('a',45,9,RED,1.6))
def eye():
    W,H=1200,630;b=T(54,140,'iDeCoの上限',104,w=700)+T(56,222,'企業年金のない会社員　2026年12月分から',44)
    k=156;x=70;y=264
    b+=R(x+2.3*k-14,y+14,3.9*k+14,82,6,RED,AKA)+R(x,y,2.3*k,110,6.5,INK,HAI)+R(x+2.3*k-22,y-10,22,130,5,INK,'#fff')
    b+=T(x+1.1*k,y+76,'月2.3万',60,'middle',700)+T(x+4.25*k,y+76,'＋3.9万',60,'middle',700,RED)+hdim(x,x+6.2*k,y+218,'',ext=y+110,c=RED)+T(x+3.1*k,y+206,'月6.2万円まで',84,'middle',700,RED)
    return sheet(W,H,b,[(40,'図名','のびた掛金の上限'),(56,'条件','自動では増えない・手続きが必要')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,108,'iDeCo上限',86,'middle',700)
    k=66;x=36
    b+=R(x+2.3*k-8,190,3.9*k+8,74,5.5,RED,AKA)+R(x,180,2.3*k,94,5.5,INK,HAI)+T(x+1.15*k,246,'2.3万',50,'middle',700)+T(x+4.25*k,246,'＋3.9万',50,'middle',700,RED)
    b+=hdim(x,x+6.2*k,312,'',ext=274,c=RED)+T(240,424,'月6.2万円',92,'middle',700,RED)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('ideco-jogen-hikiage',{'jogen':(shinshuku(),2),'zeikin':(ita(),2),'eye':(eye(),1),'sq':(sq(),1)})
