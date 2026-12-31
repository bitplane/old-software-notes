"""The voting booth. film.py [-r A|B] [SCENE...]   -r A or B records take A or B (an AVI in the Atari's own time) and
writes marks-A.json / marks-B.json. Without -r it rehearses the named scenes and leaves shots/<scene>.png after each."""
import sys, os, wave, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from st import *
from arc import MENUS
args = sys.argv[1:]
REC = None
if args[:1] == ['-r']: REC = args[1]; args = args[2:]
NAMES = args
LEN = {}
for f in (W / 'v').glob('*.wav'):
    w = wave.open(str(f)); LEN[f.stem] = w.getnframes() / w.getframerate()
s = ST(); log = []; free = 0

def mark(*a): log.append([s.q(), *a])
def cam(x, y, wd, t=1.0): mark('cam', x, y, wd, t)
def full(t=1.0): cam(320, 200, 712, t)
def box(t=0.8): cam(320, 190, 560, t)
def say(c, gap=0.35):
    """wait until the last line has been said, then start this one"""
    global free
    if REC and s.q() < free + gap * HZ: s.until((free + gap * HZ) / HZ)
    mark('say', c); free = s.q() + LEN.get(c, 3) * HZ
    print(c, round((s.v - v0) / HZ, 1), flush=True)
def hush(extra=0.3):
    if REC: s.until((free + extra * HZ) / HZ)

def menu(m, e, sec=None, look=0.2):
    x, names = MENUS[m]; y = 26 + 16 * names.split('|').index(e)
    if s.pos()[1] < 40: s.move(s.p[0], 45, 0.15)
    s.move(x, 40, sec); s.move(x, 9, 0.2); s.wait(0.25); s.move(x + 5, y, 0.2 + (y - 9) / 500); s.wait(look); s.click(1, 10); s.wait(0.3)
def answer(text='', look=0.7, after=0.6):
    """a one-line question box: type, look, Return"""
    s.wait(0.3)
    if text: s.type(text, 4)
    s.wait(look); s.key('Return'); s.wait(after)
def ask(m, e, *answers, zoom=True, sec=None):
    menu(m, e, sec)
    s.wait(0.5)
    if zoom: box(0.6)
    for a in answers: answer(a)
    if zoom: full(0.6)
def at(x, y, sec=None, look=0.3, after=0.4):
    s.move(x, y, sec); s.wait(look); s.click(1, 12); s.wait(after)
def rest(): s.move(s.pos()[0], 45, 0.15) if s.pos()[1] < 30 else None
def moves(*pairs, zoom=True, fast=False):
    """Mode > Depl. clav: distances in X and Y from the last point, then two empty boxes to stop"""
    menu('Mode', 'Clav'); s.wait(0.3)
    if zoom: box(0.6)
    for k, (dx, dy) in enumerate(pairs):
        q = fast and k > 1
        answer(str(dx), 0.12 if q else 0.5, 0.2 if q else 0.45); answer(str(dy), 0.12 if q else 0.5, 0.2 if q else 0.5)
    answer('', 0.15, 0.25); answer('', 0.15, 0.45)
    if zoom: full(0.6)
def fin(): menu('Elem', 'Fin'); s.wait(0.3)
def redraw(): menu('Vue', 'Redessine'); s.wait(1.0)

# plan view at 1:8: the booth's outer front left corner is at (143,313), 2.89 mm to a pixel
def P(x, y): return round(143 + x / 2.89), round(313 - y / 2.89)

# ---------------------------------------------------------------- take A
def scale():
    say('s1'); s.wait(0.4); s.move(330, 200, 0.8); cam(320, 110, 620, 1.5); s.move(130, 60, 1.0); s.move(470, 60, 1.4); full()
    say('s2'); ask('Vue', 'Echelle', '8')
    say('s3'); ask('Parm', 'Precision', '10', '10')
def boards():
    say('b1'); ask('Parm', 'HautElem', '0', '1200')
    say('b2'); menu('Elem', 'Surf'); box(0.6); answer('9', 0.8); full(0.6); at(*P(0, 0), 0.9, after=0.8)
    say('b3'); moves((40, 0), (0, 660), (800, 0), (0, -660), (40, 0), (0, 700), (-880, 0), (0, -700), fast=True)
    say('b4'); fin(); redraw()
    say('b5'); menu('Parm', 'Hachures'); s.wait(0.3); redraw(); cam(320, 190, 400, 1.2); s.move(470, 200, 0.8); s.wait(1.5); full()
def shelf():
    say('h1'); ask('Parm', 'HautElem', '1000', '1040')
    menu('Elem', 'Surf'); answer('1', 0.5); at(*P(40, 660), 0.9)
    say('h2'); moves((800, 0), (0, -300), (-800, 0), (0, 300), zoom=True, fast=True); fin()
def paper():
    say('p1'); ask('Parm', 'HautElem', '1040', '1050', zoom=False)
    menu('Elem', 'Surf'); answer('1', 0.3)
    say('p2')
    for k, (x, y) in enumerate(((340, 370), (540, 370), (540, 650), (340, 650), (340, 370))): at(*P(x, y), 0.7 if k else 0.9, look=0.35, after=0.45)
    fin()
def cross():
    say('x1'); ask('Parm', 'HautElem', '1050', '1050', zoom=False)
    menu('Elem', 'Ligne'); answer('1', 0.2); at(*P(380, 510), 0.8); moves((40, -50), (110, 130), zoom=False); fin()
    redraw(); cam(300, 140, 300, 1.2); s.move(360, 150, 0.6); s.wait(1.2); full()
def sizes():
    say('d1'); ask('Parm', 'HautElem', '0', '0', zoom=False)
    menu('Elem', 'Cotations'); s.wait(0.2); at(*P(0, -160), 0.8); moves((880, 0), zoom=False); fin()
    redraw(); cam(300, 270, 480, 1.0); s.move(330, 385, 0.7); s.wait(1.0); full()
def name():
    say('n1'); ask('Parm', 'Taille', '1', zoom=False)
    menu('Elem', 'Texte'); s.wait(0.3); at(*P(190, 150), 0.8); at(*P(600, 150), 0.7); box(0.6); answer('ISOLOIR', 0.8); full(0.6); fin(); redraw()
def save():
    say('v1'); menu('Plan', 'Sauver'); s.wait(2.0); cam(320, 210, 500, 1.0); at(390, 182, 1.0, after=1.0); s.key('Escape'); s.wait(0.5)
    s.type('ISOLOIR', 10); s.wait(1.0); s.key('Return'); s.wait(3.5); full(); redraw()
def man():
    say('m1'); menu('Prsp', 'Obs'); s.wait(0.3); s.move(*P(-390, 300), 1.2); cam(200, 190, 420, 1.0); s.wait(1.0); s.click(1, 12); s.wait(0.8)
    say('m2'); box(0.6); answer('1850', 1.2, 1.0); full(0.6)
    say('m3'); menu('Prsp', 'Vise'); s.wait(0.3); at(*P(440, 510), 1.0, look=0.8, after=0.8); box(0.6); answer('1050', 0.8, 0.8); full(0.6)
    say('m4'); ask('Prsp', 'Angle', '100')
def look1():
    say('l1'); menu('Prsp', 'Perspect'); s.wait(0.5); s.move(600, 380, 0.8); s.wait(2.0)
    say('l2'); cam(320, 190, 520, 3.0); s.wait(3.0)
    say('l3'); s.wait(3.0)
    say('l4'); s.wait(3.0); full()

def fix():
    say('f1'); menu('Prsp', 'Plan'); s.wait(1.0); menu('Acte', 'Haut'); s.wait(0.3)
    at(*CORNER, 1.0, after=1.0); s.wait(0.6); s.click(1, 12); s.wait(1.0)
    say('f2'); box(0.6); answer('', 1.0, 0.7); answer('', 0.8, 0.7); answer('1600', 1.2, 0.9); answer('', 0.3, 0.7); full(0.6); redraw()
def look2():
    say('f3'); menu('Prsp', 'Perspect'); s.wait(0.4); s.move(600, 380, 0.8); s.wait(1.5); cam(320, 170, 500, 2.5)
    say('f4'); s.wait(4.5); full()
def resave():
    say('r1'); menu('Prsp', 'Plan'); s.wait(1.0); menu('Plan', 'Sauver'); s.wait(2.0); cam(320, 210, 500, 1.0); at(390, 182, 0.8, after=0.8)
    s.key('Escape'); s.wait(0.4); s.type('ISOLOIR', 6); s.wait(0.6); s.key('Return'); s.wait(1.5); box(0.5); s.wait(1.0); answer('j', 0.8, 2.5); full(); redraw()
    say('r2'); s.wait(2.5)
def reopen():
    say('r3'); s.wait(1.0); menu('Plan', 'Ouvrir'); s.wait(2.0); cam(320, 210, 500, 1.0); at(390, 182, 0.8, after=1.5)
    at(*FILE, 1.0, after=0.8); s.key('Return'); s.wait(3.0); full()
    say('r4'); s.wait(3.0)
def last():
    say('e1'); menu('Prsp', 'Obs'); at(*OBS2, 0.9, after=0.8); answer('2800', 0.6, 0.6)
    menu('Prsp', 'Vise'); at(*VISE2, 0.8, after=0.8); answer('1400', 0.6, 0.6)
    ask('Prsp', 'Angle', '90', zoom=False); menu('Prsp', 'Perspect'); s.wait(0.5); s.move(610, 385, 0.8); s.wait(1.0)
    say('e2'); cam(320, 190, 560, 4.0); s.wait(6.0)

SCENES = {'A': [scale, boards, shelf, paper, cross, sizes, name, save, man, look1, fix, look2, resave], 'B': [reopen, last]}
ALL = [f for v in SCENES.values() for f in v]
# set from the rehearsal's pictures: the plan as it comes back from a perspective, and as it is opened again
CORNER = (187, 107); FILE = (250, 182); OBS2 = (301, 385); VISE2 = (301, 200)
todo = SCENES[REC] if REC else [f for f in ALL if f.__name__ in NAMES]
if REC: s.ctl('hatari-shortcut recanim'); s.waitv(30)
v0 = s.q(); mark('start')
if REC: s.wait(0.6)
for f in todo:
    if REC and NAMES and f.__name__ not in NAMES: continue
    print('==', f.__name__, round((s.q() - v0) / HZ, 1), flush=True)
    f()
    if not REC: s.shot(f.__name__)
hush(1.0)
if REC:
    mark('end'); s.waitv(10); s.ctl('hatari-shortcut recanim'); s.waitv(30)
    json.dump(log, open(W / f'marks-{REC}.json', 'w'))
s.shot('end')
print('done', round((s.q() - v0) / HZ, 1))
