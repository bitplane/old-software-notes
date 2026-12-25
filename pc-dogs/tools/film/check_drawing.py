"""check_drawing.py DRAWING - takes the two wheels out of the finished file, turns them through a whole tooth in small steps and looks whether they run into each other. Needs pcdogs.py beside it, and numpy"""
import math,sys
import numpy as np
import pcdogs as P
d=P.Drawing(P.words(sys.argv[1])); arcs=[i for v in d.views.values() for i in v.items if i.kind=='arc' and not i.dead and i.style==0]
def pts(a,n=40):
    x,y=a.start[0]-a.centre[0],a.start[1]-a.centre[1]; t=np.radians(np.linspace(0,a.sweep,n)); return np.c_[a.centre[0]+x*np.cos(t)-y*np.sin(t),a.centre[1]+x*np.sin(t)+y*np.cos(t)]/25.4
def wheel(cx,cy,N):
    """the outline as one closed line, in the order of the file, about its own middle"""
    q=[pts(a) for a in(arcs[:120] if N==30 else arcs[120:192])]
    assert len(q)==4*N,(N,len(q)); out=[]
    gap=0
    for z,w in zip(q,q[1:]+q[:1]):
        e=[np.hypot(*(z[k]-w[j])) for k in(0,-1) for j in(0,-1)]; gap=max(gap,min(e)); out.append(z if out==[] or np.hypot(*(out[-1][-1]-z[0]))<np.hypot(*(out[-1][-1]-z[-1])) else z[::-1])
    o=np.concatenate(out)-[cx,cy]; print(f'{N} teeth: {len(q)} arcs, largest gap between two of them {gap:.5f} in; outside {2*np.hypot(*o.T).max():.3f} across, bottom {2*np.hypot(*o.T).min():.3f}'); return o
def inside(poly,p):
    a,b=poly,np.roll(poly,-1,0); r=np.zeros(len(p),bool)
    for i in range(0,len(p)):
        x,y=p[i]; c=(a[:,1]>y)!=(b[:,1]>y); r[i]=(x<(b[c,0]-a[c,0])*(y-a[c,1])/(b[c,1]-a[c,1])+a[c,0]).sum()%2
    return r
def rot(o,g): g=math.radians(g); return o@np.array([[math.cos(g),math.sin(g)],[-math.sin(g),math.cos(g)]])
A,B=wheel(4.5,6,30),wheel(10.5,6,18); bad=0; near=9
for k in range(61):
    t=12*k/60; a=rot(A,t); b=rot(B,-t*30/18)+[6,0]; p=a[(a[:,0]>3.2)&(abs(a[:,1])<1.8)]; q=b[(b[:,0]<4.4)&(abs(b[:,1])<1.8)]
    bad+=inside(b,p).sum()+inside(a,q).sum(); near=min(near,np.sqrt(((p[:,None]-q[None])**2).sum(2)).min())
print(f'turned through one tooth in 60 steps: {bad} points inside the other wheel, nearest {near:.4f} in')
