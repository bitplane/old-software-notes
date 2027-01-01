from dl import *
D_ = {}
def d(n):
    def w(f): D_[n] = f; return f
    return w
BASE = "20,30,80,0"
def attr(n, setit, unset):
    def f():
        setit(); draw(LINE, BASE)
        return unset
    D_[n] = f
attr("line-color4", lambda: color(4), lambda: color(3))
attr("line-color11", lambda: color(11), lambda: color(3))
attr("line-pattern1", lambda: pattern(1), lambda: pattern(0))
attr("line-weight3", lambda: weight(3), lambda: weight(0))
attr("line-layer-b0", lambda: layer(1, 0), lambda: layer(0, 0))
attr("line-layer-p0", lambda: layer(15, 0), lambda: layer(0, 0))
@d("colors-all")
def f():
    for i in range(16):
        color(i); draw(LINE, f"20,{10 + 6 * i},80,0")
    return lambda: color(3)
@d("patterns-all")
def f():
    for i in range(9):
        pattern(i); draw(LINE, f"20,{15 + 10 * i},100,0")
    return lambda: pattern(0)
@d("weights-all")
def f():
    for i in range(4):
        weight(i); draw(LINE, f"20,{30 + 15 * i},100,0")
    return lambda: weight(0)
@d("layers-two")
def f():
    draw(LINE, BASE); layer(1, 0); draw(CIRC, "60,70,25")
    return lambda: layer(0, 0)
@d("layers-b0-hidden")
def f():
    draw(LINE, BASE); layer(1, 0); draw(CIRC, "60,70,25"); layer(0, 0)
    M(420, 157, wait=1.2); at(*cell(1, 0), 1, .4); at(335, 225, 1, 1.5)
    def back():
        M(420, 157, wait=1.2); at(*cell(1, 0), 1, .4); at(335, 225, 1, 1.5)
    return back
@d("layers-all")
def f():
    for i in range(16):
        layer(i, 0); draw(LINE, f"20,{10 + 6 * i},80,0")
    return lambda: layer(0, 0)
