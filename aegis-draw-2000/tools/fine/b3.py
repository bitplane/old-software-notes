from dl import *
D_ = {}
def d(n):
    def w(f): D_[n] = f; return f
    return w
def reset():
    filled(False); fillpat(0); color(3)
def fill(i):
    def f():
        fillpat(i); filled(True); draw(RECT, "20,20,80,60")
        return reset
    return f
for i in range(8): D_[f"rect-fill-{i}"] = fill(i)
@d("circle-filled")
def f():
    fillpat(0); filled(True); draw(CIRC, "60,60,30"); return reset
@d("polygon-filled")
def f():
    fillpat(0); filled(True); draw(POLY, "20,20,60,80,100,20,20,20"); return reset
@d("rect-fill-color6")
def f():
    color(6); fillpat(0); filled(True); draw(RECT, "20,20,80,60"); return reset
def two():
    fillpat(0); filled(True)
    color(5); draw(RECT, "20,20,60,50"); color(11); draw(RECT, "50,40,60,50")
@d("overlap")
def f():
    two(); return reset
@d("overlap-back")
def f():
    two(); filled(False)
    edit(7); DB(110, 65, 2.5)
    return reset
