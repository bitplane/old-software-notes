"""sk.py - make AutoSketch 2.0 (Acorn) test drawings by typed points; on top of film tools' acorn.py/au.py. Dialog places are screen pixels."""
import os, sys, time, subprocess, glob
import acorn
from acorn import key, shot, move, btn
import au
W = os.environ['W']; WK = W + '/rpc4/hostfs/Work'
sys.path.insert(0, W + '/tools')
S = float(os.environ.get('SLOW', '1'))
def click(x, y, after=.25, b=1):
    acorn.click(x, y, b=b, t=.09, after=after*S)
def typed(t):
    for c in t:
        if c in acorn.SHIFTED: key('Shift_L+' + acorn.NAMES.get(acorn.SHIFTED[c], acorn.SHIFTED[c]), .06)
        elif c.isupper(): key('Shift_L+' + c.lower(), .06)
        else:
            acorn.raw(c, 1); time.sleep(.055*S); acorn.raw(c, 0); time.sleep(.055*S)
def enter(t, after=.35): typed(t); time.sleep(.15); key('Return', .08); time.sleep(after*S)
def m(name, n, after=.45):
    hx, ex = au.MENUS[name]; click(hx, 3, .4); click(ex, 11 + 8*n, after)
DRAW = dict(arc=0, box=1, circle=2, curve=3, fill=4, line=5, part=6, point=7, polygon=8, text=9)
def draw(cmd, *pts):
    m('draw', DRAW[cmd])
    for p in pts: pt(p)
def pt(p): enter(p if isinstance(p, str) else '%s,%s' % p)
def field(x, y, v): click(x, y, .3); enter(str(v), .3)
def setting(n, *acts, ok=None, wait=.7):
    m('settings', n, wait)
    for a in acts: time.sleep(int(a[1:])) if isinstance(a, str) else click(*a) if len(a) == 2 else field(*a)
    if ok: click(*ok, after=.5)
def colour(c): setting(3, (367, 268, c), ok=(272, 284))
def ltype(n): setting(9, (312, 196 + 8*n), ok=(272, 300))
def ltscale(v): setting(9, (393, 284, v), ok=(272, 300))
def fileat(d, n):
    for f in glob.glob('%s/%s/*' % (WK, d)):
        if os.path.basename(f).split(',')[0].lower() == n.lower(): return f
def waitfile(d, n, t=6, since=0):
    e = time.time() + t
    while time.time() < e:
        f = fileat(d, n)
        if f and os.path.getmtime(f) >= since and os.path.getsize(f): 
            s = os.path.getsize(f); time.sleep(.25)
            if os.path.getsize(f) == s: return f
        time.sleep(.15)
def save(n, dxf=True, pic=True):
    n = n[:]; t0 = time.time() - 1
    m('file', 4, .7); click(358, 236, .3); enter(n, .4); click(256, 252, .3)
    f = waitfile('SKD', n, since=t0)
    if not f: shot('bad_' + n); print('NOT SAVED', n, flush=True); key('Escape'); key('Escape'); return
    if dxf:
        m('file', 6, .7); click(256, 252, .3)
        if not waitfile('DXF', n, since=t0): shot('badx_' + n); print('NO DXF', n, flush=True); key('Escape'); 
    if pic: time.sleep(.2); shot('n_' + n)
    show(f)
def show(f):
    import read_skd
    try:
        r = read_skd.read(f); print('==', os.path.basename(f), os.path.getsize(f), 'left', r['left_over'])
        for e in r['entities']: print('  ', e['name'], {k: v for k, v in e.items() if k not in ('name','type','at','bbox','check','length','arrow_barbs','ext1','ext2')})
    except Exception as x: print('READER', os.path.basename(f), repr(x))
    sys.stdout.flush()
def new(): m('file', 0, .8)
def discard():
    """New when the drawing may be modified: answers Discard if asked (place read once from a picture)"""
    new()
def sheet(names, out='m', geom='640x480', crop='', tile='3x'):
    subprocess.run('cd %s/shots; montage %s %s -tile %s -geometry %s+3+3 -colors 32 %s.png' % (W, ' '.join('-label %s %s.png' % (n, n) for n in names), crop, tile, geom, out), shell=True)
def layer(n): setting(7, (304, 196 + 8*n), ok=(272, 291), wait=1.3)
def layervis(n): setting(7, (372, 196 + 8*n), ok=(272, 291), wait=1.3)
def limits(l, b, r, t): setting(8, (250, 228, l), (250, 244, b), (470, 228, r), (470, 244, t), ok=(240, 260), wait=1)
def units(dig=None, arch=None, suffix=None):
    a = []
    if arch is not None: a += [(447, 188), (403, 220 + 8*arch)]
    if dig is not None: a += [(260, 188), (260, 220 + 8*dig)]
    if suffix is not None: a += [(372, 284, suffix)]
    setting(16, *a, ok=(256, 300), wait=1)
def textset(h=None, ang=None, wid=None, obl=None, font=None, active=None):
    a = []
    if font is not None: a += [(104, 196 + 8*font), 'w1', (196, 260), 'w6']
    if active is not None: a += [(520, 196 + 8*active), 'w1']
    for y, v in ((276, h), (284, ang), (292, wid), (300, obl)):
        if v is not None: a += [(386, y, v)]
    setting(15, *a, ok=(232, 316), wait=1.6)
def curve_set(n=None, frame=False): setting(4, *(([(386, 228, n)] if n else []) + ([(346, 244)] if frame else [])), ok=(264, 260))
def snapset(x, y, on=False): setting(14, *([(360, 228, x), (360, 236, y)] + ([(345, 252)] if on else [])), ok=(272, 268))
def gridset(x, y, on=False): setting(6, *([(360, 228, x), (360, 236, y)] + ([(345, 252)] if on else [])), ok=(272, 268))
def one(n, *f, **k):
    for g in f: g()
    save(n, **k); new()
def D(*a): return lambda: draw(*a)
def text(p, t): return lambda: (draw('text', p), enter(t))
def dim(kind, *p): return lambda: (m('measure', DIM[kind]), [pt(q) for q in p])
DIM = dict(angle=7, align=8, horiz=9, vert=10)
CH = dict(undo=0, redo=1, erase=2, group=3, ungroup=4, move=6, copy=7, stretch=8, property=9, rotate=10, scale=11, mirror=12, brk=13, chamfer=14, fillet=15, box=17, ring=18)
def change(n, *p): m('change', CH[n]); [pt(q) for q in p]
def C(*a): return lambda: change(*a)
def newd(): new(); click(316, 260, .6)
def rd(n):
    f = fileat('SKD', n); return open(f, 'rb').read()
def accept(): time.sleep(.6); click(272, 244, .6)
def pickfile(name): click(340, 299, .3); enter(name, .4); click(256, 315, 1)
def part(name, *p): return lambda: (m('draw', 6, 1.2), pickfile(name), [pt(q) for q in p])
def full(): m('view', 6, .6)
def named(n): click(348, 235, .3); enter(n, .4); click(256, 251, .8)
def sprite(n): m('file', 9, 1); click(352, 267, 1); named(n)
def slide(n): m('file', 19, 1); named(n)
def readdxf(n): m('file', 7, 1.2); pickfile(n); time.sleep(1.5)
def boxarr(*acts): setting(1, *acts, ok=(216, 284), wait=1.2)
def ringarr(*acts): setting(13, *acts, ok=(232, 300), wait=1.4)

def opn(n, wait=1.5): m('file', 2, 1.2); pickfile(n); time.sleep(wait)
