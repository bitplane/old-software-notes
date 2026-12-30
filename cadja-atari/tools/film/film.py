"""The hayloft door hinge. film.py [-r] [SCENE...]   -r records an AVI in the Atari's own time and writes marks.json.
Without -r it rehearses the named scenes (all if none) and leaves a picture shots/<scene>.png after each."""
import sys, os, wave, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from st import *
REC = '-r' in sys.argv
NAMES = [a for a in sys.argv[1:] if a != '-r']
LEN = {}
for f in (W / 'v').glob('*.wav'):
    w = wave.open(str(f)); LEN[f.stem] = w.getnframes() / w.getframerate()
s = ST(); log = []; free = 0

def mark(*a): log.append([s.q(), *a])
def cam(x, y, wd, t=1.0): mark('cam', x, y, wd, t)
def full(t=1.0): cam(261, 208, 612, t)
MENU = (320, 200, 712)
YES = (289, 235)
def menucam(t=0.8): cam(*MENU, t)
def say(c, gap=0.35):
    """wait until the last line has been said, then start this one"""
    global free
    if REC and s.q() < free + gap * HZ: s.until((free + gap * HZ) / HZ)
    mark('say', c); free = s.q() + LEN.get(c, 3) * HZ
    print(c, round((s.v - v0) / HZ, 1), flush=True)
def hush(extra=0.3):
    if REC: s.until((free + extra * HZ) / HZ)

def icon(n): return ((n - 1) % 16 * 40 + 20, (n - 1) // 16 * 40 + 20)
K = 2.4865                                                          # A5 landscape, whole sheet: pixels per mm
def P(x, y): return round(K * x), round(400 - K * y)
DRAWING = [False]
def back(look=0.5):
    """right button: from the sheet to the menu of pictures"""
    if DRAWING[0]:
        s.click(3, 12); DRAWING[0] = False; s.wait(look)
def pick(n, stay=False, look=0.35, sec=None):
    """click menu picture n; stay: a switch, the menu remains"""
    back()
    s.move(*icon(n), sec=sec); s.wait(look); s.click(); DRAWING[0] = not stay; s.wait(0.6)
def at(x, y, sec=None, look=0.3, after=0.35):
    s.move(*P(x, y), sec=sec); s.wait(look); s.click(1, 12); s.wait(after)
def num(value, old=2, after=0.5):
    """a number field: the cursor stands before the offered value, so delete it first"""
    s.wait(0.4)
    for i in range(old): s.key('Delete')
    s.type(str(value), 10); s.wait(0.7); s.key('Return'); s.wait(after)

# ---------------------------------------------------------------- scenes
def paper():
    say('s1'); s.wait(0.5); s.move(440, 300, 1.0); cam(320, 300, 470, 2.0); s.wait(3.5); menucam(2.0)
    say('s2'); s.move(470, 75, 1.2); cam(440, 110, 420, 1.5); s.wait(3.5); menucam(1.2)
    say('n1'); s.c(240, 232, sec=1.2); s.wait(1.8)                                    # NEU
    s.move(378, 188, 0.8); s.wait(0.8); s.c(433, 188, sec=0.6); s.wait(0.8)          # A 5
    s.move(330, 260, 0.6); s.wait(0.8); s.c(389, 270, sec=0.8); s.wait(1.5)          # O K
def menuscreen():
    say('m1'); s.move(100, 60, 0.8); cam(170, 100, 420, 1.5); s.move(300, 60, 1.6); s.move(260, 140, 1.0); s.wait(0.8); menucam(1.2); s.wait(1.0)
def grid():
    say('g1'); cam(*icon(114), 330, 1.2); pick(114, sec=1.2, look=0.8)
    menucam(0.1); cam(200, 70, 400, 1.0); num(5, 2); num(5, 2)
    cam(320, 215, 460, 1.0); s.wait(0.8); s.c(*YES, sec=0.9); s.wait(1.2)
    say('g2'); s.c(*YES, sec=0.6); s.wait(1.5); menucam(0.6); back(); s.wait(0.6)
def centre():
    say('c1'); cam(230, 300, 420, 1.0); pick(133, stay=True, sec=1.0, look=0.7); menucam(1.0); pick(3, sec=0.9)
    full(); at(5, 60, 1.0); at(205, 60, 1.6, after=0.8)
    say('s3'); back(); cam(170, 320, 420, 1.0); pick(129, stay=True, look=0.6); s.wait(0.4)
def eye():
    say('p1'); menucam(); pick(7); full(); cam(110, 250, 390, 1.4); at(20, 35, 1.0, after=0.5); s.move(*P(40, 85), 1.8); s.wait(0.6); s.click(1, 12); s.wait(1.2)
def pin():
    say('p2'); back(); menucam(); pick(6); cam(110, 225, 390, 1.0)
    for x, y in ((25, 85), (25, 95), (35, 95), (35, 85)): at(x, y, 0.6)
    s.click(3, 12); DRAWING[0] = False; s.wait(0.6); pick(6); cam(100, 330, 330, 1.0)
    for x, y in ((35, 35), (35, 15), (15, 15), (5, 20), (15, 25), (25, 25), (25, 35)): at(x, y, 0.7)
    s.wait(1.0)
def bends():
    say('f1'); back(); menucam(); pick(32); cam(190, 70, 420, 0.8); num(8, 2); s.wait(1.0); s.key('Return'); s.wait(1.0)
    cam(90, 345, 300, 1.0); at(35, 25, 0.9, after=0.6); at(25, 15, 0.8, after=1.2)
    say('f2'); back(); menucam(); pick(32); cam(190, 70, 420, 0.8); num(5, 2); s.wait(0.5); s.key('Return'); s.wait(0.8)
    cam(90, 345, 300, 1.0); at(25, 30, 0.8, after=0.5); at(20, 25, 0.6, after=1.5)
def pad():
    say('r1'); back(); menucam(); pick(17); cam(430, 250, 340, 1.2); at(175, 60, 1.0, after=0.5); s.move(*P(200, 60), 1.4); s.wait(0.8); s.click(1, 12); s.wait(1.5)
    say('r2'); back(); menucam(); pick(69); cam(430, 250, 300, 1.0); at(155, 75, 1.0, after=1.2); at(155, 45, 1.0, after=1.5)
def strap():
    say('l1'); back(); menucam(); pick(2); full(); at(40, 85, 1.0, after=0.6); s.move(*P(155, 75), 2.0); s.wait(1.0); s.click(1, 12); s.wait(1.2)
def mirror():
    say('mi1'); back(); menucam(); cam(*icon(62), 360, 1.2); pick(62, sec=1.0, look=0.8); full()
    at(35, 70, 1.0, after=0.5); s.move(*P(160, 90), 1.8); s.wait(0.8); s.click(1, 12); s.wait(1.5)
    at(100, 60, 1.2, look=0.8, after=2.0); back(); pick(80, sec=0.8); full(); s.wait(1.0)
def holes():
    say('h1'); back(); menucam(); cam(*icon(9), 330, 1.0); pick(9, sec=0.9, look=0.6); cam(190, 70, 420, 0.8); num(4, 1, after=0.8)
    full(); cam(190, 250, 340, 1.0); at(70, 60, 1.0, after=0.5); s.move(*P(75, 65), 0.8); s.wait(0.8); s.click(1, 12); s.wait(1.2)
    say('h2'); full(); at(120, 60, 1.0); at(125, 65, 0.6, after=1.0); at(175, 60, 1.0); at(180, 65, 0.6, after=1.5)
def topview():
    say('t1'); back(); menucam(); pick(19); cam(150, 150, 420, 1.0); s.move(*P(30, 60), 1.0); s.wait(0.6); s.move(*P(30, 120), 1.6); s.wait(0.6)
    say('t2'); at(30, 120, 0.3, after=0.5); cam(100, 110, 320, 1.0); at(40, 120, 1.0, after=1.0); at(35, 120, 1.0, after=1.2)
def iron():
    say('t3'); back(); menucam(); pick(2); full(); cam(230, 110, 460, 1.0)
    at(30, 130, 0.9); at(200, 130, 1.8, after=0.8); at(30, 125, 1.2); at(200, 125, 1.8, after=0.8)
    at(200, 125, 0.5); at(200, 130, 0.4, after=1.0)
def shade():
    say('ha1'); back(); menucam(); cam(*icon(46), 360, 1.0); pick(46, sec=1.0, look=0.6); cam(90, 100, 300, 1.0)
    at(15, 105, 1.0); s.move(*P(45, 135), 1.2); s.wait(0.5); s.click(1, 12); s.wait(1.5)
    say('ha2'); back(); menucam(); pick(48); cam(190, 70, 420, 0.8); num(2, 2, after=0.8); cam(90, 100, 300, 1.0)
    at(15, 105, 1.0); s.move(*P(45, 135), 1.2); s.wait(0.5); s.click(1, 12); s.wait(2.5)
def sizes():
    say('d1'); back(); menucam(); cam(*icon(91), 330, 1.0); pick(91, stay=True, sec=1.0, look=0.8); menucam(); pick(81)
    full(); cam(220, 320, 460, 1.2); at(30, 60, 1.0); at(70, 60, 0.8); at(50, 10, 0.8, after=1.0)
    say('d2'); at(70, 60, 0.8); at(120, 60, 0.8); at(95, 10, 0.7, after=1.0); at(120, 60, 0.8); at(175, 60, 0.9); at(145, 10, 0.8, after=1.5)
    say('d3'); back(); menucam(); pick(92, stay=True, look=0.6); menucam(); pick(81); full(); cam(400, 250, 380, 1.2)
    at(155, 45, 0.9); at(155, 75, 0.6); at(140, 60, 0.7, after=1.2)
    at(175, 85, 0.9); at(175, 35, 0.6); at(205, 60, 0.7, after=1.5)
def words():
    say('tx1'); back(); menucam(); cam(*icon(34), 330, 1.0); pick(34, sec=1.0, look=0.5); cam(190, 70, 420, 0.8); num(7, 3); num(0, 1)
    DRAWING[0] = True; full(); s.type('HAYLOFT DOOR HINGE', 9); s.wait(0.8); s.key('Return'); s.wait(0.8); at(120, 142, 1.2, after=1.5)
    say('tx2'); back(); menucam(); pick(34, look=0.5); cam(190, 70, 420, 0.8); num(5, 3); num(0, 1)
    DRAWING[0] = True; full(); s.type('5 x 50 BAR, 10 PIN', 9); s.wait(0.8); s.key('Return'); s.wait(0.8); at(120, 100, 1.2, after=1.0)
    back(); menucam(); pick(113, stay=True, look=0.6); pick(80, sec=0.8); full(); s.wait(1.0)
def look():
    say('z1'); cam(100, 340, 300, 1.5); s.move(*P(60, 30), 1.0); s.wait(2.5); cam(430, 250, 330, 2.5); s.wait(3.0); full(1.5); s.move(636, 396, 1.2); s.wait(2.5)

SCENES = [paper, menuscreen, grid, centre, eye, pin, bends, pad, strap, mirror, holes, topview, iron, shade, sizes, words, look]
if REC: s.ctl('hatari-shortcut recanim'); s.waitv(30)
v0 = s.q(); mark('start')
if REC: s.wait(0.6)
sf = W / 'state'
DRAWING[0] = (sf.read_text() == '1') if (not REC and sf.exists()) else False
for f in SCENES:
    if NAMES and f.__name__ not in NAMES: continue
    print('==', f.__name__, round((s.q() - v0) / HZ, 1), flush=True)
    f()
    if not REC: s.shot(f.__name__); sf.write_text('1' if DRAWING[0] else '0')
hush(1.0)
if REC:
    mark('end'); s.waitv(10); s.ctl('hatari-shortcut recanim'); s.waitv(30)
    json.dump(log, open(W / 'marks.json', 'w'))
s.shot('end')
print('done', round((s.q() - v0) / HZ, 1))
