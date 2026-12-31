from md import *
J={}
def j(name,*steps): J[name]=lambda: [f() for f in steps]
def L(t,*a): return lambda: (tool(t),D(*a))
R=lambda: rect()
def f(g,*a): return lambda: g(*a)
# one of each object
j('empty')
j('line-ortho',L('ortho',1,1,3,1)); j('line-ortho-down',L('ortho',1,1,1,3)); j('line-ortho-back',L('ortho',3,1,1,1))
j('line',L('line',1,1,3,2)); j('line-back',L('line',3,2,1,1)); j('line-up',L('line',1,2,3,1)); j('line-level',L('line',1,1,3,1))
j('line-moved',L('line',2,3,4,4)); j('line-short',L('line',1,1,1.0625,1)); j('line-long',L('line',.125,.125,7.875,5.75))
j('rect',R); j('rect-odd',f(rect,1.125,1.25,2.0625,1.9375)); j('rect-corner',f(rect,0,0,1,1)); j('rect-square',f(rect,1,1,2,2)); j('rect-flat',f(rect,1,1,3,1))
j('rect-reverse',f(rect,3,2,1,1))
j('rrect-p',L('rrect',1,1,3,2)); j('rrect-p-small',L('rrect',1,1,2,1.5))
j('rrect-c',lambda:tool('rrect',1),L('rrect',1,1,3,2)); j('rrect-c-small',lambda:tool('rrect',1),L('rrect',1,1,2,1.5))
j('circle-d',L('circle',1,2,3,2)); j('circle-r',lambda:tool('circle',1),L('circle',2,2,3,2)); j('circle-d-slant',L('circle',1,1,2,2)); j('circle-r-down',lambda:tool('circle',1),L('circle',2,2,2,3))
j('oval',L('oval',1,1,3,2)); j('oval-tall',L('oval',1,1,2,3))
def arc(sx,sy,*via):
    def g():
        tool('arc'); move(*P(2.5,2.5)); down(); move(*P(sx,sy),.3); up()
        for q in via: move(*P(*q),.25)
        down(); up(); s(.4)
    return g
E,N,WW,S=(3.5,2.5),(2.5,1.5),(1.5,2.5),(2.5,3.5)
import math
def ring(a,b,n=8): return [(2.5+math.cos(math.radians(a+(b-a)*i/n)),2.5-math.sin(math.radians(a+(b-a)*i/n))) for i in range(1,n+1)]
j('arc-e-n',arc(*E,*ring(0,90))); j('arc-n-w',arc(*N,*ring(90,180))); j('arc-w-s',arc(*WW,*ring(180,270))); j('arc-s-e',arc(*S,*ring(270,360)))
j('arc-n-e',arc(*N,*ring(90,0))); j('arc-half',arc(*E,*ring(0,180))); j('arc-270',arc(*E,*ring(0,270))); j('arc-across-zero',arc(*ring(-45,-45)[0],*ring(-45,45))); j('arc-45',arc(*E,*ring(0,45)))
j('arc-3pt',lambda:tool('arc',1),L('arc',1,2,2,1),lambda:C(3,2))
j('triangle',f(poly,[(1,1),(3,1),(2,2),(1,1)])); j('polygon-open',f(poly,[(1,1),(2,2),(3,1),(4,2)])); j('polygon-5',f(poly,[(2,1),(3,2),(2.5,3),(1.5,3),(1,2),(2,1)]))
def free():
    tool('free'); move(*P(1,2)); down()
    for i in range(1,25): move(*P(1+i/8,2-.5*math.sin(i/4)),.05)
    up(); s(.4)
j('free',free)
