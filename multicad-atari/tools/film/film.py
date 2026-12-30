"""The feed-store checkerboard. film.py [-r] [--upto SCENE]   -r records an AVI in the Atari's own time and marks.json"""
import sys, wave, json, time, os, subprocess
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from st import *
REC = '-r' in sys.argv
ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
UPTO = sys.argv[sys.argv.index('--upto') + 1] if '--upto' in sys.argv else None
LEN = {}
for f in (W / 'v').glob('*.wav'):
    w = wave.open(str(f)); LEN[f.stem] = w.getnframes() / w.getframerate()
s = ST(); log = []; free = 0
def mark(*a): log.append([s.q(), *a])
def cam(x=320, y=200, w=712, t=1.0): mark('cam', x, y, w, t)
def full(t=1.0): cam(320, 200, 712, t)
def board(t=1.4): cam(335, 222, 624, t)
def say(c, gap=0.35):
    """wait until the last line has been said, then start this one"""
    global free
    if REC and s.q() < free + gap * HZ: s.until((free + gap * HZ) / HZ)
    mark('say', c); free = s.v + LEN.get(c, 3) * HZ
    print(c, round((s.v - v0) / HZ, 1), flush=True)
def hush(extra=0.2):
    if REC: s.until((free + extra * HZ) / HZ)
def P(X, Y): return round(87.4 + 21.71 * X), round(402.3 - 21.71 * Y)
def c(x, y, sec=None): s.move(x, y, sec); s.click()
def menu(tx, ey, look=0.55):
    s.move(tx, 60); s.move(tx, 8, 0.25); s.wait(look); s.move(tx + 30, ey, 0.5); s.wait(0.35); s.click(); s.wait(0.3)
TOOLS, FILE = 220, 88
def fill(i):  # 0..35 in the Fills block
    c(209 + 16 * (i % 12), 142 + 16 * (i // 12)); s.wait(0.2)
def attrib(i):
    menu(TOOLS, 59); s.wait(0.7); fill(i); s.wait(0.6); c(417, 295); s.wait(0.5)
ICON = {'line': 53, 'circle': 87, 'text': 155, 'box': 189}
def prim(n): c(18, 114); s.wait(0.35); c(ICON[n], 114); s.wait(0.5)
def field(v, last=False):
    s.key('Escape'); s.waitv(8); s.key('Escape'); s.type(v, 4)
    if not last: s.key('Tab'); s.waitv(6)
def fields(*v, gapafter=0.5):
    s.wait(0.5)
    for i, x in enumerate(v):
        if x is None: s.key('Tab'); s.waitv(6)
        else: field(x, i == len(v) - 1)
    s.wait(gapafter); global NF; NF += 1; shot('dlg%02d' % NF); s.key('Return')
NF = 0
def park(x=600, y=390): s.move(x, y)
def key(k, after=0.4): s.key(k); s.wait(after)
# ---------------------------------------------------------------- scenes
def paper():
    say('s1'); cam(320, 200, 712); menu(TOOLS, 107); s.wait(0.6); cam(326, 213, 470)
    c(371, 249); s.wait(0.5); c(486, 213); s.wait(0.7); c(288, 289); s.wait(0.8); full()
    say('a1'); c(300, 200); key('alt+w', 1.0)
def frame():
    say('f1'); cam(300, 190, 600); menu(TOOLS, 59); s.wait(0.6); cam(326, 205, 470); fill(24); s.wait(1.0); c(417, 295); s.wait(0.4)
    say('f2'); full(); prim('box'); cam(322, 210, 500)
    fields('14', '14', '1.5', '1.25'); full(); s.wait(1.2); board(); s.wait(0.6)
    say('f3'); full(); attrib(0); prim('box'); cam(322, 210, 500); fields('12', '12', '2.5', '2.25'); s.wait(0.3); board(); s.wait(0.8)
def squares():
    say('q1'); full(); menu(TOOLS, 59); s.wait(0.6); cam(326, 205, 470); fill(4); s.wait(0.8); c(417, 295); s.wait(0.4)
    say('q2'); full(); prim('box'); cam(322, 210, 500)
    fields('1.5', '1.5', '2.5', '2.25', '4', '4', '3', '3', gapafter=1.2)
    say('q3'); board(); s.wait(1.6)
    full(); prim('box'); cam(322, 210, 500)
    fields('1.5', '1.5', '4', '3.75', '4', '4', '3', '3', gapafter=0.8); board(); s.wait(1.0)
    say('q4'); cam(170, 330, 300, 1.4); s.move(*P(3.25, 3.0), 1.2); s.wait(1.5)
def snap():
    say('g1'); full(); c(18, 263); s.wait(0.6); shot('toolrow'); c(157, 263); s.wait(0.8); cam(326, 195, 440)
    c(375, 145); s.wait(0.6); field('.25', True); s.wait(0.9); c(437, 320); s.wait(0.6)
    full(); c(18, 263); s.wait(0.5); c(55, 263); s.wait(0.5); key('Return', 0.5); cam(560, 60, 360); s.wait(1.2); shot('snapon')
def checker():
    say('c1'); full(); attrib(0); prim('circle'); cam(322, 210, 500); shot('circd')
    fields('.5', '19', '4', gapafter=0.8); s.wait(0.3); cam(470, 310, 340)
    s.wait(0.8); full(); prim('circle'); cam(322, 210, 500); fields('.35', '19', '4', gapafter=0.6); cam(470, 310, 340); s.wait(1.0)
def Q(X, Y): x, y = P(X, Y); return x - 4, y - 4          # where the pointer goes for the program to snap to X,Y
def markbox(cx, cy, look=True):
    key('F1', 1.2); s.move(*Q(cx - .75, cy + .75)); s.wait(0.3); s.xdo('mousedown', 1); s.wait(1.2)
    s.move(*Q(cx, cy), 0.6); s.move(*Q(cx + .75, cy - .75), 0.7); s.wait(0.6); s.xdo('mouseup', 1); s.wait(1.4)
def pick():
    say('c2'); full(); c(18, 163); s.wait(1.0); shot('blockrow'); key('Return', 0.5)
    c(400, 385); cam(490, 320, 340); markbox(19, 4); shot('marked')
    key('F3', 1.0)
def rbutton():
    s.xdo('mousedown', 3); s.wait(1.1); s.xdo('mouseup', 3); s.wait(1.2)
def paste():
    say('c3'); full(); key('F4', 1.0); cam(322, 210, 500); s.wait(1.0); c(323, 257); s.wait(0.8); board()
    said = False
    for n, (j, i0) in enumerate(((0, 0), (1, 1), (2, 0))):
        if n == 1: say('c4')
        for k in range(4):
            i = i0 + 2 * k
            s.move(*Q(2.5 + 1.5 * i, 2.25 + 1.5 * (j + 1)), 0.8 if k else 1.2); s.wait(0.35); s.click(1, 14); s.wait(0.45)
    say('c5'); s.wait(0.3); rbutton(); s.wait(0.8)
def black():
    say('d1'); full(); s.move(400, 385)
    for n, (f, r) in enumerate(((8, '.5'), (0, '.35'), (8, '.28'))):
        full(0.6); key('alt+a', 0.8); cam(326, 205, 470, 0.6); fill(f); s.wait(0.5); c(417, 295); s.wait(0.4)
        full(0.6); prim('circle'); cam(322, 210, 500, 0.6); fields(r, '19', '6', gapafter=0.5); cam(470, 290, 340, 0.6); s.wait(0.9)
        if n == 0: say('d2')
def pickblack():
    say('d3'); markbox(19, 6); key('F3', 1.0); full(); key('F4', 0.8); cam(322, 210, 500)
    fields('4', '11.25', '4', '2', '3', '3', gapafter=1.2); board(); s.wait(1.6)
    say('d4'); full(); key('F4', 0.8); cam(322, 210, 500)
    fields('2.5', '12.75', '4', '1', '3', '3', gapafter=1.0); board(); s.wait(1.6)
def entry(x, y, v):
    c(x, y, 0.45); s.wait(0.55); s.key('Escape'); s.waitv(8); s.key('Escape'); s.type(v, 3); s.wait(0.35)
def onetext(string, y, first=False, size=None):
    prim('text'); cam(320, 205, 620, 0.8); s.wait(0.5)
    entry(62, 133, string); c(528, 113, 0.45); s.wait(0.6); s.key('Escape'); s.wait(0.3)
    if first:
        c(213, 217, 0.45); s.wait(0.2); entry(218, 249, '16.25')
    if size: entry(513, 209, size)
    entry(218, 265, y); s.wait(0.3); c(228, 297, 0.5); s.wait(0.5); shot('txt')
def words():
    say('t1'); full(); attrib(8); onetext('FEED STORE', '12.5', True, '.9'); say('t2'); onetext('CHECKERS', '11'); board(); s.wait(0.6)
    say('t3'); full(); onetext('1 1/2 IN. SQUARES', '9', size='.6'); board(); s.wait(1.0)
def dim(icon, a, b, at, look=None):
    s.move(*Q(*a)); s.wait(0.3); s.click(1, 24); s.wait(0.8)
    s.move(*Q(*b), 0.9); s.wait(0.3); s.click(1, 24); s.wait(0.8)
    s.move(*Q(*at), 0.8); s.wait(0.6); s.click(1, 24); s.wait(1.2)
def dimkey(k):
    key(k, 0.8)
def dims():
    say('m1'); full(); menu(TOOLS, 123); s.wait(0.8); cam(320, 210, 520)
    entry(461, 137, '.5'); entry(461, 161, '.35'); entry(461, 209, '1'); c(128, 321, 0.6); s.wait(0.9); shot('dimd'); c(491, 305); s.wait(0.6)
    say('m2'); full(); c(18, 263); s.wait(0.8); c(361, 263); s.wait(1.4); board()
    dim(0, (1.5, 1.25), (15.5, 1.25), (8.5, .5)); shot('dim1')
    dim(0, (2.5, 14.25), (14.5, 14.25), (8.5, 16.0)); shot('dim2'); rbutton()
    say('m3'); full(); key('alt+3', 1.0); shot('dim3a'); board()
    dim(0, (2.5, 2.25), (2.5, 3.75), (.75, 3.0)); rbutton(); shot('dim3'); s.move(*P(19, 2.0)); s.wait(1.2)
def save():
    say('sv1'); full(); menu(FILE, 91); s.wait(1.0); shot('sel'); cam(320, 210, 520); s.key('Escape'); s.waitv(10); s.type('CHECKERS.MDF', 4); s.wait(0.8); s.key('Return'); s.wait(2.0); full()
    shot('saved')
def reload():
    say('sv2'); full(); menu(FILE, 27); s.wait(1.5); shot('cleared'); s.wait(0.8)
    menu(FILE, 43); s.wait(1.0); cam(320, 210, 520); s.key('Escape'); s.waitv(10); s.type('CHECKERS.MDF', 4); s.wait(0.6); s.key('Return'); s.wait(2.5); full(); shot('loaded')
    key('alt+w', 1.5); park(622, 392); board(); s.wait(1.5); shot('final')
def shot(n): s.shot(n)
def settled(quiet=3.0):
    """wait until the program has finished redrawing"""
    last = None; t = s.q()
    while True:
        s.wait(0.6)
        now = subprocess.run(['import', '-window', 'root', '-crop', '600x360+37+38', 'gray:-'], env=s.env, capture_output=True).stdout
        if now != last: last = now; t = s.q()
        elif s.q() - t > quiet * HZ: return
def again():
    say('sv2'); full(); menu(FILE, 27); settled(1.0)
    menu(FILE, 43); s.wait(1.0); cam(320, 210, 520); s.key('Escape'); s.waitv(10); s.type('CHECKERS.MDF', 4); s.wait(0.6); s.key('Return'); s.wait(1.0); full(); s.wait(1.0); board(); settled(); park(622, 392); settled(1.5); shot('final')
SCENES = ['paper', 'frame', 'squares', 'snap', 'checker', 'pick', 'paste', 'black', 'pickblack', 'words', 'dims', 'save', 'reload']
if __name__ == '__main__':
    s.pos()
    if REC: s.ctl('hatari-shortcut recanim'); time.sleep(0.2)
    v0 = s.q(); mark('start')
    for n in (ONLY or SCENES):
        globals()[n](); s.wait(0.3); shot('after_' + n)
        print('done', n, round((s.q() - v0) / HZ, 1), flush=True)
        if n == UPTO: break
    if REC: hush(0.6); mark('end'); s.ctl('hatari-shortcut recanim')
    json.dump(log, open(W / 'marks.json', 'w'))
