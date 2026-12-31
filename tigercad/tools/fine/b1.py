from drv import *
def line(x0=0,y0=0,x1=100,y1=50): 
    if x0 or y0: O(x0,y0)
    L(x1,y1)
def st(*s):
    def f():
        style(*s)
        line()
    return f
def arc(cx,cy,x0,y0,x1,y1): O(cx,cy); P(x0,y0); P(x1,y1); key("a"); time.sleep(.3)
def arc3(x0,y0,x1,y1,x2,y2): O(x0,y0); P(x1,y1); P(x2,y2); menu("d","3"); time.sleep(.3)
def pr(a,b,s):
    def f():
        params(a,b); style(*s)
        line()
    return f
def cst(*s):
    def f():
        style(*s)
        circle(80)
    return f
def ast(*s):
    def f():
        style(*s)
        arc(0,0,100,0,0,100)
    return f
def con(f):
    def g():
        menu("s","c")
        try: f()
        finally: menu("s","c")
    return g
J = {
 "empty": lambda: None,
 "line-reversed": lambda: line(100,50,0,0),
 "line-horizontal": lambda: line(0,0,100,0), "line-vertical": lambda: line(0,0,0,100),
 "line-negative": lambda: line(-300,-200,-100,-150),
 "line-fraction": lambda: line(0.125,-0.333333,12.345678,98.7654321),
 "line-tiny": lambda: line(0,0,0.001,0.0005), "line-huge": lambda: line(0,0,1000000,500000),
 "line-polar-30deg": lambda: (key("x"), wait("Input"), typ("p100 30"), key("Return"), main(), key("l")),
 "two-lines": lambda: (line(), O(0,20), L(100,70)), "two-lines-swapped": lambda: (O(0,20), L(100,70), O(0,0), L(100,50)),
 "line-arrow-start": st(1,0,2,0), "line-arrow-end-only": st(1,0,0,2), "line-arrows-both": st(1,0,2,2),
 "line-bullet-end": st(1,0,0,1), "line-bullets-both": st(1,0,1,1), "line-bullet-to-arrow": st(1,0,1,2),
 "line-thick-dashed": st(2,1,0,0), "line-thin-chain": st(0,2,0,0), "line-thick-chain-arrow": st(2,2,0,2),
 "line-arrow-length-10": pr(10,None,(1,0,0,2)), "line-arrow-length-20": pr(20,None,(1,0,0,2)),
 "line-bullet-diameter-5": pr(None,5,(1,0,1,0)), "line-bullet-diameter-10": pr(None,10,(1,0,1,0)),
 "parameters-only": lambda: (params(7,9), line()),
 "circle-d80": lambda: circle(80), "circle-moved": lambda: (O(150,-75), circle(80)), "circle-tiny": lambda: circle(0.001), "circle-huge": lambda: circle(1000000),
 "circle-dashed": cst(1,1,0,0), "circle-thick": cst(2,0,0,0), "circle-arrow-end": cst(1,0,0,2),
 "circle-construction": con(lambda: circle(80)),
 "circles-concentric": lambda: (circle(40), circle(80), circle(120)),
 "arc-0-90": lambda: arc(0,0,100,0,0,100), "arc-90-0": lambda: arc(0,0,0,100,100,0),
 "arc-315-45": lambda: arc(0,0,100,-100,100,100), "arc-180-270": lambda: arc(0,0,-100,0,0,-100),
 "arc-end-far": lambda: arc(0,0,100,0,0,250), "arc-full-turn": lambda: arc(0,0,100,0,100,0),
 "arc-3point-clockwise": lambda: arc3(0,0,50,50,100,0), "arc-3point-anticlockwise": lambda: arc3(0,0,50,-50,100,0), "arc-3point-major": lambda: arc3(0,0,50,120,100,0),
 "semicircle-up": lambda: (O(100,0), P(0,0), menu("d","s")), "semicircle-down": lambda: (O(0,0), P(100,0), menu("d","s")), "semicircle-sloped": lambda: (O(0,0), P(60,80), menu("d","s")),
 "arc-arrow-end": ast(1,0,0,2), "arc-arrow-start": ast(1,0,2,0), "arc-dashed": ast(1,1,0,0), "arc-chain-thick": ast(2,2,0,0), "arc-bullets-both": ast(1,0,1,1),
 "arc-construction": con(lambda: arc(0,0,100,0,0,100)), "line-construction-dashed": con(st(1,1,0,0)),
 "rectangle-100x50": lambda: (P(100,50), key("r")), "rectangle-negative": lambda: (P(-100,-50), key("r")), "rectangle-moved": lambda: (O(30,20), P(130,70), key("r")),
}
if __name__ == "__main__": run(J)
