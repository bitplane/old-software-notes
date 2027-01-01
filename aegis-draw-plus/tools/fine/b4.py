from dp import *
def E(y, wait=2.0): M(180, y, wait=wait)          # Edit menu: Erase 168, Group 222, Mirror 248, Array 274, Numeric 302
def T2(i): M(255, 61 + round(26.6 * i), 440, 61 + round(26.6 * i), wait=1.5)  # Tools right column: 0 Drag .. 3 Eraser .. 6 Back
def box(a, b): C(*a, wait=1.0); D(*b, wait=3.0)
def pair():
    tool(2); C(20, 20); C(40, 40, wait=1.5); tool(6); C(60, 30); C(70, 30, wait=2.0)
def group(name, a=(10, 10), b=(80, 50)):
    E(222); box(a, b); field(226, 182, name); ret(4.0)
def place(p):
    tool(10); nap(1.0); shot("stock")
def numeric(a=(10, 10), b=(80, 60), angle=None, w=None, h=None):
    E(302); box(a, b)
    if w is not None: field(182, 259, str(w))
    if h is not None: field(373, 259, str(h))
    if angle is not None: field(182, 285, str(angle))
    at(125, 330, 1, 5)
def grouped(): pair(); group("PAIR")
def pick(y=164):
    M(255, 300, wait=3); at(300, y, 1, 1); at(326, 378, 1, 2)
def twice(): grouped(); pick(); D(100, 60, wait=3)
def nested():
    grouped(); tool(1); C(20, 10); D(70, 10, wait=2); group("OUTER", (5, 5), (100, 60))
def unused():
    grouped(); E(168); box((10, 10), (80, 50))
def mirrored():
    grouped(); E(248); C(10, 10, wait=1); C(80, 50, wait=1.5); C(100, 30, wait=4)
def rect40(): tool(2); C(20, 20); C(60, 40, wait=2)
def turned(f, **kw):
    def g(): f(); numeric(**kw)
    return g
def erased():
    tool(1); C(20, 20); D(100, 20, wait=1.5); C(20, 50); D(100, 50, wait=1.5)
    T2(3); D(60, 50, wait=3)
def overlap(back):
    def g():
        filled(True); fillpat(0)
        color(5); tool(2); C(20, 20); C(70, 50, wait=2)
        color(7); C(50, 35); C(100, 70, wait=2)
        filled(False); color(0)
        if back: T2(6); D(100, 60, wait=4)
    return g
def arc90():
    tool(5); C(40, 30); C(70, 30); C(40, 60, wait=2)
def ellipse(): tool(7); C(20, 20); C(80, 40, wait=2)
def txt(): tool(8); C(20, 30, wait=1); typ("ABC abc 123"); ret(2)
def dimn(): tool(9); C(20, 30, wait=1); D(80, 30, wait=2)
def circ(): tool(6); C(60, 40); C(80, 40, wait=2)
D_ = {"part-base": grouped, "part-twice": twice, "part-nested": nested, "part-unused": unused, "part-mirrored": mirrored,
      "part-rotated-30": turned(grouped, angle=30), "part-half-size": turned(grouped, a=(10, 10), b=(90, 60), w=40, h=25),
      "rect-40": rect40, "rect-40-turned-30": turned(rect40, angle=30),
      "ellipse-40": ellipse, "ellipse-turned-30": turned(ellipse, angle=30),
      "arc-40": arc90, "arc-turned-30": turned(arc90, angle=30, a=(10, 10), b=(80, 70)),
      "text-40": txt, "text-turned-30": turned(txt, angle=30, a=(10, 10), b=(90, 60)),
      "text-half-width": turned(txt, a=(10, 10), b=(90, 60), w=40),
      "circle-40-half-width": turned(circ, a=(10, 10), b=(90, 70), w=40),
      "dim-turned-30": turned(dimn, angle=30, a=(10, 10), b=(90, 60)),
      "edit-erased": erased, "overlap-blue-under": overlap(False), "overlap-blue-over": overlap(True)}
def array(a, b, w, h, n, ang=0):
    E(274); box(a, b)
    field(182, 256, str(w)); field(385, 256, str(h)); field(182, 283, str(ang)); field(425, 283, str(n)); at(123, 328, 1, 8)
def many():
    tool(2); C(5, 5); C(10, 10, wait=2)
    array((0, 0), (15, 15), 8, 0, 19); nap(10)
    array((0, 0), (165, 15), 0, 8, 9); nap(30)
def arrayed(): 
    tool(2); C(20, 20); C(30, 30, wait=2); array((10, 10), (40, 40), 20, 10, 3); nap(5)
def everything():
    pref(87, False); tool(1); C(10, 10); D(50, 25, wait=2)
    color(5); tool(2); C(60, 10); C(90, 25, wait=2)
    color(4); tool(6); C(115, 20); C(125, 20, wait=2)
    color(7); tool(7); C(135, 10); C(160, 30, wait=2)
    color(0); tool(3); C(10, 35); C(30, 35); D(20, 50, wait=2)
    tool(5); C(50, 35); C(65, 35); C(50, 50, wait=2)
    tool(8); C(70, 40, wait=1); typ("ALL"); ret(2)
    tool(9); C(100, 45, wait=1); D(150, 45, wait=3)
    filled(True); fillpat(3); tool(2); C(10, 60); C(40, 80, wait=2); filled(False); fillpat(0)
    pattern(2); weight(0); tool(1); C(50, 70); D(90, 70, wait=2); pattern(0); weight(2)
    smooth(True); tool(1); C(100, 60); C(115, 80); C(130, 60); D(145, 80, wait=3); smooth(False)
D_.update({"array-3": arrayed, "many-200": many, "everything": everything})
