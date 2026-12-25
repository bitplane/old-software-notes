"the sums for the pantry shelves, in inches"
from math import hypot
T,DEEP,IN,ROOM,BEAM=.75,11.25,28,1.25,75
TALL,SMALL=(9.5,4.5),(4,3.25)       # height with lid, room across: allowances, a little over the listed sizes
per=lambda j:int(IN/j[1])*int(DEEP/j[1])
def unit(rows,small=SMALL):
    y=a=b=0; n=0
    for i in range(1,21):
        if y+T<=BEAM: top=y+T; n+=1; kind=i<=rows
        y+=(TALL if i<=rows else small)[0]+ROOM+T
    a=min(rows,n-1); b=n-1-a
    return dict(beans_openings=a,jam_openings=b,boards=n,high=top,left=BEAM-top,beans=a*per(TALL),jam=b*per(small))
print('a shelf holds',per(TALL),'beans',per(SMALL),'jam;  steps',TALL[0]+ROOM+T,SMALL[0]+ROOM+T)
for r in range(0,8):
    u=unit(r); print(r,u,'<- 40 and 90' if u['beans']>=40 and u['jam']>=90 else '')
print('jam jars of 5.5:',unit(4,(5.5,3.25)))
u=unit(4); h=u['high']; assert h==4*11.5+4*6+.75
print('tilting up needs %.2f under %d'%(hypot(h,DEEP),BEAM))
k=.125; print('12 ft board = 144 in. sides %.3f; five boards %.3f; the other four %.3f'%(2*h+k,5*28+4*k,4*28+3*k))
w=12*5.3/28; I=DEEP*T**3/12; print('sag of a full bean shelf, loose ends, E 1.2e6 psi: %.3f in'%(5*w*28**4/(384*1.2e6*I)))
