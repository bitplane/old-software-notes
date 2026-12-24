"""check.py DIR - our own answers for every test survey, compared with the points CC-SURVeyor saved in DIR/*.CCC. Prints the largest difference for each"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sums import *
D=sys.argv[1]
def read(n):
    P={}; Z={}
    L=[l.split() for l in open(f'{D}/{n}.CCC',encoding='cp437').read().replace('\x1a','').split('\n')]; i=1
    while L[i]!=['0','0','0']: P[int(L[i][0])]=(float(L[i][1]),float(L[i][2])); i+=1
    i+=1
    while L[i]!=['0','-1','0']: Z[int(L[i][0])]=float(L[i][1]); i+=1
    return P,Z
bad=0
def cmp(n,want,heights={}):
    global bad
    P,Z=read(n); d={k:max(abs(P[k][0]-v[0]),abs(P[k][1]-v[1])) for k,v in want.items()}; m=max(d,key=d.get); h=max([abs(Z.get(k,0)-v) for k,v in heights.items()] or [0])
    ok=d[m]<1e-6 and h<6e-4; bad+=not ok; print(f'{n:9} {len(want):2} points, worst {d[m]:.1e} at {m}'+(f', heights {h:.1e}' if heights else ''),'' if ok else '  <-- DIFFERENT',{k:v for k,v in list(want.items()) if d[k]>1e-6} if not ok else '')
# BOUND, by bearings and distances
P=[(1000,5000)]
for c,a,d in [(1,12.3045,240),(2,78.1520,310.55),(2,8.4010,95.4),(3,63.2230,205.75),(4,85.16,187.2)]: P.append(go(P[-1],az(c,a),d))
cmp('BOUND',{i+1:p for i,p in enumerate(P)})
# CURVES
p2=go((500,2000),40,150); c1=curve(p2,40,65.5,120); p5=go(c1[1],c1[2],80); c2=curve(p5,c1[2],-110,60)
cmp('CURVES',{1:(500,2000),2:p2,3:c1[0],4:c1[1],5:p5,6:c2[0],7:c2[1],8:go(c2[1],c2[2],50)})
a=curve((300,700),30,200,50); b=curve((300,900),30,180,50); cmp('CURVBIG',{3:a[0],4:a[1],12:b[0],13:b[1]})
# INTERS
r3=math.sqrt(3); u=400/(r3/2+.5); X=(1000+u*r3/2,1400-u/2)
z=math.radians(60); t=400*math.sin(z)-math.sqrt(250**2-(400*math.cos(z))**2); Y=go((1000,1000),60,t)
W=(1000+math.sqrt(300**2-262.5**2),1262.5)
def circ(a,b,c):
    ax,ay,bx,by,cx,cy=*a,*b,*c; d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by)); s=lambda x,y:x*x+y*y
    return ((s(ax,ay)*(by-cy)+s(bx,by)*(cy-ay)+s(cx,cy)*(ay-by))/d,(s(ax,ay)*(cx-bx)+s(bx,by)*(ax-cx)+s(cx,cy)*(bx-ax))/d)
T=40/math.tan(math.radians(22.5)); sh=go((1000,1000),15,70); s2=go((1000,1000),inv((1000,1000),W)[0]+180+90,35)
cmp('INTERS',{10:X,11:Y,12:W,13:(1000-50*math.sqrt(1-1/16),1212.5),14:circ(X,Y,W),20:go((1000,1000),45,T),21:(1040,1000+T),22:(1000,1000+T),23:(980,980-30*math.sqrt(2)),30:sh,31:s2})
# CULDESAC: bulb 45 on the centre, corners 25, half width 20. The corner's centre is 45+25 from the bulb's and 20+25 from the street's middle line
def frame(o,z): return lambda along,right:go(go(o,z,along),z+90,right)
f=frame((1173.2050808,1100),30); q=math.sqrt(70**2-45**2); k=45/70
cmp('CULDESAC',{10:f(-q,-20),11:f(-q,-45),12:f(-q*k,-45*k),13:f(45,0),14:f(-q*k,45*k),15:f(-q,45),16:f(-q,20)})
# offset to the left: half width 18, corner 20, bulb 45. The bulb's right side runs on in line with the street's right side, so its centre is 45-18 left of the end
f=frame((600,1800),90); q=math.sqrt(65**2-(27-18-20)**2); C=f(0,-27); A=f(-q,-38)
half=lambda p:p
cmp('CULDESAC',{50:f(-q,-18),51:A,52:(C[0]+(A[0]-C[0])*45/65,C[1]+(A[1]-C[1])*45/65),53:C,55:f(0,18)})
# AREACUT
cmp('AREACUT',{3:(1080,2200-80*math.tan(math.radians(20)))})
P,_=read('AREACUT'); print('  slide: area',round(area([P[11],P[12],P[14],P[13]]),4),'bearings',brg(inv(P[11],P[13])[0]),brg(inv(P[12],P[14])[0]),'parallel',abs(inv(P[11],P[12])[0]-inv(P[13],P[14])[0])<1e-7)
# STREET. Tee: half widths 15 and 18, corners 25; the side street goes off at the bearing of 200,40
def corner(o,z1,w1,z2,w2,r):
    """between street 1 going out at z1 and street 2 at z2: tangent point on 1, centre, tangent point on 2"""
    s=1 if (z2-z1)%360<180 else -1; n1=(math.cos(math.radians(z1+90*s)),math.sin(math.radians(z1+90*s))); n2=(math.cos(math.radians(z2-90*s)),math.sin(math.radians(z2-90*s))); a,b=w1+r,w2+r
    D=n1[0]*n2[1]-n1[1]*n2[0]; c=(o[0]+(a*n2[1]-b*n1[1])/D,o[1]+(n1[0]*b-n2[0]*a)/D)
    return (c[0]-n1[0]*r,c[1]-n1[1]*r),c,(c[0]-n2[0]*r,c[1]-n2[1]*r)
z2=inv((0,0),(200,40))[0]; w={}
for o,first,arms in (((1000,1000),20,((90,z2),(270,z2))),((1500,1000),30,((90,z2),(270,z2),(270,z2+180),(90,z2+180)))):
    for i,(a,b) in enumerate(arms):
        for j,p in enumerate(corner(o,a,15,b,18,25)): w[first+3*i+j]=p
cmp('STREET',w)
c=corner((1000,1600),90,18,inv((0,0),(250,50))[0],18,20); cmp('STREET',{59:c[0],58:c[1],57:c[2]})
P,_=read('STREET'); o=P[7]; z=inv((0,0),(250,50))[0]; q=math.sqrt(65**2-38**2)
A=(1000-38,1600+q); f=frame(o,z); B=f(q,-38); cmp('STREET',{50:(982,1600+q),51:A,52:(o[0]+(A[0]-o[0])*45/65,o[1]+(A[1]-o[1])*45/65),55:B,54:(o[0]+(B[0]-o[0])*45/65,o[1]+(B[1]-o[1])*45/65),56:f(q,-18)})
# ROADWAY: the lines 20 to the left and 30 to the right of a bent middle line meet at
z1,z2=inv((0,0),(200,100))[0],inv((0,0),(50,200))[0]; o=(1200,1100)
def meet(w): h=(z2-z1)/2; return go(o,z1+h+90,w/math.cos(math.radians(h)))
cmp('ROADWAY',{10:meet(-20),11:meet(30)})
# TOPO
o=(1000,1000); v=math.radians(80); cmp('TOPO',{71:go(o,25+140,88),72:go(o,25+265.5,131.5),73:go(o,85,200*math.sin(math.radians(85))),74:go(o,325,150*math.sin(v)**2),75:go(o,125,80)},
 {1:53.1,71:50-1.25+3.1,72:50+2.4+4.8-6+3.1,73:53.1+200*math.cos(math.radians(85)),74:53.1+150*math.sin(v)*math.cos(v),75:53.1+2.5+5-4})
# STATION
o=(1000,1000); w={}; f=frame(o,70); w[2]=f(40,-10); w[3]=f(55,12.5)
for i,s in enumerate((100,125,150)): w[10+3*i]=f(s,0); w[11+3*i]=f(s,-10); w[12+3*i]=f(s,15)
for i,s in enumerate((0,50,100,150)):
    a=270+math.degrees(s/100); w[50+2*i]=go((1200,1100),a,100); w[51+2*i]=go((1200,1100),a,110)
cmp('STATION',w)
# EDITED: turned 30 degrees back, twice as big, moved to 1200,1300
O=[(1000,1000),(1000,1060),(1030,1060),(1080,1000)]; w={}
for i,p in enumerate(O): a,d=inv((1000,1000),p); w[11+i]=go((1200,1300),a-30,2*d) if d else (1200,1300)
cmp('EDITED',w)
L=[(1000,2200),(1090,2230),(1120,2330),(1060,2300),(1030,2350)]; print('LOT       areas',round(8000-(400-100*math.pi),4),area(L))
print('all right' if not bad else f'{bad} differences'); sys.exit(bad>0)
