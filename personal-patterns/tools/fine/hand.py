"""Hand-drawn files: python3 -B hand.py NAME...   (main window showing)"""
import sys, math
from drive import *

def base(): tool('line'); line((-5, 0), (5, 0))
def sel_box(a, b):
    tool('select'); drag([P(*a), P(*b)], step=30)
def rot(apex, dy):
    tool('rotate'); time.sleep(0.5)
    if len(titles()) > 2: key('Return'); time.sleep(0.5)
    click(*P(*apex)); 
    drag([(600, 300), (600, 300 + dy)], step=1, pause=0.01)
def circle(r, a0=0, a1=360, n=72, cx=0, cy=0):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

D = {}
def d(name):
    def add(f): D[name] = f
    return add

@d('dot')
def _(): tool('draw'); click(*P(0, 0))
@d('dot-off-centre')
def _(): tool('draw'); click(*P(6, -4))
@d('line-base')
def _(): base()
@d('line-reversed')
def _(): tool('line'); line((5, 0), (-5, 0))
@d('line-diagonal')
def _(): tool('line'); line((-5, -5), (5, 3))
@d('line-vertical')
def _(): tool('line'); line((0, -5), (0, 5))
@d('line-plus-quadrant')
def _(): tool('line'); line((2, 2), (8, 6))
@d('line-minus-quadrant')
def _(): tool('line'); line((-8, -6), (-2, -2))
@d('line-fraction')
def _(): tool('line'); drag([(575, 397), (582, 408)], step=20)
@d('rectangle-four-lines')
def _():
    tool('line')
    for a, b in (((-6, -4), (6, -4)), ((6, -4), (6, 4)), ((6, 4), (-6, 4)), ((-6, 4), (-6, -4))): line(a, b)
@d('rectangle-one-stroke')
def _(): tool('draw'); stroke([(-6, -4), (6, -4), (6, 4), (-6, 4), (-6, -4)])
@d('circle-freehand')
def _(): tool('draw'); stroke(circle(6))
@d('arc-upper')
def _(): tool('draw'); stroke(circle(6, 180, 360, 36))
@d('arc-upper-reversed')
def _(): tool('draw'); stroke(circle(6, 360, 180, 36))
@d('ellipse-freehand')
def _(): tool('draw'); stroke([(x * 1.5, y * 0.6) for x, y in circle(6)])
@d('cross-h-then-v')
def _(): tool('line'); line((-5, 0), (5, 0)); line((0, -5), (0, 5))
@d('cross-v-then-h')
def _(): tool('line'); line((0, -5), (0, 5)); line((-5, 0), (5, 0))
@d('node-added-not-moved')
def _(): base(); tool('addnode'); click(*P(0, 0))
@d('node-added-moved')
def _():
    base(); tool('addnode'); click(*P(0, 0)); tool('select'); click(700, 560); drag([P(0, 0), P(0, -6)], step=10)
@d('polyline-two-added')
def _():
    base(); tool('addnode'); click(*P(-2, 0)); click(*P(2, 0))
    tool('select'); click(700, 560); drag([P(-2, 0), P(-2, -4)], step=10); click(700, 560); drag([P(2, 0), P(2, 4)], step=10)
@d('middle-node-deleted')
def _():
    base(); tool('addnode'); click(*P(0, 0)); tool('select'); click(700, 560); drag([P(0, 0), P(0, -6)], step=10)
    tool('delete'); click(*P(0, -6))
@d('line-moved')
def _():
    base(); sel_box((-8, -3), (8, 3)); drag([P(-5, 0), P(-2, -4)], step=10)
@d('end-moved')
def _():
    base(); tool('select'); drag([P(5, 0), P(8, 4)], step=10)
@d('line-rotated-45cw')
def _(): base(); sel_box((-8, -3), (8, 3)); rot((-5, 0), 45)
@d('line-rotated-45ccw')
def _(): base(); sel_box((-8, -3), (8, 3)); rot((-5, 0), -45)
@d('line-rotated-180')
def _(): base(); sel_box((-8, -3), (8, 3)); rot((0, 0), 180)
@d('line-rotated-about-origin-30')
def _(): tool('line'); line((2, 0), (8, 0)); sel_box((0, -3), (10, 3)); rot((0, 0), 30)
@d('separated-twice')
def _(): base(); tool('separate'); click(*P(-2, 0)); click(*P(2, 0))
@d('separated-end-dragged')
def _():
    base(); tool('separate'); click(*P(0, 0)); tool('select'); click(700, 560); drag([P(0, 0), P(0, -5)], step=10)
@d('undo-move')
def _():
    base(); sel_box((-8, -3), (8, 3)); drag([P(-5, 0), P(-2, -4)], step=10); tool('undo')
@d('undo-delete-node')
def _():
    base(); tool('addnode'); click(*P(0, 0)); tool('delete'); click(*P(0, 0)); tool('undo')
@d('all-deleted')
def _():
    base(); sel_box((-8, -3), (8, 3)); key('Delete'); time.sleep(0.5)
@d('lines-210')
def _():
    tool('line')
    for j in range(14):
        for i in range(15):
            x, y = -13 + i * 1.6, -12 + j * 1.8
            drag([P(x, y), P(x + 1, y + 1)], step=30)
@d('spiral')
def _():
    tool('draw'); stroke([((1 + i / 40) * math.cos(i / 10), (1 + i / 40) * math.sin(i / 10)) for i in range(360)])
@d('bit-of-everything')
def _():
    tool('line'); line((-10, -8), (-2, -8)); line((-10, -8), (-10, -2))
    tool('draw'); click(*P(8, -8)); stroke(circle(3, cx=5, cy=3)); stroke([(-10, 6), (-7, 3), (-4, 9), (-1, 5)])
    tool('addnode'); click(*P(-6, -8)); tool('separate'); click(*P(-10, -5))

if __name__ == '__main__':
    for n in sys.argv[1:]:
        if os.path.exists(f'{W}/wine/drive_c/PP/fine/{n}.ptn'): continue
        open_empty(); D[n](); time.sleep(0.4); picture(n); save(n); print('ok', n, flush=True)
