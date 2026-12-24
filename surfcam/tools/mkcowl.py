# mkcowl.py OUTDIR - write IGES files with trimming loops of several curves: loops.igs (flat pieces) and halfcowl.igs (half of a cowl)
import sys,math,os
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mkiges as M
r2=math.sqrt(.5)
def bas(k,U,x):                     # all B-spline basis functions of degree k at x
    n=len(U)-k-1; x=min(max(x,U[k]),U[n]); N=[1. if U[i]<=x<U[i+1] or (x==U[n] and U[i]<x<=U[i+1]) else 0. for i in range(len(U)-1)]
    for d in range(1,k+1): N=[((x-U[i])/(U[i+d]-U[i])*N[i] if U[i+d]>U[i] else 0)+((U[i+d+1]-x)/(U[i+d+1]-U[i+1])*N[i+1] if U[i+d+1]>U[i+1] else 0) for i in range(len(N)-1)]
    return np.array(N)
def interp(t,Q,k=3):                # a curve of degree k through the points Q at the parameters t
    t=list(t); n=len(t); U=[t[0]]*(k+1)+[sum(t[j:j+k])/k for j in range(1,n-k)]+[t[-1]]*(k+1); return U,np.linalg.solve(np.array([bas(k,U,x) for x in t]),np.array(Q))
def crv(U,P,W=None,k=3): return M.nurb(k,U,[tuple(p) for p in P],W or [1]*len(P))
def seg(a,b): return crv([0,0,1,1],[a,b],k=1)
def line(a,b): a=tuple(a)+(0.,)*(3-len(a)); b=tuple(b)+(0.,)*(3-len(b)); return seg(a,b)
def arc(cx,cy,r,a0,a1):             # an arc of a quarter or less, degrees
    a0,a1=math.radians(a0),math.radians(a1); h=(a1-a0)/2; m=(a0+a1)/2; w=math.cos(h)
    return M.nurb(2,[0,0,0,1,1,1],[(cx+r*math.cos(a0),cy+r*math.sin(a0),0.),(cx+r/w*math.cos(m),cy+r/w*math.sin(m),0.),(cx+r*math.cos(a1),cy+r*math.sin(a1),0.)],[1,w,1])
def loop(g,s,pairs):                # pairs: (curve in u,v ; the same in space). Several go into a composite curve
    A=[g.add(126,a,status='00010500') for a,b in pairs]; B=[g.add(126,b,status='00010000') for a,b in pairs]
    a,b=(A[0],B[0]) if len(A)==1 else (g.add(102,[len(A)]+A,status='00010500'),g.add(102,[len(B)]+B,status='00010000'))
    return g.add(142,[0,s,a,b,3],status='00010000')
def trim(g,s,outer,inner,**k):
    o=loop(g,s,outer) if outer else 0; i=[loop(g,s,q) for q in inner]; g.add(144,[s,1 if outer else 0,len(i),o]+i,**k)
twice=lambda q: [(c,c) for c in q]
def slot(cx,cy,a,r,cw=False):       # two lines and four quarter circles: a slot with its straight sides 2a long
    q=[line((cx-a,cy-r),(cx+a,cy-r)),arc(cx+a,cy,r,-90,0),arc(cx+a,cy,r,0,90),line((cx+a,cy+r),(cx-a,cy+r)),arc(cx-a,cy,r,90,180),arc(cx-a,cy,r,180,270)]
    return q if not cw else [line((cx+a,cy-r),(cx-a,cy-r)),arc(cx-a,cy,r,270,180),arc(cx-a,cy,r,180,90),line((cx-a,cy+r),(cx+a,cy+r)),arc(cx+a,cy,r,90,0),arc(cx+a,cy,r,0,-90)]
tri=lambda a,b,c: [line(a,b),line(b,c),line(c,a)]
def flats(o):
    g=M.I(name='LOOPS')
    def pl(x,y): return g.add(128,M.plane(x,y,x+10.,y+8.),status='00010000')
    # 1: only a slot is kept. 2: a slot cut out. 3: a three-sided outline with a slot in it. 4: the first with its curves clockwise
    trim(g,pl(0.,0.),twice(slot(5,4,2,1.5)),[],color=2,level=1)
    trim(g,pl(12.,0.),None,[twice(slot(17,4,2,1.5,True))],color=3,level=2)
    trim(g,pl(0.,10.),twice(tri((1,11),(9,11),(5,17))),[twice(slot(5,13,1,.7,True))],color=4,level=3)
    trim(g,pl(12.,10.),twice(slot(17,14,2,1.5,True)),[],color=5,level=4)
    g.save(o+'/loops.igs')
def mixed(o):                       # a slot kept, whose second and fourth curves are drawn from their end to their start
    g=M.I(name='MIXED'); s=g.add(128,M.plane(0.,0.,10.,8.),status='00010000'); q=slot(5,4,2,1.5)
    q[1]=arc(7,4,1.5,0,-90); q[3]=line((3,5.5),(7,5.5)); trim(g,s,twice(q),[],color=2,level=1); g.save(o+'/mixed.igs')
def cowl(o):
    # sections: middle, direction there (in the plane), radius. The middle line is a straight 6, a quarter turn of radius 8, a straight 5
    S=[((0,0),90,3),((0,2),90,3),((0,4),90,3),((0,6),90,3)]+[((8-8*math.cos(math.radians(a)),6+8*math.sin(math.radians(a))),90-a,3+a/90) for a in(22.5,45,67.5,90)]+[((9.7,14),0,4.6),((11.4,14),0,5.6),((13,14),0,7)]
    t=[0.]; 
    for a,b in zip(S,S[1:]): t.append(t[-1]+math.dist(a[0],b[0]))
    t=[x/t[-1] for x in t]; C=[(1,0),(1,1),(0,1),(-1,1),(-1,0)]; W=[1,r2,1,r2,1]; Uu=[0,0,0,1,1,2,2,2]
    rows=[[(p[0]+r*x*math.sin(math.radians(d)),p[1]-r*x*math.cos(math.radians(d)),r*z) for x,z in C] for p,d,r in S]
    V,N=interp(t,[np.array(q).ravel() for q in rows]); N=N.reshape(-1,5,3); n=len(N)
    P=[tuple(N[j][i]) for j in range(n) for i in range(5)]
    def at(u,v):
        b=bas(3,V,v); a=bas(2,Uu,u)*np.array(W); q=np.einsum('j,i,jik->k',b,a,N)/a.sum(); return tuple(float(c) for c in q)
    g=M.I(name='HALFCOWL'); s=g.add(128,M.surf(2,3,Uu,V,P,W*n,5,n),status='00010000')
    def foot(u):                     # where the surface meets the deck, which climbs 1 in 8 from y=1 at x=-4
        lo,hi=0.,.5
        for _ in range(60):
            m=(lo+hi)/2; x,y,z=at(u,m); lo,hi=(m,hi) if y<1+(x+4)/8 else (lo,m)
        return lo
    def on(uv,n=25):                # a curve on the surface, through n places of a function of 0..1
        T=np.linspace(0,1,n); q=[uv(x) for x in T]; U,A=interp(T,[(a,b,0.) for a,b in q]); U2,B=interp(T,[at(a,b) for a,b in q]); return crv(U,A),crv(U2,B)
    a,b=foot(0.),foot(2.)
    outer=[on(lambda x:(x*1.,foot(x))),on(lambda x:(1+x,foot(1+x))),on(lambda x:(2.,b+(1-b)*x),60),on(lambda x:(2-2*x,1.)),on(lambda x:(0.,1-(1-a)*x),60)]
    # an opening on top of the straight part, clockwise: from v .13 to .27, u .8 to 1.2, with one round end
    v0,v1=.15,.25; du=.2; k=.035
    hole=[on(lambda x:(1-du,v0+(v1-v0)*x),7),on(lambda x:(1-du*math.cos(math.pi*x),v1+k*math.sin(math.pi*x))),on(lambda x:(1+du,v1-(v1-v0)*x),7),on(lambda x:(1+du-2*du*x,v0),7)]
    trim(g,s,outer,[hole],color=4,level=2)
    g.save(o+'/halfcowl.igs'); print('v at the foot %.4f %.4f'%(a,b)); print('hole corners',[tuple(round(c,3) for c in at(*q)) for q in((.8,v0),(.8,v1),(1.2,v1),(1.2,v0))],'end',[round(c,3) for c in at(1,v1+k)])
os.makedirs(sys.argv[1],exist_ok=True); flats(sys.argv[1]); mixed(sys.argv[1]); cowl(sys.argv[1])
