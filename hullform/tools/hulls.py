"""hulls.py - our own plain test hulls. Heights are upward, as on the screen. The first row group of each is the stem, seen from the side: its distances run forward."""
import math
def box(L,b,h,k,e=.001): S=[(0,h,0,0),(0,k,0,1),(0,k,0,1)]; B=[(b,h,0,0),(b,k,0,1),(0,k,0,1)]; return [(-e,S),(0,B),(L,B)]
def drum(L,R):
    a=[math.radians(30*i) for i in range(4)]; P=[(R*math.cos(t),-R*math.sin(t)) for t in a]; r=[(R,0,0,0)]
    for i in 1,2,3: zc=-R/math.cos(math.radians(15))*math.sin(a[i]-math.radians(15)); r.append((P[i][0],P[i][1],0,(zc-P[i][1])/(P[i-1][1]-P[i][1])))
    return [(-.001,[(0,z,0,v) for y,z,s,v in r]),(0,r),(L,r)]
def punt():
    f=lambda w,c,k:[(w,.35,0,0),(c,k,0,1),(0,k,0,1)]
    return [(-.001,[(0,.35,0,0),(0,.2,0,1),(0,.2,0,1)]),(0,f(.35,.3,.2)),(1,f(.42,.36,-.1)),(2.5,f(.45,.39,-.1)),(4,f(.42,.36,-.1)),(5,f(.35,.3,.2))]
def dinghy():
    f=lambda g,h,b,z,k:[(g,h,0,0),(b,z,0,.5),(0,k,0,.1)]
    return [(0,[(.3,.55,0,0),(.1,.15,0,.5),(0,-.05,0,.5)]),(.5,f(.36,.5,.22,.08,-.1)),(1,f(.52,.46,.4,.02,-.12)),(1.75,f(.6,.42,.5,0,-.13)),(2.5,f(.55,.42,.44,.04,-.1)),(3,f(.45,.44,.34,.1,0))]
def step():
    f=lambda k:[(.5,.3,0,0),(.5,k,0,1),(0,k,0,1)]
    return [(-.001,[(0,.3,0,0),(0,-.1,0,1),(0,-.1,0,1)]),(0,f(-.1)),(2,f(-.1)),(2.001,f(-.2)),(4,f(-.2))]
def cat():
    f=lambda k:[(1,.4,0,0),(.95,0,0,1),(.8,k,0,1),(.65,0,0,1),(.6,.4,0,1)]
    return [(0,[(.2,.4,0,0),(.1,0,0,1),(0,-.1,0,1),(0,0,0,1),(0,.4,0,1)]),(1,f(-.2)),(3,f(-.2)),(4,f(-.1))]
def curves():
    f=lambda s,v,s2,v2:[(.5,.3,0,0),(.4,0,s,v),(0,-.2,s2,v2)]
    return [(0,[(.2,.3,0,0),(.1,0,0,1),(0,-.2,0,1)]),(1,f(0,1,0,1)),(2,f(0,.5,0,.5)),(3,f(.1,.5,0,.5)),(4,f(-.1,.5,.05,0)),(5,f(0,0,0,0)),(6,f(0,1.2,0,-.2))]
def two(): return [(0,[(.2,.3,0,0),(0,-.2,0,1)]),(1,[(.4,.3,0,0),(0,-.2,0,.5)]),(2,[(.4,.3,0,0),(0,-.2,0,0)])]
ALL=dict(BOX=box(4,.5,.3,-.2),TROUGH=drum(3,.5),PUNT=punt(),DINGHY1=dinghy(),STEP=step(),CAT=cat(),CURVES=curves(),TWOLINES=two())
