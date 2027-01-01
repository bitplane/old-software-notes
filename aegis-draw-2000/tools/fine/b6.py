from dl import *
D_ = {}
def d(n):
    def w(f): D_[n] = f; return f
    return w
def shapes():
    draw(RECT, "20,20,40,30"); draw(CIRC, "40,35,10")
def grouped():
    shapes(); group("BOX", 10, 10, 70, 60)
def twice():
    grouped(); partname(); DB(100, 50, 2.5)
def numeric(bx, X2=None, Y2=None, W=None, H=None, A=None):
    M(220, 184, wait=1); box(*bx)
    for v, p in ((X2, (212, 150)), (Y2, (423, 150)), (W, (212, 163)), (H, (423, 163)), (A, (212, 177))):
        if v is not None: field(p[0], p[1], str(v)); ret(.5)
    shot("num"); at(160, 200, 1, 3)
def mirror(x0, y0, x1, y1, X, Y):
    M(220, 158, wait=1); C(x0, y0, .8); C(x1, y1, .8); C(X, Y, 2.5)
@d("part-one")
def f(): grouped()
@d("part-twice")
def f(): twice()
@d("part-rotated-30")
def f(): twice(); numeric((45, 5, 95, 45), A=30)
@d("part-width-doubled")
def f(): twice(); numeric((45, 5, 95, 45), W=100)
@d("part-mirrored")
def f(): twice(); mirror(45, 5, 95, 45, 120, 25)
@d("part-nested")
def f():
    grouped(); draw(LINE, "20,60,40,0"); group("OUTER", 10, 10, 80, 70)
def two():
    draw(LINE, "20,30,80,0"); draw(LINE, "20,60,80,0")
@d("two-lines")
def f(): two()
@d("two-lines-erased")
def f(): two(); edit(4); DB(60, 60, 2.5)
@d("line-moved")
def f(): draw(LINE, "20,30,80,0"); edit(1); C(60, 30, 1.2); C(60, 60, 2.5)
@d("rect-base")
def f(): draw(RECT, "40,30,60,40")
@d("rect-rotated-30")
def f(): draw(RECT, "40,30,60,40"); numeric((30, 20, 110, 80), A=30)
@d("rect-mirrored")
def f(): draw(RECT, "20,30,40,30"); draw(LINE, "20,30,40,45"); mirror(10, 20, 70, 70, 90, 45)
@d("line-cloned")
def f(): draw(LINE, "20,30,80,0"); edit(3); C(60, 30, 1.2); C(60, 60, 2.5)
@d("many-objects-300")
def f():
    draw(RECT, "5,5,4,3"); array((0, 0, 15, 15), 8, 0, 19); array((0, 0, 165, 15), 0, 7, 14)
