from jobs import *
J.clear()
import jobs3; K=dict(J); J.clear()
from jobs3 import A,B,sel,c,mv,tri,q,fl
def rs(x1,y1,*pts):
    "Cmd-R, press on a handle and lead it round by steps"
    def g():
        cmd('r'); move(*P(x1,y1),.15); down()
        for a in pts: move(*P(*a),.25)
        up(); s(.5)
    return g
def circ(cx,cy,r,a,b,n): return [(cx+r*math.cos(math.radians(a+(b-a)*i/n)),cy+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(1,n+1)]
j('resize-handle',f(rect,1,1,3,2),lambda:(tool('arrow'),drag(35+216,40+144,35+288,40+216)))
def polyopen(how):
    def g():
        tool('poly'); D(1,1,2,2); C(3,1); C(4,2); how()
    return g
def optdbl():
    tool('poly'); D(1,1,2,2); C(3,1); x('keydown','Super_L'); s(.1); dbl(*P(4,2)); x('keyup','Super_L')
j('try-open-option',optdbl)
def ink(col,row): x('keydown','Super_L'); s(.1); fill(col,row); x('keyup','Super_L'); s(.2)
j('ink-gray',f(line,'w6'),f(ink,0,5),R); j('ink-slant',f(line,'w8'),f(ink,2,1),R); j('ink-none',f(line,'w6'),f(ink,0,0),R)
def patt():
    fill(2,1); rect(); menu(252,290,28+15*17); s(.8)
    click(385,50,.3); click(305,135,.3); shot('pat'); click(87,91,.8)
j('pattern-edited',patt); j('pattern-not-edited',f(fill,2,1),R)
def size(c,r): return lambda:(layout(16),s(.5),click(306+12*c,52+15*r,.4),shot('size%d%d'%(c,r)),click(87,119,1))
j('size-2x1',size(1,0),R); j('size-1x2',size(0,1),R); j('size-6x5',size(5,4),R)
j('size-2x2-far',size(1,1),c('3'),lambda:rect(5,1.5,6,2))
# drag a handle of a selected object: from the centre of the handle
j('resize-by-handle',R,lambda:(move(*P(2,2.5)),tool('arrow'),click(*P(2,1),.4),drag(35+215,40+143,35+287,40+215)))
j('radius-dragged',L('rrect',1,1,3,2),lambda:(tool('arrow'),D(1.61,1.5,1.36,1.5)))
def splitp():
    poly([(1,1),(3,1),(2,3),(1,1)]); edit(13); s(.5); shot('split'); D(3,1,4,2)
j('poly-split-handle',splitp)
def dist():
    A(); rect(3,2,3.5,2.5); rect(5,1,5.25,1.25); tool('line'); D(1,4,6,4); sel(); arrange(18); s(.8); shot('dist')
j('distributed',dist)
j('poly-corner-dragged',lambda:poly([(1,1),(3,1),(2,2),(1,1)]),lambda:(tool('arrow'),D(3,1,4,.5)))
def radius(x2):
    def g(): click(*P(2,1),.4); move(144,148,.3); im=grab(); drag(144,148,144+x2,148+x2)
    return g
j('radius-dragged',L('rrect',1,1,3,2),lambda:tool('arrow'),radius(9))
def splitq():
    poly([(1,1),(3,1),(2,3),(1,1)]); edit(13); s(.4); C(3,1,.6); shot('split'); D(3,1,4,1.5); shot('split2')
j('poly-split-handle',splitq)
def dist():
    A(); rect(3,2,3.5,2.5); rect(5,1,5.25,1.25); tool('line'); D(1,4,6,4); sel(); arrange(18); s(.6); C(3,4,1.2); shot('dist')
j('distributed',dist); j('not-distributed',lambda:(A(),rect(3,2,3.5,2.5),rect(5,1,5.25,1.25),tool('line'),D(1,4,6,4)))
def corner(): poly([(1,1),(3,1),(2,2),(1,1)]); tool('arrow'); click(*P(2,1),.5); drag(35+215,40+72,35+287,40+36)
j('poly-corner-dragged',corner)
def splitq():
    poly([(1,1),(3,1),(2,3),(1,1)]); edit(13); s(.4); click(250,112,.6); shot('split'); tool('arrow'); click(*P(2,1),.5); drag(250,112,322,112); shot('split2')
j('poly-split-handle',splitq)
