from dl import *
D_ = {}
def d(n):
    def w(f): D_[n] = f; return f
    return w
def sheet(): fmt(0, 0, 168, 120, 1)
@d("scale-48")
def f():
    fmt(S=48); draw(LINE, "20,30,80,0"); return sheet
@d("sheet-336x240")
def f():
    fmt(W=336, H=240); draw(LINE, "20,30,80,0"); return sheet
@d("origin-negative")
def f():
    fmt(-100, -50, 200, 150); draw(LINE, "-80,-40,100,0"); draw(CIRC, "-40,30,20"); return sheet
@d("numbers-large")
def f():
    fmt(0, 0, 900000, 800000); draw(LINE, "1000,2000,900000,0"); draw(CIRC, "500000,400000,250000"); return sheet
@d("numbers-small")
def f():
    fmt(0, 0, 1, 0.75); draw(LINE, "0.125,0.25,0.5,0"); draw(CIRC, "0.5,0.5,0.001"); draw(RECT, "0.25,0.375,0.0625,0.03125"); return sheet
@d("numbers-fraction")
def f():
    draw(LINE, "20.125,33.3333,77.7777,12.5"); draw(CIRC, "84.1234,60.5678,22.2222")
