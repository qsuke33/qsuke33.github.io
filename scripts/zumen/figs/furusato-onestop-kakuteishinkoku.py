"""ワンストップ特例と確定申告の選び方の図。実行：python3 scripts/zumen/figs/furusato-onestop-kakuteishinkoku.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
# 1 3段のふるい：全部通ればワンストップ、1つでも引っかかれば右の樋へ
def furui(x,y,w,sw=3.6):
    b=R(x,y,w,14,sw,INK,'#fff')
    for i in range(1,12): b+=L(x+w*i/12,y,x+w*i/12,y+14,1.8)
    return b
def erabi():
    W=720;H=812;x,w=30,440;b=T(24,46,'3つとも「はい」なら、ワンストップ特例',29,w=700)
    q=[('会社で年末調整をした','会社員・パートなど'),('寄付先は5自治体まで','同じ所に何回しても1つ'),('ほかに申告することがない','医療費控除・副業など')]
    b+=R(x-7,74,7,498,3,INK,HAI)
    for i,(p,r) in enumerate(q):
        y=154+i*160
        b+=balloon(x+36,y-50,str(i+1),c=INK)+T(x+74,y-48,p,29,w=700)+T(x+74,y-14,r,24)+furui(x,y,w)
        b+=arrow(x+w/2,y+58,90,RED,26,11)+L(x+w/2,y+20,x+w/2,y+38,5,RED)+T(x+w/2+26,y+52,'はい',27,w=700,c=RED)
        b+=L(x+w+12,y+7,x+w+66,y+7,3)+arrow(x+w+72,y+7,0,INK,20,8)+T(x+w+36,y-9,'いいえ',23,'middle',700)
    b+=f'<path d="M560 118 V596 M{W-24} 118 V596" stroke="{INK}" stroke-width="4" fill="none"/>'
    b+=T(628,326,'1つでも',30,'middle',700)+T(628,366,'「いいえ」',26,'middle',700)
    b+=R(x,604,w,104,5,RED,AKA)+T(x+w/2,648,'ワンストップ特例',36,'middle',700,RED)+T(x+w/2,688,'申請書を出すだけ',26,'middle')
    b+=R(500,604,196,104,4,INK,HAI)+T(598,648,'確定申告',34,'middle',700)+T(598,688,'全部まとめて',25,'middle')
    b+=f'<path d="M560 596 L512 604 M{W-24} 596 V604" stroke="{INK}" stroke-width="4"/>'
    return sheet(W,H,b,[(44,'図名','手続きの選び方'),(26,'年分','2026年分'),(30,'出典','総務省・国税庁')])
# 2 届く日の早見：土日祝は普通郵便が届かない
def todoku():
    W=720;H=640;x0=24;n=8;w=84;ds=['5','6','7','8','9','10','11','12'];ys='火水木金土日月火'
    b=T(24,46,'普通郵便で間に合うのは、8日（金）に届く分まで',27,w=700);y=78
    for i in range(n):
        x=x0+i*w;off=i in(4,5,6)
        b+=R(x,y,w,86,2.6,INK,'url(#o)' if off else '#fff')+T(x+w/2,y+42,ds[i],34,'middle',700,THIN if off else INK,bg='#fff' if off else None)+T(x+w/2,y+74,ys[i]+('・祝' if i==6 else ''),23,'middle',400,THIN if off else INK,bg='#fff' if off else None)
    X=lambda i:x0+i*w
    b+=T(X(5.5),y+116,'土日祝は、普通郵便の配達なし',23,'middle',c=THIN)
    rows=[('紙・普通郵便（1月10日必着の自治体）',4,RED,AKA,'8日までに届くように出す'),('オンライン申請',6,INK,HAI,'10日 23時59分まで'),('紙・1月12日必着の自治体',8,INK,'#fff','12日まで（都留市など）')]
    for i,(t,e,c,f,s) in enumerate(rows):
        yy=258+i*104
        b+=T(x0+2,yy-12,t,26,w=700,c=c)+R(x0,yy,X(e)-x0,42,4,c,f)+L(X(e),yy-8,X(e),yy+50,5,c)+T(x0+14,yy+30,s,25,w=700,c=c)
    return sheet(W,H,b,[(30,'図名','申請書の締切'),(42,'しま模様','普通郵便が届かない日'),(28,'年月','2027年1月')],hatch('o',45,9,'#9aa3ad'))
def eye():
    W,H=1200,630;b=T(54,120,'ふるさと納税の手続き',78,w=700)
    b+=T(56,222,'ワンストップ特例？',66,w=700,c=RED)+T(56,308,'確定申告？',66,w=700)+T(56,392,'3つの条件で決まる',44)+T(56,462,'ワンストップは1月10日まで',40,w=700)
    for i,t in enumerate(('年末調整した','5自治体まで','ほかの申告なし')):
        y=206+i*92;b+=T(900,y-16,t,38,'middle',700)+furui(720,y,360,5)
    b+=L(900,408,900,436,7,RED)+arrow(900,466,90,RED,34,15)+T(926,458,'ワンストップ',36,w=700,c=RED)
    return sheet(W,H,b,[(52,'図名','手続きの選び方'),(48,'年分','2026年に寄付した分')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,84,'ふるさと納税',66,'middle',700)
    b+=T(240,166,'ワンストップ？',60,'middle',700,RED)+T(240,240,'確定申告？',60,'middle',700)
    for i in range(3): b+=furui(70,276+i*40,340,4)
    b+=L(240,384,240,396,6,RED)+arrow(240,414,90,RED,26,12)+T(240,456,'3つで決まる',42,'middle',700)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('furusato-onestop-kakuteishinkoku',{'erabi':(erabi(),2),'todoku':(todoku(),2),'eye':(eye(),1),'sq':(sq(),1)})
