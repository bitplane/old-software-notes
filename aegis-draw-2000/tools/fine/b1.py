from dl import *
D_ = {}
def d(n): 
    def w(f): D_[n] = f; return f
    return w
def simple(n, t, s): D_[n] = lambda: draw(t, s)
simple("line-base", LINE, "20,30,80,0")
simple("rect", RECT, "20,20,60,40")
simple("polygon-open", POLY, "20,20,60,80,100,20")
simple("polygon-closed", POLY, "20,20,60,80,100,20,20,20")
simple("circle", CIRC, "60,60,30")
simple("arc-0-90", ARC, "60,40,40,0,90")
simple("arc-90-0", ARC, "60,40,40,90,0")
simple("arc-300-60", ARC, "60,60,40,300,60")
simple("ellipse-wide", ELL, "80,60,80,40")
simple("ellipse-tall", ELL, "80,60,40,80")
simple("dim-horizontal", DIM, "20,30,80,0")
simple("dim-vertical", DIM, "40,20,80,90")
simple("dim-diagonal", DIM, "20,20,100,30")
@d("freehand")
def f():
    tool(FREE); mv(*sp(20, 20)); x("mousedown", 1); nap(.4)
    for X, Y in [(30, 50), (45, 70), (60, 55), (75, 30), (90, 45), (105, 80), (120, 60)]:
        mv(*sp(X, Y)); nap(.15)
    x("mouseup", 1); nap(1)
@d("text-base")
def f():
    tool(TEXT); C(20, 60); typ("ABC abc 123"); ret(1.5)
