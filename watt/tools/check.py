# hand check of WATT's figures from its link lengths alone (four-bar, crank J1-J2, rocker J3-J4, point J5 on the coupler)
from math import *
J1=(37.147,-143.734); J3=(129.298,-141.980)
L12,L24,L34,L25,L45=234.054,83.670,230.090,86.969,42.982
J2s=(-2.534,86.932); J4s=(-41.074,12.666); P0=(0,0); TH=radians(-83.486); T=1.0
def circ(a,ra,b,rb):
    d=dist(a,b); x=(ra*ra-rb*rb+d*d)/(2*d); h=sqrt(ra*ra-x*x); ex,ey=(b[0]-a[0])/d,(b[1]-a[1])/d
    m=(a[0]+x*ex,a[1]+x*ey); return [(m[0]-h*ey,m[1]+h*ex),(m[0]+h*ey,m[1]-h*ex)]
th0=atan2(J2s[1]-J1[1],J2s[0]-J1[0])
side=lambda a,b,p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
s0=side(J2s,J4s,P0); sb=side(J2s,J3,J4s)
def pos(t):
    th=th0+TH*t; J2=(J1[0]+L12*cos(th),J1[1]+L12*sin(th))
    J4=[p for p in circ(J2,L24,J3,L34) if side(J2,J3,p)*sb>0][0]
    P=[p for p in circ(J2,L25,J4,L45) if side(J2,J4,p)*s0>0][0]
    return J2,J4,P
def ang(a,b): return atan2(b[1]-a[1],b[0]-a[0])
def vel(t,h=1e-4):
    a,b=pos(max(t-h,0))[2],pos(min(t+h,1))[2]; return dist(a,b)/(min(t+h,1)-max(t-h,0))
def acc(t,h=1e-3):
    t=min(max(t,h),1-h); a,b,c=[pos(t+k*h)[2] for k in(-1,0,1)]
    return hypot(a[0]-2*b[0]+c[0],a[1]-2*b[1]+c[1])/h/h
def length(t,n=4000):
    q=[pos(t*i/n)[2] for i in range(n+1)]; return sum(dist(q[i],q[i+1]) for i in range(n))
def trans(t):
    J2,J4,_=pos(t); a=acos((L24**2+L34**2-dist(J2,J3)**2)/(2*L24*L34)); d=degrees(a); return min(d,180-d)
def turn(i,a,b,t,n=400):
    s=0;prev=None
    for k in range(n+1):
        p=pos(t*k/n); x=ang(p[a] if a is not None else J3,p[b])
        if prev is not None: s+=(x-prev+pi)%(2*pi)-pi
        prev=x
    return degrees(s)
print('start P',[round(v,3) for v in pos(0)[2]],'end P',[round(v,3) for v in pos(1)[2]])
print('crank rpm',degrees(TH)/T/6,'path length',length(1),'at t=0.647',length(0.647))
for t in (0,0.647,1):
    print('t',t,'speed m/s',vel(t)/1000,'accel m/s2',acc(t)/1000,'transmission deg',trans(t))
print('rocker J3-J4 turn at 0.647',turn(0,None,1,0.647),'at 1',turn(0,None,1,1))
print('coupler J2-J4 turn at 0.647',turn(0,0,1,0.647),'at 1',turn(0,0,1,1))
print('--- candidates for the velocity, acceleration and ratio graphs')
def d1(f,t,h=1e-4):
    a,b=max(t-h,0),min(t+h,1); return (f(b)-f(a))/(b-a)
w2=abs(TH)
for t in (0,0.647,1):
    v4=hypot(d1(lambda s:pos(s)[1][0],t),d1(lambda s:pos(s)[1][1],t))
    w3=d1(lambda s:ang(pos(s)[0],pos(s)[1]),t); w4=d1(lambda s:ang(J3,pos(s)[1]),t)
    print(t,'J4 speed',v4/1000,'J2 speed',w2*L12/1000,'coupler/crank',w3/TH,'rocker/crank',w4/TH,'P speed/crank-pin speed',vel(t)/(w2*L12))
