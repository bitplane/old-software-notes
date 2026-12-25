#!/usr/bin/env python3
"""sums.py - checks the sizes of the lampshade: is the bulb hidden from every eye, and do people see each other? Inches, measured from the bulb's middle."""
import math,random
U=50; SEAT,LOW,TALL=18,27.48,33.86      # seat, 5th percentile women, 95th percentile men, eye above the seat
FLOOR=-60; low,tall=-15,-8                 # eyes in the drawing: 45 and 52 above the floor
print(f'eyes above the floor: {SEAT+LOW:.1f} to {SEAT+TALL:.1f}; in the drawing {low-FLOOR} to {tall-FLOOR}')
print('plain sum: bottom of the bulb -1, eye -15: 14 inches in 24. The edge is 8 out, a third: %.2f. So the edge goes %.2f below the bulb, %.2f below its middle'%(14/3,14/3,1+14/3))
def ring(r,y,n=16): return [(-r*math.cos(2*math.pi*i/n),y,r*math.sin(2*math.pi*i/n)) for i in range(n)]
def shade(edge,n=16):
    a,b=ring(3,6,n),ring(8,edge,n); t=[]
    for i in range(n): j=(i+1)%n; t+=[(a[i],a[j],b[j]),(a[i],b[j],b[i]),((0,6,0),a[i],a[j])]
    return t
sub=lambda a,b:tuple(x-y for x,y in zip(a,b)); dot=lambda a,b:sum(x*y for x,y in zip(a,b)); cr=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def hit(o,p,T):
    d=sub(p,o)
    for a,b,c in T:
        e,f=sub(b,a),sub(c,a); h=cr(d,f); k=dot(e,h)
        if abs(k)<1e-12: continue
        s=sub(o,a); u=dot(s,h)/k; q=cr(s,e); v=dot(d,q)/k; t=dot(f,q)/k
        if u>=-1e-9 and v>=-1e-9 and u+v<=1+1e-9 and 1e-9<t<.999: return True
    return False
def seen(D,y,edge,turn=0):
    "share of the points on the bulb's near side that the eye sees"
    T=shade(edge); o=(-D*math.cos(turn),y,D*math.sin(turn)); n=k=0; random.seed(1)
    for _ in range(600):
        z=random.uniform(-1,1); a=random.uniform(0,2*math.pi); s=math.sqrt(1-z*z); p=(s*math.cos(a),z,s*math.sin(a))
        if dot(p,sub(o,p))<=0: continue
        n+=1; k+=not hit(o,p,T)
    return k/n
for edge in(-3,-5,-5.5,-6):
    print(f'edge {edge}: '+', '.join(f'{nm} sees {100*max(seen(D,y,edge,math.radians(t)) for t in(0,5.6,11.25)):.0f} %' for nm,D,y in(('low eye',24,low),('lowest of the table, 45.5',24,-14.5),('tall eye',24,tall),('low eye 4 in nearer',20,low))))
s=1/math.sqrt(1+(14.5/24)**2)
def need(D,y,r=1,R=8):
    "exact height of the tangent under the bulb where the edge is"
    th=math.atan2(-y,D)-math.asin(r/math.hypot(D,y)); return y+math.tan(th)*(D-R)
print('tangent under the bulb at the edge: %.2f, so an edge at -6 has %.2f to spare'%(need(24,-15),need(24,-15)+6))
print('how near can the low eye come before it sees the bulb: %.1f in from the middle'%next(D/10 for D in range(240,80,-1) if need(D/10,-15)<-6))
print('eye: %.2f degrees down from level, %.2f in = %.1f units away'%(math.degrees(math.atan2(15,24)),math.hypot(15,24),U*math.hypot(15,24)))
print('edge above table %g, above the floor %g, above the tall eyes %g, bulb above floor %g'%(30-6-0,60-6,60-6-52,60))
print('stools: seat edge %g to %g from the middle, table edge 20'%(26-7,26+7))
