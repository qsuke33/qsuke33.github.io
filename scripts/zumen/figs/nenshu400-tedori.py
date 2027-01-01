"""年収400万円の手取りの図。実行：python3 scripts/zumen/figs/nenshu400-tedori.py（金額は assets/js/tax2026.js と同じ計算）"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
# 下の層から順に抜けていく（万円）
HIKU=[('厚生年金',36.6),('健康保険',20.3),('雇用保険',2.0),('住民税',17.7),('所得税',5.8)]
def nagare(x0,x1,y,k,xs,ye,sw=2.6):
    """本管の太さ＝金額。引かれる分は下の層から1本ずつ下へ抜ける"""
    yb=y+400*k; b=R(x0,y,x1-x0,(400-sum(v for _,v in HIKU))*k,sw+1,RED,AKA)
    for (n,v),x in zip(HIKU,xs):
        w=max(v*k,1.4)
        b+=f'<polygon points="{x0},{yb-w} {x+w},{yb-w} {x+w},{ye} {x},{ye} {x},{yb} {x0},{yb}" fill="{HAI}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
        yb-=w
    return b
def kan():
    W=720;H=668;k=.66;x0=92;xs=[142,262,382,502,622];y=72;ye=420
    b=T(24,46,'入る400万円のうち、318万円が残る',29,w=700)+nagare(x0,700,y,k,xs,ye)
    b+=vdim(y,y+400*k,70,'額面 400万円',ext=x0,sz=27,w=700)
    b+=T(396,y+92,'手取り',34,'middle',700,RED)+T(396,y+156,'約318万円',60,'middle',700,RED)
    for (n,v),x in zip(HIKU,xs):
        m=x+v*k/2; b+=arrow(m,ye+18,90,l=18,h=8)+T(m,ye+50,n,25,'middle',700)+T(m,ye+86,f'{v:g}万' if v!=2 else '2.0万',30,'middle',700)
    for a,z,t in((84,446,'社会保険料 約59万円'),(452,690,'税金 約23万円')):
        b+=L(a,ye+104,z,ye+104,3)+L(a,ye+96,a,ye+112,3)+L(z,ye+96,z,ye+112,3)+T((a+z)/2,ye+142,t,28,'middle',700)
    return sheet(W,H,b,[(23,'図名','1年の内訳'),(48,'条件','独身・40歳未満・賞与なし'),(29,'計算','2026年の税制')])
# カム線図：ふだんの月は低く、ボーナス月だけ持ち上がる
def cam():
    W=720;H=560;k=4.9;x0=40;m=53;yb=424;Y=lambda v:yb-v*k
    b=T(24,46,'ボーナス込みの400万円は、ふだんの月が低い',29,w=700)
    lo,hi=19.9,59.6;pts=[(x0,lo)]
    for i in(5,11): pts+=[(x0+i*m-5,lo),(x0+i*m+5,hi),(x0+(i+1)*m-5,hi),(x0+(i+1)*m+(5 if i<11 else -5),lo)]
    p=' '.join(f'{x},{Y(v):.1f}' for x,v in pts)
    b+=f'<polygon points="{x0},{yb} {p} {x0+12*m-5},{yb}" fill="{HAI}"/><polyline points="{p}" fill="none" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/>'+L(x0,yb,x0+12*m,yb,2.4)
    b+=L(x0,Y(26.5),x0+12*m,Y(26.5),3,THIN,'12 7')
    b+=T(x0+2,Y(26.5)-14,'賞与なし 月26.5万円',26,w=700,c=THIN,bg='#fff')
    b+=T(x0+2.5*m,Y(lo)+64,'約19.9万円',42,'middle',700,RED)+T(x0+8.5*m,Y(lo)+64,'約19.9万円',42,'middle',700,RED)
    b+=T(x0+5.5*m,Y(hi)-14,'約59.6万円',28,'middle',700)+T(x0+12*m-4,Y(hi)-14,'約59.6万円',28,'end',700)
    for i in range(12): b+=L(x0+i*m,yb,x0+i*m,yb+7,1.6)+T(x0+(i+.5)*m,yb+33,f'{i+1}月',24,'middle',700 if i in(5,11) else 400)
    return sheet(W,H,b,[(25,'図名','月の手取り'),(75,'条件','賞与は年2回、合わせて100万円の例')])
def eye():
    W,H=1200,630;b=T(54,132,'年収400万円の手取り',92,w=700)
    b+=nagare(60,760,176,.66,[110,232,354,476,598],482,3.4)+T(410,318,'318万円',104,'middle',700,RED)
    b+=T(800,262,'月にすると',46)+T(800,362,'約26.5万円',76,w=700,c=RED)+T(800,436,'社会保険 59万・税 23万',32)
    return sheet(W,H,b,[(44,'図名','400万円から残る分'),(56,'条件','独身・40歳未満・賞与なし')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,100,'年収400万',82,'middle',700)
    b+=nagare(36,444,130,.42,[70,146,222,298,374],322,3)+T(240,214,'手取り',50,'middle',700,RED)
    b+=T(240,428,'月26.5万円',80,'middle',700,RED)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('nenshu400-tedori',{'uchiwake':(kan(),2),'bonus':(cam(),2),'eye':(eye(),1),'sq':(sq(),1)})
