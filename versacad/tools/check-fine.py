#!/usr/bin/env python3
"""check-fine.py : read every drawing in ../../testdata/fine with read2d/read3d and compare with the numbers typed
into VersaCAD. Prints only what differs. Run with python3 -B -I."""
import math, os, struct, sys
H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H)
import read2d, read3d
F = os.path.join(H, '..', '..', 'testdata', 'fine'); P = math.pi; bad = []; seen = set()

def L(x, y, dx, dy, **k): return dict(kind='line', x=x, y=y, dx=dx, dy=dy, **k)
def R(x, y, dx, dy, **k): return dict(kind='rectangle', x=x, y=y, dx=dx, dy=dy, **k)
def E(x, y, rx, ry, start=0, end=0, **k): return dict(kind='ellipse', x=x, y=y, rx=rx, ry=ry, start=start, end=end, **k)
def G(x, y, r, n): return dict(kind='polygon', x=x, y=y, rx=r, ry=r, sides=n)
def B(x, y, *d): return dict(kind='bezier', x=x, y=y, d=list(d)) if len(d) == 3 else dict(kind='bezier', x=x, y=y, end=d[0])
def T(text, x, y, **k): return dict(kind='text', text=text, x=x, y=y, w=.25, h=.25, font=1, **k)
base = dict(color=1, level=1, density=1, width=1, pen=1, style=1, name='new', ztop=0, zbottom=0)
b = lambda **k: [L(1, 1, 4, 2, **{**base, **k})]
az = ('abcdefghij' * 8)
r8 = math.sqrt(8)
scene = [L(2, 2, 4, 1), R(2, 4, 4, 2), E(4, 9, 2, 2, 0, P / 2), T('ABC', 2, 12)]
oc = E(8, 8, 3, 3, color=3); ol = L(4, 4, 8, 8, color=2)
want = {
 'BASE': b(), 'COLOR2': b(color=2), 'COLOR15': b(color=15), 'COLOR999': b(color=999), 'STYLE2': b(style=2),
 'STYLE7': b(style=7), 'STYLE63': b(style=63), 'WIDTH31': b(width=31), 'DENS15': b(density=15), 'PEN31': b(pen=31),
 'LEVEL250': b(level=250), 'GRPNAME7': b(name='ab-12_x'), 'ZNEG': b(ztop=-1, zbottom=-2.5), 'EMPTY': [],
 'NEGATIVE': [L(-5, -3, 10, 6)], 'FRACTION': [L(1.0625, 1.1, 5.3333 - 1.0625, 3.14159 - 1.1)],
 'HUGE': [L(1, 1, 999999, 499999)], 'TINY': [L(1, 1, .0001, .0001)], 'ORIGIN': [L(11, 6, 4, 2)],
 'LEVELS2': [L(1, 1, 4, 2, level=1), L(1, 3, 4, 2, level=2)], 'LEVOFF': [L(1, 1, 4, 2, level=1), L(1, 3, 4, 2, level=2)],
 'ARC0': [E(8, 8, r8, r8, 7 * P / 4, P / 4, clockwise=False)], 'ARC0CW': [E(8, 8, r8, r8, P / 4, 7 * P / 4, clockwise=True)],
 'RECTB': [R(1, 1, 4, 2)], 'RECTREV': [R(5, 3, -4, -2)], 'POLY3': [G(8, 8, 2, 3)], 'POLY180': [G(8, 8, 4, 180)],
 'ELLB': [E(8, 8, 8, 4)], 'BRKELL': [E(8, 8, 8, 4, P / 2, 0, clockwise=True)],
 'BEZIER2': [B(1, 1, (2, 6), (5.75, 4.5), (8, 0))],
 'SPLCLAMP': [B(1, 1, (2, 3)), B(3, 4, (3, -2)), B(6, 2, (3, 3))],
 'SPLCLOSE': [B(3, 3, (6, 0)), B(9, 3, (0, 6)), B(9, 9, (-6, 0)), B(3, 9, (0, -6))],
 'TEXTB': [T('Text abc', 2, 2)], 'TEXTPUNC': [T('!"#$%&\'()*+,-./:;<=>?@', 2, 4), T('0123456789', 2, 2)],
 'TEXTSYM': [T('a[b]c', 2, 6), T('d^e_f', 2, 5), T('g{h}i|j~k', 2, 4)],
 'TEXT29': [T(az[:29], 1, 2)], 'TEXT30': [T(az[:30], 1, 2)], 'TEXT31': [T(az[:31], 1, 2)], 'TEXT50': [T(az[:50], 1, 2)],
 'TEXTLONG': [T(az[:72], 1, 2)], 'TEXT3': [T('AA', 2, 8), T('BBBBBB', 3, 6), T('CCCCCCCCCC', 4, 4)],
 'TEXTJR': [T('AA', 11.375, 8), T('BBBBBB', 9.875, 6), T('CCCCCCCCCC', 8.375, 4)],
 'TEXTJC': [T('AA', 11.6875, 8), T('BBBBBB', 10.9375, 6), T('CCCCCCCCCC', 10.1875, 4)],
 'TEXT45': [T('Text abc', 2, 2, angle=P / 4)],
 'LINE2B': [L(2, 2, 4, 1)], 'MOVELINE': [L(10, 10, 4, 1)], 'SWAPLINE': [L(10, 10, -4, -1)], 'ROTLINE': [L(2, 2, 0, math.sqrt(17))],
 'RECT2B': [R(2, 4, 4, 2, angle=0)], 'ROTRECT': [R(2, 4, 4, 2, angle=P / 2)], 'SCLRECT': [R(2, 4, 8, 4)],
 'ARCB': [E(8, 8, 3, 3, 0, P / 2, clockwise=False)], 'IMGARC': [E(12, 8, 3, 3, 0, 3 * P / 2, clockwise=True, angle=P)],
 'IMGRECT': [R(18, 4, 4, -2, angle=P)], 'DELLINE': [L(2, 2, 4, 1)],
 'EXPRECT': [L(2, 4, 4, 0), L(6, 4, 0, 2), L(6, 6, -4, 0), L(2, 6, 0, -2)],
 'UPDPROPS': [L(2, 2, 4, 1, color=3, level=3, width=5, pen=2, style=2, name='upd')],
 'ORDERLC': [ol, oc], 'ORDERCL': [oc, ol], 'SCENE': scene, 'WINSAVE': scene,
 'MANY': [E(1 + 1.25 * i, 1 + 1.25 * j, .25, .25) for j in range(15) for i in range(20)],
 'COPY3': [E(x, 2, 1, 1) for x in (2, 7, 12)],
 'SYMEXPL': [L(8, 8, 0, 3), E(8, 8, 3, 3, 0, P / 2)],
}
S = lambda **k: [dict(kind='symbol', x=8, y=8, library='mylib', **{**dict(sx=1, sy=1, angle=0), **k})]
want.update(SYMBASE=S(color=0, level=0), SYMUNEV=S(sx=2, sy=.5), SYMROT45=S(angle=P / 4), SYMGLOB=S(color=3, level=1, pen=1, style=1, width=1, density=1, name='new'), SYMUNIT2=S(sx=2, sy=2))

def same(a, b):
    if isinstance(b, (int, float)) and not isinstance(b, bool): return abs(a - b) < 2e-4 * max(1, abs(b) * 1e-2)
    if isinstance(b, (list, tuple)): return len(a) == len(b) and all(map(same, a, b))
    return a == b

def load(n): return read2d.objects(os.path.join(F, n + '.2D'))
for n, w in want.items():
    seen.add(n); o, syms = load(n)
    if n in ('MANY', 'COPY3'): o = sorted(o, key=lambda q: (q['y'], q['x']))
    if len(o) != len(w): bad.append('%s: %d objects, typed %d' % (n, len(o), len(w))); continue
    for i, (g, e) in enumerate(zip(o, w)):
        if 'end' in e and e['kind'] == 'bezier': g = dict(g, end=g['d'][2])
        for key, val in e.items():
            if not same(g.get(key), val): bad.append('%s #%d %s: file %r, typed %r' % (n, i, key, g.get(key), val))
if {m['color'] for d in load('SYMGLOB')[1].values() for m in d['members']} != {1}: bad.append('SYMGLOB: members not left in colour 1')

# hatched drawings: number of hatch lines per set, their angle and spacing
def hatch(n, sets, **props):
    seen.add(n); o, _ = load(n)
    for num, (angle, spacing, count) in sets.items():
        h = [q for q in o if q.get('hatch') == num]
        if len(h) != count: bad.append('%s set %d: %d lines, expected %d' % (n, num, len(h), count))
        a = math.radians(angle)
        off = sorted({round(-math.sin(a) * q['x'] + math.cos(a) * q['y'], 2) for q in h})
        if any(abs((y - x) / spacing - round((y - x) / spacing)) > .04 for x, y in zip(off, off[1:])):
            bad.append('%s set %d: spacing not %g' % (n, num, spacing))
        for q in h:
            if abs(-math.sin(a) * q['dx'] + math.cos(a) * q['dy']) > 1e-3: bad.append('%s: line not at %g' % (n, angle)); break
            for key, val in props.items():
                if q[key] != val: bad.append('%s hatch %s %r' % (n, key, q[key])); break
hatch('HHOLES', {1: (45, .5, 38)}); hatch('HNEST', {1: (45, .5, 42)}); hatch('HCROSS', {1: (45, 1, 13), 2: (315, 1, 13)})
hatch('HHEX', {1: (0, 1, 9)}); hatch('HSTYLE', {1: (90, 1, 11)}, style=3, color=3)
seen.add('ALL'); o, syms = load('ALL')
got = sorted(q['kind'] for q in o)
exp = sorted(['line'] * 14 + ['rectangle', 'dimension', 'text', 'text', 'ellipse', 'ellipse', 'ellipse', 'polygon',
             'bezier', 'bezier', 'bezier', 'point', 'symbol'])
if got != exp: bad.append('ALL: %s' % {k: got.count(k) for k in set(got)})
w = struct.unpack_from('<4d', open(os.path.join(F, 'WINSAVE.2D'), 'rb').read(), 130)
if not (same(w[0], 1) and same(w[2], 1) and same(w[3], 7)): bad.append('WINSAVE current window %r' % (w,))

def box(a, b, **k): return dict(box=(a, b), **{**dict(color=1, group='new', name='box', points=8, polys=6), **k})
def cyl(a, b, pts, pol, name='cyl'): return dict(box=(a, b), color=1, group='new', name=name, points=pts, polys=pol)
bb = box((0, 0, 0), (4, 3, 2))
want3 = {'EMPTY3D': [], 'B3BASE': [bb], 'B3NEG': [box((-5, -4, -3), (-1, -1, -1))],
 'B3FRAC': [box((.125, .1, 0), (4.5, 3.25, 2.75))], 'B3LARGE': [box((1000, 1000, 1000), (1004, 1003, 1002))],
 'B3LEVEL7': [bb], 'B3GROUP': [box((0, 0, 0), (4, 3, 2), group='walls')], 'B3COLOR5': [box((0, 0, 0), (4, 3, 2), color=5)],
 'B3TWO': [bb, box((6, 0, 0), (8, 2, 5))], 'B3COPY': [bb, box((6, 0, 0), (10, 3, 2))], 'B3DEL': [bb],
 'B3IMAGE': [box((-4, 0, 0), (-1, 3, 2))], 'B3VIEW': [bb],
 'CYL3': [cyl((-2, -2, 0), (2, 2, 3), 80, 42)], 'FRUSTUM': [cyl((-2, -2, 0), (2, 2, 3), 80, 42)],
 'HALFCYL': [cyl((-2, 0, 0), (2, 2, 3), 42, 23)], 'QUARTCYL': [cyl((0, 0, 0), (2, 2, 3), 26, 15)],
 'SPHERE8': [cyl((-1.97, -1.97, -1.879), (1.97, 1.97, 1.879), 64, 58, 'sphere')],
 'SPHOCT': [cyl((0, 0, 0), (2, 2, 1.932), 74, 59, 'sphere')]}
for n, w in want3.items():
    o = read3d.read(os.path.join(F, n + '.3D'))['objects']
    if len(o) != len(w): bad.append('%s.3D: %d objects, typed %d' % (n, len(o), len(w))); continue
    for g, e in zip(o, w):
        pts = [read3d.world(g, p) for p in g['points']]
        got = dict(box=tuple(tuple(f(q[k] for q in pts) for k in range(3)) for f in (min, max)), color=g['color'],
                   group=g['group'], name=g['name'], points=len(pts), polys=len(g['polygons']))
        for key, val in e.items():
            if not (all(abs(x - y) < 2e-3 for a, b in zip(got[key], val) for x, y in zip(a, b)) if key == 'box' else got[key] == val):
                bad.append('%s.3D %s: file %r, typed %r' % (n, key, got[key], val))
if __name__ == '__main__':
    print('\n'.join(bad) or 'all %d 2D and %d 3D files agree with what was typed' % (len(seen), len(want3)))
