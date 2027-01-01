from dp import *
def seq(t, pts, last=True):
    tool(t)
    for p in pts[:-1]: C(*p)
    (D if last else C)(*pts[-1])
def rect(a=(20, 20), b=(100, 60)): seq(2, [a, b], False)
def circ(c=(60, 45), r=(85, 45)): seq(6, [c, r], False)
def ell(a, b): seq(7, [a, b], False)
PENT = [(30, 20), (70, 20), (85, 50), (50, 75), (15, 50)]
def filledwith(i, f, col=0):
    def g():
        color(col); fillpat(i); filled(True); f(); filled(False); fillpat(0); color(0)
    return g
def sm(f):
    def g(): smooth(True); f(); smooth(False)
    return g
def arc(a, b, c=(60, 40)): return lambda: seq(5, [c, a, b], False)
def free():
    tool(4); mv(*px(20, 20)); nap(.3); x("mousedown", 1); nap(.4)
    for p in [(30, 45), (45, 60), (60, 45), (75, 25), (90, 40), (100, 65), (115, 70), (130, 40)]:
        mv(*px(*p)); nap(.25)
    x("mouseup", 1); nap(1.5)
D_ = {"rect-base": rect,
      **{f"rect-fill-{i+1}": filledwith(i, rect) for i in range(8)},
      "rect-fill-blue": filledwith(0, rect, 5),
      "circle-base": circ, "circle-filled": filledwith(0, circ),
      "ellipse-wide": lambda: ell((20, 20), (100, 50)), "ellipse-tall": lambda: ell((40, 10), (70, 80)),
      "ellipse-filled": filledwith(3, lambda: ell((20, 20), (100, 50))),
      "polygon-pentagon": lambda: seq(3, PENT), "polygon-filled": filledwith(4, lambda: seq(3, PENT)),
      "polyline-open": lambda: seq(1, [(10, 20), (40, 60), (70, 20), (100, 60), (130, 20)]),
      "polyline-closed": lambda: seq(1, [(20, 20), (80, 20), (50, 70), (20, 20)]),
      "freehand": free,
      "smooth-closed": sm(lambda: seq(1, [(20, 20), (100, 20), (100, 60), (20, 60), (20, 20)])),
      "smooth-polygon": sm(lambda: seq(3, PENT)),
      "arc-0-90": arc((90, 40), (60, 70)), "arc-90-0": arc((60, 70), (90, 40)),
      "arc-across-0": arc((80, 20), (80, 60)), "arc-270": arc((90, 40), (60, 10))}
