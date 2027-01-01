#!/usr/bin/env python3
"""check-set.py FOLDER - read every .gc1 and .sym with gc1read.py and compare with the numbers typed when they were drawn."""
import sys, os, glob, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gc1read import read
F = sys.argv[1]; bad = []; n_checks = 0
def near(a, b, tol=1e-9):
    if isinstance(b, (list, tuple)): return len(a) == len(b) and all(near(x, y, tol) for x, y in zip(a, b))
    if isinstance(b, float) or (isinstance(b, int) and not isinstance(b, bool) and isinstance(a, float)): return abs(a - b) <= tol * max(1, abs(b))
    return a == b
def want(name, label, got, exp, tol=1e-9):
    global n_checks; n_checks += 1
    if not near(got, exp, tol): bad.append('%s %s: got %r, typed %r' % (name, label, got, exp))
def load(n):
    p = os.path.join(F, n if '.' in n else n + '.gc1'); return read(p)
def objs(n, *exp, tol=1e-9):
    o = load(n)['blocks']['MAIN']['objects']
    want(n, 'object count', len(o), len(exp))
    for i, (g, e) in enumerate(zip(o, exp)):
        for k, v in e.items():
            if k == 'layer': want(n, '%d layer' % i, load(n)['layers'][g['layer']]['name'], v)
            else: want(n, '%d %s' % (i, k), g.get(k), v, tol)
def L(x1, y1, x2, y2, **k): return dict(type='line', at=[x1, y1], to=[x2, y2], **k)
def C(x, y, r, **k): return dict(type='circle', at=[x, y], radius=r, **k)
def A(x, y, r, a, b, **k): return dict(type='arc', at=[x, y], radius=r, start=math.radians(a), end=math.radians(b), **k)
def P(v, closed=0, **k): return dict(type='polyline', vertices=v, closed=closed, **k)
def R(x1, y1, x2, y2, **k): return P([[x1,y1],[x2,y1],[x2,y2],[x1,y2],[x1,y1]], **k)
def FL(kind, color, v=None, **k): d = dict(type='fill', kind=kind, color=color, **k); d.update({'vertices': v} if v else {}); return d
def T(x, y, s, h=0.3, ang=0, **k): return dict(type='text', at=[x, y], text=s, height=h, angle=math.radians(ang), **k)
def I(name, x, y, sx=1, sy=1, **k): return dict(type='insert', name=name, at=[x, y], scale=[sx, sy], **k)
base = L(1,1,4,3, layer='MAIN', color='#000000', linetype=0, width=0.0)
objs('line-base', base)
objs('line-red', dict(base, color='#ff0000')); objs('line-changed', dict(base, color='#ff0000'))
objs('line-dash', dict(base, linetype=1)); objs('line-wide', dict(base, width=0.1))
for n, on, lk, pr in (('line-layer',1,0,1), ('layer-off',0,0,1), ('layer-locked',1,1,1), ('layer-noprint',1,0,0)):
    objs(n, dict(base, layer='WALLS'), L(1,4,4,4, layer='MAIN'))
    w = [l for l in load(n)['layers'].values() if l['name'] == 'WALLS'][0]
    want(n, 'WALLS on,locked,prints', [w['on'], w['locked'], w['prints']], [bool(on), bool(lk), bool(pr)])
objs('line-moved', L(2,3,5,5)); objs('line-copied', L(1,1,4,3), L(2,3,5,5)); objs('line-rotated', L(1,1,-1,4))
objs('line-scaled', L(1,1,7,5)); objs('line-mirrored', L(9,1,6,3)); objs('line-deleted', L(1,4,4,4))
objs('line-broken', L(1,1,2,1), L(3,1,5,1)); objs('line-extended', L(5,0.5,5,3), L(1,1,5,1))
objs('order-red-first', R(1,1,3,3), FL(-1,'#ff0000'), R(2,2,4,4), FL(-1,'#0000ff'))
objs('order-blue-first', R(2,2,4,4), FL(-1,'#0000ff'), R(1,1,3,3), FL(-1,'#ff0000'))
objs('numbers-negative', L(-3,-2,-1,-1), C(-2,-4,1), dict(type='point', at=[-1.5,-0.5]))
objs('numbers-large', L(0,0,1000000,2000000), C(500000,500000,123456.789))
g = load('numbers-small')['blocks']['MAIN']['objects']
want('numbers-small', 'line', [g[0]['at'], g[0]['to']], [[0.000001,0.000002],[0.000003,0.000004]], 1e-15)
want('numbers-small', 'circle', [g[1]['at'], g[1]['radius']], [[0.000002,0.000002], 0.000001], 1e-15)
objs('numbers-fraction', L(1.123456789012, 2.000000001, 3.3333333333333, 6.6666666666667), tol=1e-11)
objs('arc-base', A(3,3,1,0,90)); objs('arc-swapped', A(3,3,1,90,360) if load('arc-swapped')['blocks']['MAIN']['objects'][0]['end'] > 1 else A(3,3,1,90,0))
objs('arc-across-zero', A(3,3,1,315,45)); objs('circle-base', C(3,3,1))
box = [[1,1],[4,1],[4,3],[1,3],[1,1]]
objs('rect-base', R(1,1,4,3)); objs('rect-solid', R(1,1,4,3), FL(-1,'#000000')); objs('rect-solid-red', R(1,1,4,3), FL(-1,'#ff0000'))
objs('rect-hatch-cross', R(1,1,4,3), FL(4,'#000000')); objs('fill-hole', R(1,1,5,5), FL(-1,'#808080'), R(2,2,4,4), FL(-1,'#ffffff'))
objs('pline-open', P([[1,1],[3,1],[2,3]], 0))
objs('pline-closed', P([[1,1],[3,1],[2,3]], 1))
objs('rect-exploded', L(1,1,4,1), L(4,1,4,3), L(4,3,1,3), L(1,3,1,1))
objs('corner-sharp', L(1,1,4,1), L(1,1,1,4)); objs('corner-filleted', L(1.5,1,4,1), L(1,1.5,1,4), A(1.5,1.5,0.5,180,270))
objs('text-base', T(1,1,'Test')); objs('text-angle45', T(1,1,'Test', ang=45)); objs('text-tall', T(1,1,'Test', 0.6))
objs('text-changed', T(1,1,'Changed')); objs('text-after-dxf', T(1,1,'Test'))
objs('text-accents', T(1,1,'\u00c0\u00e9\u00ee\u00f5\u00fc \u00e7\u00f1\u00df\u00d8'), T(1,2,'45\u00b0 \u00b12 \u00b5m \u00a3 \u20ac'))
objs('text-long', T(0.5,5,''.join('word%d ' % i for i in range(30)), 0.1))
objs('text-two-lines', T(1,3,'first\r\nsecond'))
objs('circle-symbol-once', I('ROUND',2,2)); objs('circle-symbol-twice', I('ROUND',2,2), I('ROUND',5,2,2,2))
objs('symbol-nested', I('NEST',3,3), I('NEST',3,6,2,2))
objs('symbol-library', I('CAR',3,3), I('N_ARROW',5,6))
objs('round.sym', C(0,0,0.5), L(0,0,1,0)); objs('nest.sym', I('ROUND',1,1), R(0.25,0.25,2.5,1.75))
for n in ('base-point','plot-scale-4','plot-metric','page-origin','units-feet','units-scientific','units-4-places','grid-shown','view-zoomed','page-a4','page-landscape'):
    objs(n, base)
h = lambda n: load(n)['header']
for n, k, v in (('line-base','plot_scale',1.0), ('plot-scale-4','plot_scale',4.0), ('plot-metric','plot_scale',2.54), ('plot-metric','metric',1),
        ('page-origin','page_origin',[-2.0,-3.0]), ('line-base','number_format',101), ('units-feet','number_format',103), ('units-scientific','number_format',102),
        ('units-4-places','decimals',4), ('grid-shown','grid_shown',1), ('grid-shown','grid_step',[0.5,0.5]), ('line-base','grid_shown',0)):
    want(n, k, h(n)[k], v)
for n, o, s in (('line-base',1,1), ('page-landscape',2,1), ('page-a4',1,9)):
    want(n, 'paper', [h(n)['paper']['orientation'], h(n)['paper']['paper_size']], [o, s])
want('base-point', 'base', load('base-point')['blocks']['MAIN']['base'], [2.0, 2.5])
v = h('view-zoomed')['view']; want('view-zoomed', 'view is smaller than page', v[3] - v[1] < 3, True)
objs('many-objects', *[o for j in range(20) for i in range(10) for o in (L(.5+i*.75, .5+j*.5, 1+i*.75, .75+j*.5), C(.75+i*.75, .75+j*.5, .1))])
def dim(n, text, lines, arrows, scale=0.2):
    o = load(n)['blocks']['MAIN']['objects']
    want(n, 'text', [x['text'] for x in o if x['type'] == 'text'], [text])
    want(n, 'dimension line', [x for x in o if x['type'] == 'line'][0]['at'] + [x for x in o if x['type'] == 'line'][0]['to'], lines, 1e-9)
    want(n, 'arrows', [x['at'] for x in o if x['type'] == 'insert'], arrows, 1e-9)
    want(n, 'arrow scale', [x['scale'][0] for x in o if x['type'] == 'insert'], [scale]*len(arrows))
for n, t, s in (('dim-horizontal','4.00',0.2), ('dim-override','about4',0.2), ('dim-arrow-large','4.00',0.5)):
    dim(n, t, [1,4,5,4], [[1,4],[5,4]], s)
dim('dim-vertical', '2.00', [6,1,6,3], [[6,1],[6,3]])
q = [[0.615384615385, 4.576923076923], [3.615384615385, 6.576923076923]]
dim('dim-parallel', '3.61', [1,4,4,6], [q[0], q[1]])
dim('dim-radial', '1.00', [3.894427191, 5.4472135955, 5, 6], [[3.894427191, 5.4472135955]])
dim('dim-leader', 'Corner', [5,3,6,4], [[5,3]])
for p in sorted(glob.glob(os.path.join(F, '*.gc1')) + glob.glob(os.path.join(F, '*.sym'))):
    r = read(p)
    if r['unknown']: bad.append('%s unknown records %r' % (os.path.basename(p), r['unknown']))
for n in ('offset','dxf-imported','circle-symbol-once','circle-symbol-twice','symbol-nested'):
    r = load(n); print(n, {k: [(o['type'][:4], len(o.get('vertices', []))) for o in b['objects']] for k, b in r['blocks'].items()}, r['dxf_values'])
print('offset', [(o['type'], o['at'], o.get('to', o.get('radius'))) for o in load('offset')['blocks']['MAIN']['objects']])
print(len(glob.glob(os.path.join(F, '*.gc1')) + glob.glob(os.path.join(F, '*.sym'))), 'files read,', n_checks, 'checks,', len(bad), 'differ'); print('\n'.join(bad[:40]))
