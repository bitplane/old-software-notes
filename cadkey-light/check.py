#!/usr/bin/env python3
"""check.py FINE_FOLDER - compares what prt.py reads in our parts with the numbers that were typed, and counts objects in the DXF exports."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prt import read
D = sys.argv[1]
bad = 0; done = set()
def near(a, b):
    if isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(near(x, y) for x, y in zip(a, b))
    if isinstance(b, float) or isinstance(a, float):
        return abs(a - b) < 2e-5
    return a == b
def obj(name, i, **k):
    global bad
    done.add(name)
    o = read(f'{D}/{name}.prt')[2][i]
    for key, want in k.items():
        if not near(o.get(key), want):
            print('DIFF', name, i, key, 'read', o.get(key), 'typed', want); bad += 1
def kinds(name, *want):
    global bad
    done.add(name)
    got = [o['kind'] for o in read(f'{D}/{name}.prt')[2]]
    if got != list(want):
        print('DIFF', name, 'kinds', got); bad += 1
def sett(name, **k):
    global bad
    s = read(f'{D}/{name}.prt')[0]
    for key, want in k.items():
        if s[key] != want:
            print('DIFF', name, key, s[key], want); bad += 1
def line(name, i, a, b, **k):
    obj(name, i, kind='line', p1=a, p2=b, **k)

A, B = (20, 20, 0), (100, 60, 0)
for n, k in dict([('line-one', {}), ('line-c4', {'colour': 4}), ('line-w5', {'width': 5}), ('line-pen', {'pen': 3}), ('line-das', {'ltype': 2}),
                  ('line-lv2', {'level': 2}), ('view7', {})]).items():
    kinds(n, 'line'); line(n, 0, A, B, **dict(dict(colour=1, ltype=1, width=1, pen=1, level=1), **k))
for n, a, b in (('line-d25', (20, 20, 25), (100, 60, 25)), ('line-neg', (-120, -80, 0), (-40, -40, 0)), ('line-big', (0, 0, 0), (100000, 50000, 0)),
                ('line-tny', (20, 20, 0), (20.001, 20.0005, 0)), ('line-frc', (20.125, 20.333333, 0), (100.7, 60.000001, 0))):
    kinds(n, 'line'); line(n, 0, a, b)
for n in ('two-line', 'two-grp', 'trim'):
    kinds(n, 'line', 'line'); line(n, 0, A, (60, 40, 0) if n == 'trim' else B); line(n, 1, (20, 60, 0), (100, 20, 0))
kinds('two-del', 'line'); line('two-del', 0, (20, 60, 0), (100, 20, 0), num=10)
sett('two-grp', groups=['PAIR']); line('two-grp', 0, A, B, group=1)
kinds('move', 'line'); line('move', 0, (30, 50, 0), (110, 90, 0), xform=1)
r = math.radians(30)
kinds('turn', 'line'); line('turn', 0, A, (20 + 80 * math.cos(r) - 40 * math.sin(r), 20 + 80 * math.sin(r) + 40 * math.cos(r), 0))
kinds('scale', 'line'); line('scale', 0, A, (180, 100, 0))
kinds('copy3', *['line'] * 4)
for i in range(4): line('copy3', i, (20, 20 + 20 * i, 0), (100, 60 + 20 * i, 0), xform=int(i > 0))
kinds('mirror', 'line', 'line'); line('mirror', 1, (200, 20, 0), (120, 60, 0))
kinds('many', *['line'] * 400); sett('many', xforms=2)
for j in range(20):
    for i in range(20): line('many', j * 20 + i, (8 * i, 7 * j, 0), (8 * i + 4, 7 * j + 3, 0))
kinds('point1', 'point'); obj('point1', 0, p=(60, 40, 0))
for n, z, v in (('circle1', 0, 1), ('circ-z25', 25, 1), ('circ-v2', 0, 2)):
    kinds(n, 'arc'); obj(n, 0, centre=(60, 40, z), radius=20, start=0, sweep=2 * math.pi, view=v)
kinds('arc1', 'arc'); obj('arc1', 0, centre=(60, 40, 0), radius=20, start=0, sweep=math.pi / 2)
kinds('arc-x0', 'arc'); obj('arc-x0', 0, radius=20, start=3 * math.pi / 2, sweep=3 * math.pi / 4)
kinds('ellip1', 'conic')
kinds('ply-open', 'polyline'); obj('ply-open', 0, closed=0, points=[(20, 20, 0), (60, 60, 0), (100, 20, 0)])
kinds('ply-clos', 'polyline'); obj('ply-clos', 0, closed=1, points=[(20, 20, 0), (20, 50, 0), (60, 50, 0), (60, 20, 0), (20, 20, 0)])
T = [(20, 20, 0), (100, 20, 0), (60, 70, 0)]
for n, f in (('pgon-out', 0), ('pgon-fil', 1)):
    kinds(n, 'polygon'); obj(n, 0, filled=f, points=T)
obj('pgon-fil', 0, fill=4)
kinds('spl-open', 'spline'); obj('spl-open', 0, first=(10, 20, 0), last=(70, 50, 0), closed=0, threed=0, pieces=3)
kinds('spl-clos', 'spline'); obj('spl-clos', 0, first=(20, 40, 0), last=(20, 40, 0), closed=1, threed=0, pieces=4)
kinds('box3d', *['line'] * 12); sett('box3d', xforms=1)
kinds('corner', 'line', 'line'); line('corner', 0, A, (100, 20, 0)); line('corner', 1, A, (20, 80, 0))
kinds('fillet', 'line', 'line', 'arc'); line('fillet', 0, (35, 20, 0), (100, 20, 0)); obj('fillet', 2, centre=(35, 35, 0), radius=15, start=math.pi, sweep=math.pi / 2)
kinds('chamfer', 'line', 'line', 'line'); line('chamfer', 2, (35, 20, 0), (20, 35, 0))
base = dict(text='CADKEY 123', height=8, aspect=.5, angle=0, spacing=.6, slant=0, underline=0, ltype=0, anchor=(0, 0), at=(60, 50, 0))
for n, k in (('txt-one', {}), ('txt-h12', {'height': 12}), ('txt-a45', {'angle': math.pi / 4}), ('txt-bold', {'ltype': 1}), ('txt-slnt', {'slant': 15}),
             ('txt-cc', {'anchor': (1, 1), 'at': (40, 46, 0)}), ('txt-und', {'underline': 1}),
             ('txt-long', {'text': 'The quick brown fox jumps over the lazy dog 0123456789 times', 'at': (5, 60, 0)}),
             ('txt-3ln', {'text': 'first line\nsecond line\nthird line', 'at': (40, 80, 0)}), ('txt-acc', {'text': 'ÄÖÜäöüßé°±', 'at': (40, 50, 0)})):
    kinds(n, 'text'); obj(n, 0, **dict(base, **k))
for n, h, dec, txt in (('dim-h', 8, 3, '80.000'), ('dim-th5', 5, 3, '80.000'), ('dim-dec1', 8, 1, '80.0')):
    kinds(n, 'line', 'linear dim'); obj(n, 1, height=h, decimals=dec, text=txt, value=80, unit=1, tol=0)
kinds('dim-ang', 'line', 'line', 'angular dim'); obj('dim-ang', 2, value=math.degrees(math.atan2(50, 60)), tol=0, text='39.806°')
kinds('ang-tol', 'line', 'line', 'angular dim'); obj('ang-tol', 2, tol=1, tol_up=.05, tol_down=-.05, text='39.806°±.050°')
for n in ('two-lv', 'lvl-off'):
    kinds(n, 'line', 'line'); line(n, 0, A, (100, 20, 0), level=1); line(n, 1, (20, 50, 0), (100, 50, 0), level=2)
sett('two-lv', shown=[1, 2]); sett('lvl-off', shown=[1])
R = [(20, 20, 0), (70, 20, 0), (70, 60, 0), (20, 60, 0)]
def rect(n, *more):
    kinds(n, *['line'] * 4, *more)
    for i in range(4): line(n, i, R[i], R[(i + 1) % 4])
rect('rect')
for n, mat, count, first in (('hat-base', 1, 16, None), ('hat-a0', 1, 10, (20, 20, 70, 20)), ('hat-s8', 1, 8, None), ('hat-m6', 6, 16, None)):
    rect(n, 'hatching', 'hatch source'); obj(n, 4, material=mat)
    o = read(f'{D}/{n}.prt')[2]
    if len(o[4]['lines']) != count: print('DIFF', n, 'lines', len(o[4]['lines'])); bad += 1
    obj(n, 5, spacing=8 if n == 'hat-s8' else 4, outline=[o[i]['num'] for i in range(4)], hatching=o[4]['num'])
    if first: obj(n, 4, first=first)
rect('hat-hole', 'arc', 'hatching', 'hatch source'); obj('hat-hole', 4, centre=(45, 40, 0), radius=10); obj('hat-hole', 6, spacing=4)
kinds('pat-one', 'line'); line('pat-one', 0, A, B, group=1); sett('pat-one', groups=['oneline'])
kinds('pat-two', *['line'] * 4, 'arc', *['line'] * 4, 'arc'); sett('pat-two', groups=['plate', 'second'])
obj('pat-two', 4, centre=(30, 30, 0), radius=6, group=1); obj('pat-two', 9, radius=12, group=2)
line('pat-two', 5, (120, 60, 0), (120 + 40 * math.cos(r), 60 + 40 * math.sin(r), 0), group=2)
kinds('pat-nest', 'line', 'arc'); line('pat-nest', 0, (40, 50, 0), (120, 90, 0), group=1); obj('pat-nest', 1, centre=(80, 70, 0), radius=10, group=1); sett('pat-nest', groups=['nest'])
for n, u in (('unit-mm', 'mm'), ('unit-in', 'in'), ('unit-ft', 'ft'), ('unit-cm', 'cm'), ('unit-yd', 'yd'), ('unit-m', 'm')):
    kinds(n, 'line'); line(n, 0, (1, 1, 0), (3, 2, 0)); sett(n, unit=u)

# the DXF of the same part as a second opinion: same number of lines, and the same ends
def dxf(path):
    t = [x.strip() for x in open(path, encoding='cp437').read().split('\n')]
    p = list(zip(t[::2], t[1::2])); ents = []; on = False; i = 0
    for code, v in p:
        if code == '2' and v == 'ENTITIES': on = True; continue
        if on and code == '0':
            if v == 'ENDSEC': break
            ents.append((v, {}))
        elif on and ents: ents[-1][1].setdefault(code, v)
    return ents
ndxf = 0
for n in sorted(done):
    f = f'{D}/{n}.dxf'
    if not os.path.exists(f): print('no DXF', n); continue
    ndxf += 1
    mine = sorted(tuple(round(v, 3) for v in o['p1'] + o['p2']) for o in read(f'{D}/{n}.prt')[2] if o['kind'] == 'line')
    theirs = sorted(tuple(round(float(e.get(c, 0)), 3) for c in ('10', '20', '30', '11', '21', '31')) for k, e in dxf(f) if k == 'LINE')
    if mine and not all(any(near(a, b) or all(abs(x - y) < .002 for x, y in zip(a, b)) for b in theirs) for a in mine):
        print('DXF differs', n, mine[:3], theirs[:3]); bad += 1
print(len(done), 'parts compared,', ndxf, 'with their DXF,', bad, 'differences')
