#!/usr/bin/env python3
"""Compare what fp2read.py reads from testdata/fine with the numbers typed into the program.  python3 -I check.py DIR"""
import sys, os, glob, math
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import fp2read as R
D = sys.argv[1]; n = 0; bad = []
def rec(name): return R.read(f'{D}/{name}.fp2')[1]
def rnd(p): return [(round(x, 2) + 0, round(y, 2) + 0) for x, y in p]
def want(name, got, exp):
    global n; n += 1
    if got != exp: bad.append((name, 'got', got, 'want', exp))
def ln(x0, y0, x1, y1): return [(x0, y0), (x1, y1)]
def lines(name, *exp):              # each: (colour, fill, line, closed, points)
    want(name, [(r['colour'], r['fill'], r['line'], r['closed'], rnd(r['points'])) for r in rec(name)], list(exp))
def L(pts, c=9, fill=6, line=0, closed=False): return (c, fill, line, closed, pts)
rect = [(0, 0), (0, 60), (120, 60), (120, 0)]
def R_(**k): return L(k.pop('pts', rect), closed=True, **k)
base = L(ln(0, 0, 120, 0))
want('empty', rec('empty'), []); want('line-deleted', rec('line-deleted'), [])
for f in ('line-base', 'line-one-deleted', 'view-scale-4ft', 'grid-2ft'):
    lines(f, L(ln(0, 0, 60, 0)) if f == 'view-scale-4ft' else base)
lines('line-moved', L(ln(0, 24, 120, 24))); lines('line-long', L(ln(0, 0, 144, 0))); lines('line-diagonal', L(ln(0, 0, 120, 60)))
lines('line-red', L(ln(0, 0, 120, 0), c=12)); lines('line-dashed', L(ln(0, 0, 120, 0), line=2))
lines('line-two', base, L(ln(0, 24, 120, 24))); lines('line-negative', L(ln(-120, -60, -24, -24)))
lines('line-moved-by-move', L(ln(0, 48, 120, 48))); lines('line-rotated', L(ln(0, 0, 0, 120))); lines('line-copied', base, L(ln(0, -48, 120, -48)))
lines('colours-16', *[L(ln(0, 180 - 12 * k, 120, 180 - 12 * k), c=k) for k in range(16)])
lines('line-styles', *[L(ln(0, 60 - 12 * k, 120, 60 - 12 * k), line=k) for k in range(6)])
boxes = []
for k in range(12):
    X, Y = -180 + 60 * (k % 6), 60 - 60 * (k // 6)
    boxes.append(L([(X, Y), (X, Y + 36), (X + 48, Y + 36), (X + 48, Y)], fill=k, closed=True))
lines('fill-styles', *boxes)
lines('rect-base', R_()); lines('rect-fill-solid', R_(fill=11)); lines('rect-fill-hatch', R_(fill=2)); lines('rect-dashed', R_(line=2)); lines('rect-red', R_(c=12))
lines('rect-scaled', R_(pts=[(0, 0), (0, 96), (192, 96), (192, 0)])); lines('rect-corner-moved', R_(pts=[(0, 0), (0, 60), (168, 96), (120, 0)]))
for f, rx, ry in (('circle-r60', 60, 60), ('circle-r72', 72, 72), ('ellipse', 120, 48)):
    r, = rec(f); want(f, (len(r['points']), max(abs((x / rx) ** 2 + (y / ry) ** 2 - 1) for x, y in r['points']) < 1e-4), (32, True))
for f, m, first, last in (('arc-ccw', 11, (60, 0), (0, 60)), ('arc-clicked-reverse', 11, (60, 0), (0, 60)), ('arc-across-0', 9, (48, -36), (48, 36))):
    r, = rec(f); p = rnd(r['points']); want(f, (len(p), p[0], p[-1]), (m, first, last))
for f, s in (('polygon-3', 3), ('polygon-5', 5), ('polygon-6', 6)):
    r, = rec(f); want(f, (len(r['points']), rnd(r['points'])[0], r['closed'], {round(math.hypot(*p), 2) for p in r['points']}), (s, (60, 0), True, {60.0}))
tri = [(0, 0), (120, 0), (96, 72)]
lines('filled-triangle', L([(0, 0), (120, 0), (60, 72)], fill=11, closed=True)); lines('filled-triangle-red', L([(0, 0), (120, 0), (60, 72)], c=12, fill=11, closed=True))
lines('triangle', L(tri, fill=11, closed=True)); lines('triangle-flip-horiz', L([(120 - x, y) for x, y in tri], fill=11, closed=True))
lines('triangle-flip-vert', L([(x, 72 - y) for x, y in tri], fill=11, closed=True))
blue = L([(0, 0), (0, 72), (96, 72), (96, 0)], fill=11, closed=True); red = L([(48, 36), (48, 108), (144, 108), (144, 36)], c=12, fill=11, closed=True)
lines('order-red-front', blue, red); lines('order-red-sent-back', red, blue)
r, = rec('freehand'); want('freehand', (len(r['points']), rnd(r['points'])[0], rnd(r['points'])[-1]), (8, (0, 0), (120, 0)))
# at 1" = 32' and 1' the clicks land off the grid; these are the stored points (sizes agree with the DXF)
lines('large-coordinates', L(ln(-1236, -696, 1260, 648))); lines('fraction-coordinates', L(ln(0.38, -0.75, 13, 5.88)))
r = rec('many-lines'); want('many-lines', (len(r), r[-1]['number'], {round(abs(x['points'][1][0] - x['points'][0][0]), 2) for x in r}), (256, 256, {120.0}))
# text
def txt(f, s='SAMPLE TEXT', font='Arial', c=0, style=(False, False, False), size=24, at=(0, 0), ang=0):
    r = rec(f); r = r[-1] if f.startswith('layer') else r[0]
    want(f, (r['text'], r['font'], r['colour'], (r['italic'], r['bold'], r['underline']), r['size'], rnd([r['at']])[0], round(math.degrees(r['angle']))),
         (s, font, c, style, size, at, ang))
txt('text'); txt('text-45deg', ang=45); txt('text-90deg', ang=90); txt('text-size-4ft', size=48); txt('text-times', font='Times New Roman')
txt('text-bold-italic-underline', style=(True, True, True)); txt('text-red', c=12); txt('text-accents', s='Café Über 45° ±2')
txt('text-long', s='ABCDEFGHIJ' * 6, at=(-288, 0)); txt('text-two', s='FIRST'); txt('layers-all-on', s='LABEL', at=(0, 24)); txt('layer-text-off', s='LABEL', at=(0, 24))
want('text-two 2nd', (rec('text-two')[1]['text'], rnd([rec('text-two')[1]['at']])[0]), ('SECOND', (0, -48)))
for f, p in (('dim-horizontal', [(0, 0), (120, 0)]), ('dim-aligned', [(0, 0), (96, 72)])):
    r, = rec(f); want(f, rnd(r['points']), p)
r, = rec('dim-vertical'); want('dim-vertical', sorted(rnd(r['points'])), [(0, 0), (0, 96)])
a, d = rec('metric-dimension'); want('metric', (rnd(a['points']), rnd(d['points'])), ([(0, 0), (120, 0)], [(0, 0), (118.11, 0)]))
# walls
def walls(f, *ends):
    w = [r for r in rec(f) if r['type'] == 'wall']
    want(f, [(rnd(r['ends']), r['thickness'], r['height']) for r in w], [(e, 6, 96) for e in ends])
full = [(-120, 0), (120, 0)]
for f in ('wall', 'wall-flipped', 'wall-dimensioned', 'wall-door', 'wall-door-at-60', 'wall-window', 'wall-door-window'): walls(f, full)
walls('wall-short', [(-60, 0), (60, 0)]); walls('wall-corner', full, [(120, 0), (120, -96)])
walls('wall-room', [(-120, 48), (120, 48)], [(120, 48), (120, -96)], [(120, -96), (-120, -96)], [(-120, -96), (-120, 48)])
want('flip face', (rnd(rec('wall')[0]['face2'])[0][1], rnd(rec('wall-flipped')[0]['face2'])[0][1]), (6, -6))
def holes(f, *exp): want(f + ' holes', [(r['type'], r['along'], r['width'], r['height'], r['sill']) for r in rec(f) if r['type'] in ('door', 'window')], list(exp))
holes('wall-door', ('door', 104, 32, 84, 0)); holes('wall-door-at-60', ('door', 164, 32, 84, 0)); holes('wall-window', ('window', 90, 60, 48, 36))
holes('wall-door-window', ('door', 44, 32, 84, 0), ('window', 150, 60, 48, 36))
want('wall dim', [r['type'] for r in rec('wall-dimensioned')], ['wall', 'dimension'])
# other building objects
lines('floor', (rec('floor')[0]['colour'], 11, 0, True, [(0, 0), (120, 0), (120, 96), (0, 96), (0, 0)]))
for f, c, fill, p in (('area', 1, 8, [(0, 0), (120, 0), (60, 72)]), ('railing', 9, 6, ln(0, 0, 120, 0)), ('wire', 2, 6, ln(0, 0, 120, 0))):
    r, = rec(f); want(f, (rnd(r['points']), r['colour']), (p, c))
def stair(f, at, ang):
    r, = rec(f); want(f, (r['width'], r['rise'], r['run'], r['steps'], rnd([r['at']])[0], round(math.degrees(r['angle']))), (36, 96, 168, 10, at, ang))
stair('stairs-straight', (0, 0), 0); stair('stairs-straight-moved', (48, -96), 90)
def spiral(f, at, dia, a0, a1):
    r, = rec(f); want(f, (rnd([r['at']])[0], r['diameter'], round(math.degrees(r['start angle'])), round(math.degrees(r['end angle']))), (at, dia, a0, a1))
spiral('stairs-spiral', (0, 0), 120, 0, 90); spiral('stairs-spiral-moved', (-120, 48), 144, 90, 180)
# symbols
def sym(f, *exp):
    want(f, [(r['name'], len(r['parts']), rnd(r['corners'])) for r in rec(f)], list(exp))
T = lambda cx, cy, w, h: [(cx - w / 2, cy + h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy - h / 2)]
sym('symbol-own', ('Test table', 2, T(0, 0, 96, 60))); sym('symbol-twice', ('Test table', 2, T(0, 0, 96, 60)), ('Test table', 2, T(144, 0, 96, 60)))
r, = rec('symbol-clock-radio'); want('clock', (r['name'], r['width'], r['depth'], len(r['parts'])), ('Appliance : Clock Radio', 10.5, 6.25, 25))
for f, c in (('symbol-rotated', [(-30, -48), (-30, 48), (30, -48)]), ('symbol-stretched', [(-48, 36), (96, 36), (-48, -30)]),
             ('symbol-clock-flipped', [(5.25, 3.12), (-5.25, 3.12), (5.25, -3.12)])):
    r, = rec(f); want(f, rnd(r['corners']), c)
lines('symbol-broken', *[(r['colour'], r['fill'], r['line'], r['closed'], rnd(r['points'])) for r in rec('symbol-own')[0]['parts']])
want('levels', [(r['level'], rnd(r['points'])) for r in rec('two-levels')], [(1, ln(0, 0, 120, 0)), (2, ln(0, 48, 120, 48))])
want('levels on 2', rec('two-levels-saved-on-2'), rec('two-levels'))
want('grid', [R.read(f'{D}/{f}.fp2')[0]['grid'] for f in ('line-base', 'grid-2ft')], [12, 24])
want('everything', [r['type'] for r in rec('everything')].count('wall'), 4)
files = glob.glob(D + '/*.fp2')
for p in files: R.read(p)
print(len(files), 'files read to the last byte;', n, 'checks,', len(bad), 'differ')
for b in bad: print(*b)
