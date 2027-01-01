"""check.py DIR - compare what readdsn.py reads from DIR/*.dsn with the numbers that were typed into the IGES files"""
import sys, os, math
import readdsn
A = lambda c, r, s=(1,0,0), w=360, **k: ('arc', dict(centre=c, normal=(0,0,1), start=s, sweep=math.radians(w), radius=r, **k))
L = lambda a, b, **k: ('line', dict(p1=a, p2=b, **k))
B = ((1,1,0), (4,1,0))
CUBIC = [(1,1,0), (2,3,0), (4,3,0), (5,1,0)]
want = {
 'line-base': [L(*B, layer=1, colour=15)], 'line-mm': [L(*B)], 'line-red': [L(*B, colour=12)], 'line-blue': [L(*B, colour=9)],
 'line-layer5': [L(*B, layer=5)], 'line-end-moved': [L((1,1,0), (4,2,0))], 'line-z': [L((1,1,0), (4,1,2.5))],
 'line-reversed': [L((4,1,0), (1,1,0))], 'line-negative': [L((-1,-1,-1), (-4,-1,-1))], 'line-huge': [L((0,0,0), (1000000,250000,0))],
 'line-tiny': [L((0,0,0), (0.000125,0.0000625,0))], 'matrix': [L((5,1,0), (5,4,0))], 'empty': [],
 'point': [('point', dict(p=(1,2,3)))], 'circle': [A((3,3,0), 1)], 'arc-0-90': [A((3,3,0), 2, w=90)],
 'arc-270-90': [A((3,3,0), 2, s=(0,-1,0), w=180)], 'composite': [L((1,1,0),(3,1,0)), A((3,2,0), 1, s=(0,-1,0), w=90), L((4,2,0),(4,4,0))],
 'ellipse': [('curve', dict(order=3, n=9))], 'group': [L(*B), A((3,3,0), 1), L(*B), A((3,3,0), 1)],
 'subfigure': [L((2,2,0),(3,2,0)), L((2,4,0),(4,4,0))],
 'many': [('point', dict(p=(i*0.4, j*0.35, 0))) for j in range(15) for i in range(20)],
 'nurbs-cubic': [('curve', dict(order=4, n=4, points=CUBIC, knots=[0,0,0,0,1,1,1,1], weights=[1,1,1,1]))],
 'nurbs-weight': [('curve', dict(order=4, n=4, points=CUBIC, weights=[1,3,1,1]))],
 'polyline-open': [('polyline', dict(points=[(1,1,0),(3,1,0),(3,2,0),(5,4,1)]))],
 'polyline-closed': [('polyline', dict(points=[(1,1,0),(4,1,0),(2.5,3,0),(1,1,0)]))],
 'surf-flat': [('surface', dict(colour=15, points=[(1,1,0),(4,1,0),(1,3,0),(4,3,0)]))],
 'surf-flat-red': [('surface', dict(colour=12, points=[(1,1,0),(4,1,0),(1,3,0),(4,3,0)]))],
}
def same(a, b):
    if isinstance(b, (list, tuple)): return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return abs(a-b) <= 1e-9*max(1, abs(b))
ok = n = 0
for name, w in want.items():
    d = open(os.path.join(sys.argv[1], name+'.dsn'), 'rb').read(); x = readdsn.read(d); es = x['entities']
    bad = [] if x['end'] == len(d) else ['not read to the end']
    if len(es) != len(w): bad.append('%d entities, typed %d' % (len(es), len(w)))
    for i, (e, (kind, f)) in enumerate(zip(es, w)):
        if e['kind'] != kind: bad.append('%d: %s not %s' % (i, e['kind'], kind)); continue
        bad += ['%d.%s %r != %r' % (i, k, e[k], v) for k, v in f.items() if not same(e[k], v)]
    n += 1; ok += not bad
    if bad: print(name, bad[:3])
print('%d of %d files match the typed numbers' % (ok, n))
others = sorted(set(f[:-4] for f in os.listdir(sys.argv[1]) if f.endswith('.dsn')) - set(want))
print('without expectations:', others)
