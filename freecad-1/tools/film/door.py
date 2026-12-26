#!/usr/bin/env python3
"""door.py - the garage door as circles: a slab that hangs on two arms. x goes into the garage, y goes up, the door's outer lower corner is at 0,0 when shut."""
import math
LOCK=0.15
L,T=2.13,0.05            # height and thickness of the door
OPEN,HT,CEIL=2.18,0.05,2.44   # lower edge and thickness of the board over the door, ceiling
def solve(A,B,C,D,n=90,step=1.0,stop=0.0):
    """A,B on the door (in from the outer face, up from the lower edge), C,D on the frame. Follows the door as it tips from 90 degrees down to stop. Gives [(angle, x, y of the corner)] or None if it locks."""
    a=math.hypot(A[0]-C[0],A[1]-C[1]); b=math.hypot(B[0]-D[0],B[1]-D[1]); x=y=0.0; out=[(0.0,0.0,0.0)]
    k=0; q=0.0
    while q<90-stop-1e-9:
        q=min(q+step,90-stop); c,s=math.cos(math.radians(q)),math.sin(math.radians(q))
        r=lambda p:(p[0]*c+p[1]*s,-p[0]*s+p[1]*c)     # the door turns clockwise: its top goes in
        ra,rb=r(A),r(B)
        P=(C[0]-ra[0],C[1]-ra[1]); Q=(D[0]-rb[0],D[1]-rb[1])   # the corner lies on a circle a round P and b round Q
        d=math.hypot(Q[0]-P[0],Q[1]-P[1])
        if d<1e-9 or d>a+b or d<abs(a-b): return None
        u=(a*a-b*b+d*d)/(2*d); h2=a*a-u*u
        if h2<0: return None
        h=math.sqrt(h2); e=((Q[0]-P[0])/d,(Q[1]-P[1])/d)
        S=[(P[0]+u*e[0]+g*h*e[1],P[1]+u*e[1]-g*h*e[0]) for g in(1,-1)]
        n_=min(S,key=lambda p:math.hypot(p[0]-x,p[1]-y))
        if math.hypot(n_[0]-x,n_[1]-y)>0.2*step or h/min(a,b)<LOCK: return None   # jumped, or the two arms pull almost in line
        x,y=n_; out.append((q,x,y))
    return out
def pt(pose,p):
    q,x,y=pose; c,s=math.cos(math.radians(q)),math.sin(math.radians(q)); return (x+p[0]*c+p[1]*s,y-p[0]*s+p[1]*c)
def seg_rect(p,q,r,m=0.0):
    """does the line p-q touch the rectangle x0,x1,y0,y1 widened by m"""
    x0,x1,y0,y1=r[0]-m,r[1]+m,r[2]-m,r[3]+m; t0,t1=0.0,1.0; dx,dy=q[0]-p[0],q[1]-p[1]
    for a,b in((-dx,p[0]-x0),(dx,x1-p[0]),(-dy,p[1]-y0),(dy,y1-p[1])):
        if abs(a)<1e-12:
            if b<0: return False
        else:
            t=b/a
            if a<0: t0=max(t0,t)
            else: t1=min(t1,t)
    return t0<=t1
HEAD=(0.0,HT,OPEN,CEIL)
def check(A,B,C,D,poses,arm=0.025):
    """least room to header and ceiling, and whether an arm meets the header"""
    room=9; ok=True; top=0
    for k in poses:
        cs=[pt(k,p) for p in((0,0),(0,L),(T,L),(T,0))]
        top=max(top,max(c[1] for c in cs))
        for i in range(4):
            if seg_rect(cs[i],cs[(i+1)%4],HEAD): ok=False
        for p,f in((A,C),(B,D)):
            if seg_rect(pt(k,p),f,HEAD,arm): ok=False
        if min(c[1] for c in cs)<-0.012: ok=False
    return ok,top
def reach(poses,h=9): return min((x,y,q) for q,x,y in poses if y<h)
