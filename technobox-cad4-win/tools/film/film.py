#!/usr/bin/env python3
"""The take: every narration line of script.tsv with what the pointer does during it.
python3 film.py               rehearse (a screenshot at the end of each part)
python3 film.py OUTDIR        record stills for render.py
python3 film.py - FROM [TO]   rehearse only the parts FROM..TO, for trying again
CAD4 must be just started, maximised, with the empty Blatt1."""
import sys, time
import rec
from rec import Rec, W

S = {}
def part(f):
    S[f.__name__] = f
    return f

FULL = (0, 0, 800)
DRAW = (130, 112, 560)     # the crank
STATUS = (0, 180, 560)     # menu dialog above, status line below
TOPLEFT = (0, 0, 520)

@part
def german(R):
    R.view(FULL); R.move(15, 128); R.hold(1.2); R.move(38, 312); R.hold(1.4); R.move(96, 104); R.hold(1.2)

@part
def neu(R):
    R.click(43, 27); R.click(80, 50, quiet=1.5); R.hold(1.0)

@part
def size(R):
    R.view(TOPLEFT); R.click(162, 71); R.click(232, 139); R.move(118, 193); R.hold(1.0); R.move(243, 193); R.hold(1.0); R.click(368, 42, quiet=2.0); R.view(FULL)

@part
def units(R):
    R.click(196, 27); R.click(210, 46, quiet=1.5); R.view(TOPLEFT); R.click(353, 71); R.click(254, 178)

@part
def preview(R):
    R.click(204, 278); R.click(102, 308); R.click(472, 42, quiet=2.0); R.view(FULL)

@part
def pivot(R):
    R.click(15, 128); R.view((0, 225, 500)); R.key('alt+a', 20); R.hold(1.0)

@part
def pivot2(R):
    R.park = (420, 230); R.view(FULL); R.point('3.5', '2.5'); R.view(DRAW); R.point('4.75', '2.5'); R.point('3.5', '2.5'); R.point('3.875', '2.5')

@part
def rod(R):
    R.point('7.5', '2.5'); R.point('8.25', '2.5'); R.point('7.5', '2.5'); R.point('7.75', '2.5')

@part
def let(R):
    R.view(FULL); R.move(600, 250); R.shift_right(); R.view((0, 225, 500))

@part
def tangent(R):
    R.view(FULL); R.click(38, 312); R.view(DRAW); R.click(308, 355); R.click(529, 383)

@part
def tangent2(R):
    R.click(308, 495); R.click(529, 467); R.shift_right()

@part
def mark(R):
    R.view(FULL); R.click(14, 51); R.view(DRAW); R.drag(303, 340, 600, 510)

@part
def mirror(R):
    R.view(FULL); R.click(18, 435); R.view((0, 150, 600)); R.park = (400, 230); R.point('3.5', '2.5'); R.view(FULL); R.point('4.5', '3.5')

@part
def arm(R):
    R.view(DRAW); R.move(341, 199); R.move(357, 320); R.move(262, 260); R.hold(0.5); R.move(600, 200); R.shift_right()

@part
def fillet(R):
    R.view(FULL); R.dclick(15, 289); R.view((0, 90, 560)); R.type('0.75'); R.hold(1.0); R.click(261, 253, quiet=1.5)

@part
def fillet2(R):
    R.view(DRAW); R.key('Home', 12); R.click(450, 373); R.click(353, 290, quiet=1.5); R.move(520, 250); R.shift_right()

@part
def break_(R):
    R.view(FULL); R.click(38, 289); R.view(DRAW); R.click(349, 375, quiet=1.5); R.shift_right(); R.key('Delete', 15); R.hold(0.5)

@part
def ends(R):
    R.click(38, 289); R.click(483, 425, quiet=1.5); R.shift_right(); R.key('Delete', 12)
    R.click(38, 289); R.click(299, 241, quiet=1.5); R.shift_right(); R.key('Delete', 12); R.view(FULL)

@part
def hatch(R):
    R.key('ctrl+Home', 25); R.click(18, 527); R.view(DRAW); R.click(300, 300, quiet=2.0)

@part
def hatch2(R):
    R.click(14, 51); R.click(640, 240); R.move(314, 199); R.hold(0.6); R.move(540, 425); R.hold(0.6); R.move(322, 425); R.hold(0.5)

@part
def dim(R):
    R.view(FULL); R.click(96, 104); R.view((90, 150, 560)); R.park = (420, 230); R.hold(1.0)
    R.point('3.5', '2.5'); R.point('7.5', '2.5'); R.click(412, 522, quiet=1.5); R.hold(1.0)

@part
def dim2(R):
    R.view((80, 90, 620)); R.point('3.5', '2.5'); R.point('3.5', '6.5'); R.click(181, 312, quiet=1.5); R.shift_right()

@part
def note(R):
    R.view(FULL); R.click(119, 242); R.view((130, 60, 540)); R.click(312, 198); R.click(385, 130); R.type('0.50, 2 PLACES', 2); R.key('Return', 15)

@part
def note2(R):
    R.view((90, 170, 520)); R.click(285, 436); R.click(200, 468); R.type('0.75 PIVOT', 2); R.key('Return', 15); R.shift_right()

@part
def radius(R):
    R.view(FULL); R.click(119, 196); R.view((130, 112, 600)); R.click(283, 493, quiet=1.5); R.click(557, 455, quiet=1.5); R.click(369, 355, quiet=1.5); R.shift_right()

@part
def title(R):
    R.view(FULL); R.click(15, 220); R.hold(0.5); R.view((250, 40, 540)); R.park = (500, 200); R.point('5.4', '7.3'); R.type('BELL CRANK - FEED BIN GATE', 2); R.hold(0.5); R.key('Return', 15); R.shift_right()

@part
def title2(R):
    R.view(FULL); R.click(38, 220); R.view((250, 40, 540)); R.click(430, 150); R.type('1/2 IN. STEEL PLATE', 2); R.key('Return', 15); R.shift_right()

@part
def save(R):
    R.view(FULL); R.click(43, 27); R.click(80, 118, quiet=2.0); R.view((0, 30, 640)); R.type('bellcrnk', 3); R.hold(0.6); R.click(452, 98, quiet=2.5); R.view(FULL)

@part
def reopen(R):
    R.click(43, 27); R.click(80, 82, quiet=2.0); R.hold(0.8); R.click(17, 27); R.click(60, 64, quiet=2.0); R.type('bellcrnk', 3); R.key('Return', 30); R.hold(1.0)

@part
def done(R):
    R.view((100, 60, 640)); R.move(300, 160); R.move(567, 425); R.move(262, 480); R.move(375, 355); R.move(690, 300); R.hold(2.0)

ORDER = list(S)
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '-' else None
    names = ORDER
    if len(sys.argv) > 2:
        a = ORDER.index(sys.argv[2]); b = ORDER.index(sys.argv[3]) if len(sys.argv) > 3 else len(ORDER) - 1
        names = ORDER[a:b + 1]
    R = Rec(out)
    for n in names:
        R.seg(n)
        t = time.time()
        S[n](R)
        if not out:
            R.shot('r_' + n)
        R.close()
        print(n, 'done', round(time.time() - t), flush=True)
