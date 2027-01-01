from dl import *
from b6 import numeric
D_ = {}
def d(n):
    def w(f): D_[n] = f; return f
    return w
@d("ellipse-rotated-30")
def f(): draw(ELL, "80,60,80,40"); numeric((30, 30, 130, 90), A=30)
@d("arc-rotated-30")
def f(): draw(ARC, "60,40,40,0,90"); numeric((50, 30, 110, 90), A=30)
@d("text-rotated-30")
def f(): text(40, 60, "ABC abc 123"); numeric((30, 50, 110, 80), A=30)
@d("part-from-file")
def f():
    M(120, 81, 240, 94, wait=2); field(600, 200, "BOX"); at(355, 258, 1, 3); shot("opened-part")
    partname(); DB(100, 60, 2.5)
