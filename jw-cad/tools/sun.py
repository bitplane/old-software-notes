"""sun.py - our own sums for the shadow of a shed, to check the program's: solar time, no refraction"""
import math
import numpy as np
def sun(h,lat=36.0,dec=-23.45):
    """height of the sun and its direction, clockwise from north, in degrees; h is solar time in hours"""
    t=math.radians(15*(h-12)); p,d=math.radians(lat),math.radians(dec)
    s=math.sin(p)*math.sin(d)+math.cos(p)*math.cos(d)*math.cos(t); a=math.asin(s)
    e=-math.cos(d)*math.sin(t); n=math.cos(p)*math.sin(d)-math.sin(p)*math.cos(d)*math.cos(t)
    return math.degrees(a),math.degrees(math.atan2(e,n))%360
def off(h,z,lat=36.0,dec=-23.45):
    """how far east and north the shadow of a point z high falls"""
    a,b=sun(h,lat,dec); l=z/math.tan(math.radians(a)); return -l*math.sin(math.radians(b)),-l*math.cos(math.radians(b))
def hull(P):
    P=sorted(set(P)); c=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); out=[]
    for Q in(P,P[::-1]):
        h=[]
        for p in Q:
            while len(h)>1 and c(h[-2],h[-1],p)<=0: h.pop()
            h.append(p)
        out+=h[:-1]
    return out
def hours(pts,X,Y,lat=36.0,dec=-23.45,t0=8,t1=16,step=1/60):
    """hours in shadow on the grid X,Y of a convex thing with corners pts (x,y,z), ground included"""
    T=np.zeros(X.shape); n=round((t1-t0)/step)
    for i in range(n):
        h=t0+(i+.5)*step; Q=[(x,y) for x,y,z in pts]
        for x,y,z in pts: a,b=off(h,z,lat,dec); Q.append((x+a,y+b))
        H=hull(Q); m=np.ones(X.shape,bool)
        for(x1,y1),(x2,y2) in zip(H,H[1:]+H[:1]): m&=(x2-x1)*(Y-y1)-(y2-y1)*(X-x1)>=0
        T+=m*step
    return T
if __name__=='__main__':
    for dec in(-23.45,0):
        for lat in(36,45):
            print(dec,lat,[(h,*[round(v,2) for v in sun(h,lat,dec)],*[round(v,3) for v in off(h,1,lat,dec)]) for h in(8,9,12,15,16)])
