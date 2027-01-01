"""株主優待のもらい方の図。実行：python3 scripts/zumen/figs/kabunushi-yutai-moraikata.py"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zu import *
AKA='#fbd9cf'; HAI='#dfe3e8'
# 1 日めくりの板を並べ、右端の権利確定日から左へ2営業日数える
def ita(x,y,w,h,d,yb,kind,s1=42,s2=26):
    f={'off':'url(#o)','buy':AKA,'':'#fff','end':HAI}[kind];c=RED if kind=='buy' else INK
    b=R(x,y,w,h,5 if kind=='buy' else 3,c,f)+L(x,y+13,x+w,y+13,1.6,c)
    return b+T(x+w/2,y+h*.56+4,d,s1,'middle',700,c if kind!='off' else THIN,bg='#fff' if kind=='off' else None)+T(x+w/2,y+h-13,yb,s2,'middle',700 if kind else 400,c if kind!='off' else THIN,bg='#fff' if kind=='off' else None)
def koyomi():
    W=720;H=656;w=106;b=T(24,46,'権利確定日から、2営業日もどった日まで',29,w=700)
    rows=[('3月31日（水）が権利確定日なら',['26','27','28','29','30','31'],'金土日月火水',[0,1,1,0,0,0],3),('4月30日（金）なら、祝日をとばす',['25','26','27','28','29','30'],'日月火水木金',[1,0,0,0,1,0],2)]
    for i,(t,ds,ys,off,buy) in enumerate(rows):
        y=116+i*258;b+=T(24,y-18,t,27,w=700)
        for j in range(6):
            k='off' if off[j] else 'buy' if j==buy else 'end' if j==5 else ''
            b+=ita(24+j*(w+7),y,w,108,ds[j],'木・祝' if (i==1 and j==4) else ys[j],k)
        m=lambda j:24+j*(w+7)+w/2
        # 1営業日ずつもどる矢印
        st=[(5,4),(4,3)] if i==0 else [(5,3),(3,2)]
        for n,(a,z) in enumerate(st):
            b+=f'<path d="M{m(a)} {y+114}Q{(m(a)+m(z))/2} {y+150} {m(z)+5} {y+116}" fill="none" stroke="{INK}" stroke-width="2.6"/>'+arrow(m(z)+2,y+113,230,l=16,h=6)+T((m(a)+m(z))/2,y+160,f'{n+1}営業日',22,'middle',700)
        b+=T(m(buy)-20 if i==0 else m(buy)-8,y+164,'ここまでに買う',28,'end' if i==0 else 'end',700,RED)
    return sheet(W,H,b,[(38,'図名','買う日の数え方'),(38,'しま模様','休み。数えない日'),(24,'年','2027年')],hatch('o',45,9,'#9aa3ad'))
# 2 天びん：優待の価値と、権利落ちの値下がり
def tenbin():
    W=720;H=520;b=T(24,46,'1株30円下がると、優待3,000円分が消える',28,w=700);cx,y=360,122
    b+=f'<polygon points="{cx-16},384 {cx-7},{y} {cx+7},{y} {cx+16},384" fill="{HAI}" stroke="{INK}" stroke-width="3.6"/>'+R(cx-92,384,184,18,3.6,INK,HAI)+R(144,y-8,432,16,3.6,INK,'#fff')+f'<circle cx="{cx}" cy="{y}" r="15" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    for x in(150,570):
        b+=L(x,y+8,x-96,294,2.2)+L(x,y+8,x+96,294,2.2)+f'<path d="M{x-118} 294H{x+118}Q{x+84} 334 {x} 334Q{x-84} 334 {x-118} 294Z" fill="{HAI}" stroke="{INK}" stroke-width="3.6"/>'
    b+=R(86,206,128,86,4,INK,'#fff')+L(150,206,150,292,2)+L(86,234,214,234,2)+T(150,272,'優待',30,'middle',700,bg='#fff')
    b+=R(506,206,128,86,4,RED,AKA)+T(570,260,'値下がり',28,'middle',700,RED)
    b+=T(150,372,'3,000円分',32,'middle',700)+T(150,404,'もらえる',25,'middle')+T(570,372,'3,000円の損',32,'middle',700,RED)+T(570,404,'30円×100株',25,'middle')
    return sheet(W,H,b,[(33,'図名','優待と値下がり'),(67,'条件','例：100株で3,000円分の優待')])
def eye():
    W,H=1200,630;b=T(54,132,'株主優待のもらい方',98,w=700)+T(56,212,'いつまでに買う？　3月31日が権利確定日なら',42)
    for i,(d,y,k) in enumerate((('29','月','buy'),('30','火',''),('31','水','end'))): b+=ita(60+i*222,246,200,222,d,y,k,104,46)
    b+=T(748,340,'3月29日',86,w=700,c=RED)+T(748,414,'の取引終了まで',50,w=700)+T(748,466,'2営業日前に買っておく',36)
    return sheet(W,H,b,[(46,'図名','買う日の数え方'),(54,'条件','2027年の例。土日祝は数えない')],big=True)
def sq():
    b=R(5,5,470,470,6,INK,'#fff')+T(240,104,'株主優待',92,'middle',700)
    for i,(d,y,k) in enumerate((('29','月','buy'),('30','火',''),('31','水','end'))): b+=ita(34+i*140,138,132,160,d,y,k,70,36)
    b+=T(240,372,'2営業日前',74,'middle',700,RED)+T(240,442,'までに買う',58,'middle',700)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="480" viewBox="0 0 480 480">{b}</svg>'
if __name__=='__main__':
    save('kabunushi-yutai-moraikata',{'koyomi':(koyomi(),2),'tenbin':(tenbin(),2),'eye':(eye(),1),'sq':(sq(),1)})
