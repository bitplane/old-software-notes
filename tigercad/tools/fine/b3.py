from drv import *
def lin(p, q, label, on=None, line=None, extra="", par=None):
    """line p-q (or another one), dimension from p to q along the line, picked at 'on'"""
    def f():
        if par: params(*par)
        a, b = line or (p, q)
        O(*a); L(*b); key("Escape")
        O(*p); pick(a[0]+(b[0]-a[0])*.3, a[1]+(b[1]-a[1])*.3); P(*q); dim("l", extra); paste(*label)
    return f
def rad(d, label, dia=False, extra="", c=(0,0), par=None):
    def f():
        if par: params(*par)
        O(*c); circle(d); r=d/2; pick(c[0]+r*.8, c[1]+r*.6); dim("r", extra, dia); paste(*label)
    return f
def arcrad(label):
    def f(): O(0,0); P(150,0); P(0,150); key("a"); time.sleep(.3); key("Escape"); pick(120,90); dim("r"); paste(*label)
    return f
def ang(a, b, label, extra="", swap=False):
    def f():
        O(0,0); L(*a); O(0,0); L(*b); key("Escape")
        for p in ((b,a) if swap else (a,b)): pick(p[0]*.6, p[1]*.6)
        dim("a", extra); paste(*label)
    return f
J = {
 "dim-horizontal": lin((0,0),(200,0),(100,60)), "dim-horizontal-swapped": lin((200,0),(0,0),(100,60),line=((0,0),(200,0))), "dim-label-below": lin((0,0),(200,0),(100,-60)), "dim-label-outside": lin((0,0),(200,0),(280,60)),
 "dim-vertical": lin((0,0),(0,200),(-60,100)), "dim-sloped": lin((0,0),(200,150),(60,140)),
 "dim-sloped-measured-flat": lambda: (O(0,-50), L(200,-50), O(0,0), L(200,150), key("Escape"), O(0,0), pick(60,-50), P(200,150), dim("l"), paste(100,200)),
 "dim-fraction": lin((0,0),(123.4567,0),(60,60)), "dim-short": lin((0,0),(20,0),(10,60),line=((0,0),(200,0))),
 "dim-extra-text": lin((0,0),(200,0),(100,60),extra="TYP"), "dim-extra-long": lin((0,0),(200,0),(100,60),extra="both sides, +0.1 -0.2"),
 "dim-arrow-length-10": lin((0,0),(200,0),(100,60),par=(10,None)), "dim-arrow-length-20": lin((0,0),(200,0),(100,60),par=(20,None)),
 "dim-angle-90": ang((200,0),(0,200),(130,130)), "dim-angle-45": ang((200,0),(150,150),(180,80)), "dim-angle-45-swapped": ang((200,0),(150,150),(180,80),swap=True), "dim-angle-45-other-side": ang((200,0),(150,150),(-180,-60)), "dim-angle-120": ang((200,0),(-100,173.205081),(120,180)), "dim-angle-extra-text": ang((200,0),(0,200),(130,130),extra="REF"),
 "dim-radius": rad(200,(150,120)), "dim-radius-inside": rad(200,(30,20)), "dim-radius-extra-text": rad(200,(150,120),extra="MAX"), "dim-radius-moved": rad(200,(250,120),c=(100,0)), "dim-arc-radius": arcrad((180,150)),
 "dim-diameter": rad(200,(150,120),True), "dim-diameter-extra-text": rad(200,(150,120),True,"4 OFF"),
 "dim-two": lambda: (lin((0,0),(200,0),(100,60))(), lin((200,0),(200,150),(260,75))()),
}
if __name__ == "__main__": run(J)
