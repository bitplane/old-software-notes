import sys,math; sys.path.insert(0,__import__('os').path.expanduser('~/tmp/cad-draw-learn'))
import mpg
from PIL import Image
W=__import__('os').path.expanduser('~/tmp/cad-draw-learn/')
def px(n):
    im=Image.open(W+'shots/%s.png'%n).convert('RGB'); 
    return {(x,y) for y in range(130,940) for x in range(376,944) if sum(im.getpixel((x,y)))<200}
# scale from the plain line 20,-30 .. 120,-70
L=sorted(px('line')); (x0,y0),(x1,y1)=L[0],L[-1]; sx=(x1-x0)/100; sy=(y1-y0)/40; ox=x0-20*sx; oy=y0-30*sy; print('scale',sx,sy,ox,oy)
S=lambda x,y:(ox+(x+105)*sx, oy-(y-148.5)*sy)
def err(P,poly):
    q=[S(*p) for p in poly]; worst=0; tot=0
    for (x,y) in P:
        d=min(math.hypot(x-a,y-b) for a,b in q); worst=max(worst,d); tot+=d
    back=max(min(math.hypot(x-a,y-b) for x,y in P) for a,b in q[::7])
    return 'mean %.2f worst %.2f back %.2f px'%(tot/len(P),worst,back)
def natural(p,t,closed=False):
    n=len(p); out=[]
    def solve(v):
        import copy
        h=[t[i+1]-t[i] for i in range(n-1)]; A=[[0.]*n for _ in range(n)]; r=[0.]*n; A[0][0]=A[-1][-1]=1
        for i in range(1,n-1):
            A[i][i-1]=h[i-1]; A[i][i]=2*(h[i-1]+h[i]); A[i][i+1]=h[i]; r[i]=6*((v[i+1]-v[i])/h[i]-(v[i]-v[i-1])/h[i-1])
        for i in range(n):
            f=A[i][i]
            for j in range(i+1,n):
                k=A[j][i]/f
                if k: A[j]=[a-k*b for a,b in zip(A[j],A[i])]; r[j]-=k*r[i]
        m=[0.]*n
        for i in reversed(range(n)): m[i]=(r[i]-sum(A[i][j]*m[j] for j in range(i+1,n)))/A[i][i]
        return h,m
    c=[solve([q[k] for q in p]) for k in (0,1)]
    for i in range(n-1):
        for s in range(0,101):
            u=t[i]+(t[i+1]-t[i])*s/100; o=[]
            for k in (0,1):
                h,m=c[k]; a=t[i+1]-u; b=u-t[i]; v0,v1=p[i][k],p[i+1][k]
                o.append(m[i]*a**3/6/h[i]+m[i+1]*b**3/6/h[i]+(v0/h[i]-m[i]*h[i]/6)*a+(v1/h[i]-m[i+1]*h[i]/6)*b)
            out.append(o)
    return out
P=[(x,y) for _,x,y in mpg.load(W+'w/spline.MPG')[1][0].pts]; Q=px('spline'); print(len(Q),'pixels')
print('uniform natural',err(Q,natural(P,list(range(len(P))))))
for e in (1,.5):
    t=[0]
    for a,b in zip(P,P[1:]): t.append(t[-1]+math.dist(a,b)**e)
    print('chord^%g natural'%e,err(Q,natural(P,t)))
def cr(p):
    q=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(q)-2):
        for s in range(101):
            u=s/100; o.append([.5*(2*q[i][k]+(q[i+1][k]-q[i-1][k])*u+(2*q[i-1][k]-5*q[i][k]+4*q[i+1][k]-q[i+2][k])*u*u+(-q[i-1][k]+3*q[i][k]-3*q[i+1][k]+q[i+2][k])*u**3) for k in (0,1)])
    return o
print('catmull-rom',err(Q,cr(P)))
def bspl(p):
    q=[p[0]]*3+p[1:-1]+[p[-1]]*3; o=[]
    for i in range(len(q)-3):
        for s in range(101):
            u=s/100; b=((1-u)**3/6,(3*u**3-6*u*u+4)/6,(-3*u**3+3*u*u+3*u+1)/6,u**3/6); o.append([sum(b[j]*q[i+j][k] for j in range(4)) for k in (0,1)])
    return o
print('b-spline',err(Q,bspl(P)))
bz=lambda a,b,c,d:[[(1-u)**3*a[k]+3*u*(1-u)**2*b[k]+3*u*u*(1-u)*c[k]+u**3*d[k] for k in (0,1)] for u in (s/200 for s in range(201))]
B=[(x,y) for _,x,y in mpg.load(W+'w/bezier.MPG')[1][0].pts]
print('bezier chain: cubic + line',err(px('bezier'),bz(*B[:4])+[[B[3][k]+(B[4][k]-B[3][k])*s/200 for k in (0,1)] for s in range(201)]))
o=[]
for r in mpg.load(W+'w/ellarcs.MPG')[1][:1]:
    C,a,b=[(x,y) for _,x,y in r.pts[:3]]; t0,t1=r.pts[-1][1:]; t1+=2*math.pi*(t1<=t0)
    e=[[C[k]+math.cos(t)*(b[k]-C[k])+math.sin(t)*(a[k]-C[k]) for k in (0,1)] for t in (t0+(t1-t0)*s/300 for s in range(301))]
    q=[S(*p) for p in e]; Q=px('ellarcs'); print('ellipse arc back',max(min(math.hypot(x-c,y-d) for x,y in Q) for c,d in q[::5]))
# parabola standard: vertex V, axis point A, ends E,F: try y=k x^2 about the axis
r=mpg.load(W+'w/parabola.MPG')[1]; Q=px('parabola'); poly=[]
V,A,E,F=[(x,y) for _,x,y in r[0].pts]
def para(V,ax,E,F):
    l=math.hypot(*ax); ux,uy=ax[0]/l,ax[1]/l; loc=lambda p:((p[0]-V[0])*-uy+(p[1]-V[1])*ux,(p[0]-V[0])*ux+(p[1]-V[1])*uy)
    (s0,h0),(s1,h1)=loc(E),loc(F); print('  k from both ends',h0/s0**2 if s0 else None,h1/s1**2 if s1 else None); k=h0/s0**2
    return [[V[0]-uy*s+ux*k*s*s,V[1]+ux*s+uy*k*s*s] for s in (s1+(s0-s1)*i/300 for i in range(301))]
p1=para(V,(A[0]-V[0],A[1]-V[1]),E,F)
S3,E3,O3,V3=[(x,y) for _,x,y in r[1].pts]; print(S3,E3,O3,V3)
p2=para(V3,(0,-1),S3,E3)
print('parabolas',err(Q,p1+p2))
print('--- parabola 3 points, axis square to the chord')
ch=(E3[0]-S3[0],E3[1]-S3[1]); poly=para(V3,(ch[1],-ch[0]),S3,E3); print('parabolas',err(px('parabola'),p1+poly))
Q=px('spline')
def herm(p,c,ends):
    n=len(p); T=[None]*n
    for i in range(1,n-1): T[i]=[c*(p[i+1][k]-p[i-1][k]) for k in (0,1)]
    if ends=='reflect': T[0]=[2*c*(p[1][k]-p[0][k]) for k in (0,1)]; T[-1]=[2*c*(p[-1][k]-p[-2][k]) for k in (0,1)]
    elif ends=='natural': T[0]=[1.5*(p[1][k]-p[0][k])-T[1][k]/2 for k in (0,1)]; T[-1]=[1.5*(p[-1][k]-p[-2][k])-T[-2][k]/2 for k in (0,1)]
    elif ends=='closed': T[0]=[c*(p[1][k]-p[-1][k]) for k in (0,1)]; T[-1]=[c*(p[0][k]-p[-2][k]) for k in (0,1)]
    else: T[0]=[ends*(p[1][k]-p[0][k]) for k in (0,1)]; T[-1]=[ends*(p[-1][k]-p[-2][k]) for k in (0,1)]
    o=[]
    for i in range(n-1):
        for s in range(101):
            u=s/100; h=(2*u**3-3*u*u+1,u**3-2*u*u+u,-2*u**3+3*u*u,u**3-u*u); o.append([h[0]*p[i][k]+h[1]*T[i][k]+h[2]*p[i+1][k]+h[3]*T[i+1][k] for k in (0,1)])
    return o
res=[]
for c in (.3,.33333,.4,.45,.5,.55,.6,.66667,.75,1):
    for e in ('reflect','natural','closed',0,.5,.75,1,1.25,1.5): res.append((err(Q,herm(P,c,e)),c,e))
for r in sorted(res,key=lambda r:float(r[0].split()[1]))[:8]: print(r)
print('--- handles as a share of each piece')
def unit(v): l=math.hypot(*v) or 1; return (v[0]/l,v[1]/l)
def dirs(p,kind):
    n=len(p); D=[None]*n
    for i in range(1,n-1):
        a=(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]); b=(p[i+1][0]-p[i][0],p[i+1][1]-p[i][1]); la,lb=math.hypot(*a),math.hypot(*b)
        if kind=='chord': v=(a[0]+b[0],a[1]+b[1])
        elif kind=='bisect': v=(a[0]/la+b[0]/lb,a[1]/la+b[1]/lb)
        else: v=(a[0]/la/la+b[0]/lb/lb,a[1]/la/la+b[1]/lb/lb)       # circle through three points
        D[i]=unit(v)
    return D
def pieces(p,kind,f,e):
    D=dirs(p,kind); n=len(p); o=[]
    for i in range(n-1):
        a,d=p[i],p[i+1]; L=math.dist(a,d); 
        c=[d[k]-D[i+1][k]*L*f for k in (0,1)] if D[i+1] else None; b=[a[k]+D[i][k]*L*f for k in (0,1)] if D[i] else None
        if b is None: b=[a[k]+(c[k]-a[k])*e for k in (0,1)]
        if c is None: c=[d[k]+(b[k]-d[k])*e for k in (0,1)]
        o+=bz(a,b,c,d)
    return o
res=[]
for kind in ('chord','bisect','circle'):
    for f in (.2,.25,.3,1/3,.35,.4,.45,.5):
        for e in (0,1/3,.5,2/3,1): res.append((err(Q,pieces(P,kind,f,e)),kind,round(f,3),round(e,3)))
for r in sorted(res,key=lambda r:float(r[0].split()[1]))[:6]: print(r)
