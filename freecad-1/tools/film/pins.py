#!/usr/bin/env python3
"""pins.py - arm A runs beside the door, arm B outside it. Does arm B ever cross the bolt that holds arm A to the wall, or arm A the bolt that holds arm B to the door? Both arms are 0.06 wide, so the middle of a bolt has to stay more than about 0.04 from an arm's middle line."""
import math,door
def d(q,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/(dx*dx+dy*dy))); return math.hypot(q[0]-a[0]-t*dx,q[1]-a[1]-t*dy)
A,B,D=(.025,.45),(.025,1.85),(.85,1.10)
for n,cy,over in((1,1.70,.03),(2,1.25,.48),(2.5,1.25,.03)):
    C=(.025,cy); P=door.solve(A,B,C,D,step=.25); r=[]
    for k in P:
        a,b=door.pt(k,A),door.pt(k,B); l=math.dist(a,C); e=(C[0]+(C[0]-a[0])/l*over,C[1]+(C[1]-a[1])/l*over); r.append((d(C,b,D),d(b,a,e),k[0]))
    print(n,'wall bolt to arm B %.3f at %.0f deg'%min((x[0],x[2]) for x in r),'| door bolt to arm A %.3f at %.0f deg'%min((x[1],x[2]) for x in r))
