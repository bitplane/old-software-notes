#!/usr/bin/env python3
"""check-fine.py [FOLDER]  -  compares what bcad.py reads from the drawings in testdata/fine with the numbers that were typed."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bcad

D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'testdata', 'fine')
bad = done = 0


def near(a, b, tol=0.01):
    return len(a) == len(b) and all(math.isclose(x, y, abs_tol=tol) for x, y in zip(a, b))


def flat(ps):
    return [c for p in ps for c in p[:2]]


def objects(name):
    lay = bcad.read(open(os.path.join(D, name), 'rb').read())
    return {l['name'].decode(): l['objects'] for l in lay}


def check(name, ok, what):
    global bad, done
    done += 1
    if not ok:
        bad += 1
        print(name, 'WRONG:', what)


def all_of(name):
    return [o for v in objects(name).values() for o in v]


def only(name, n=1):
    o = all_of(name)
    check(name, len(o) == n, f'{len(o)} objects, not {n}')
    return o


def pts(o, ps, name, **kw):
    """points of a polyline, in either direction"""
    got = flat(o['points'])
    rev = flat(o['points'][::-1])
    want = [c for p in ps for c in p]
    check(name, near(got, want) or near(rev, want), f'points {got}, not {want}')
    for k, v in kw.items():
        check(name, o[k] == v, f'{k} {o[k]}, not {v}')


LINE = [(100, 100), (250, 160)]
for n, t in (('LINETHCK', 4), ('LINECENT', 2), ('LINEPHAN', 3)):
    pts(only(n + '.BDF')[0], LINE, n, line=t, color=7)
pts(only('LINEFAR.BDF')[0], [(0, 0), (10000, 11)], 'LINEFAR')
pts(only('LINEZERO.BDF')[0], [(200, 150), (200, 150)], 'LINEZERO')
pts(only('BOXDASH.BDF')[0], [(100, 100), (100, 160), (190, 160), (190, 100), (100, 100)], 'BOXDASH', line=1)
s = math.sqrt(0.5)
turned = [(100 + (x - 100) * s - (y - 100) * s, 100 + (x - 100) * s + (y - 100) * s) for x, y in ((100, 100), (100, 160), (190, 160), (190, 100), (100, 100))]
pts(only('BOXTURN.BDF')[0], turned, 'BOXTURN')
for n, c, r, t in (('CIRCTHCK', (200, 150), 50, 4), ('CIRCBIG', (0, 0), 100000, 0), ('CIRCTINY', (200, 150), 0.01, 0)):
    o = only(n + '.BDF')[0]
    check(n, near(o['center'][:2], c) and math.isclose(o['radius'], r, rel_tol=1e-6) and o['line'] == t, o)


def on(a, cx=200, cy=150, r=50):
    return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))


z = math.degrees(math.atan2(-40, 30))
for n, a, b in (('ARCDASH', 0, 180), ('ARCBIG', 0, 270), ('ARCNEG', 0, -75), ('ARCZERO', z, z + 120), ('ARCTURN', 90, 270), ('ARCMIRR', 180, 105)):
    o = only(n + '.BDF')[0]
    want = [*on(a), *on((a + b) / 2), *on(b)]
    back = [*on(b), *on((a + b) / 2), *on(a)]
    got = flat(o['points'])
    check(n, near(got, want) or near(got, back), f'{got}, not {want}')
o = only('NEGATIVE.BDF', 2)
check('NEGATIVE', near(o[0]['center'][:2], (-200, -50)) and o[0]['radius'] == 30, o[0])
pts(o[1], [(-250, -160), (-100, -100)], 'NEGATIVE')

# texts: letters, corner (the typed point is the top left corner), size, angle, slant
for n, words, w, h, a, sl, top in (('TEXTANG9', 'Gate 12', 10, 10, 90, 0, (120, 130)), ('TEXTNEG', 'Gate 12', 10, 10, -45, 0, (120, 130)),
                                   ('TEXTSLR', 'Gate 12', 10, 10, 0, 345, (120, 130)), ('TEXTTINY', 'Gate 12', .5, .8, 0, 0, (120, 130)),
                                   ('TEXTLONG', ('The quick brown fox jumps over the lazy dog 0123456789. ' * 2)[:90], 4, 6, 0, 0, (20, 130)),
                                   ('TEXTRUS', 'Привет АЯ', 10, 10, 0, 0, (120, 130))):
    o = only(n + '.BDF')[0]
    got = bcad.words(o)
    check(n, got.startswith(words) and (n == 'TEXTRUS' or got == words), repr(got))
    at = (top[0] + h * math.sin(math.radians(a)), top[1] - h * math.cos(math.radians(a)))
    check(n, near(o['at'][:2], at, 1.01), f"corner {o['at'][:2]}, not {at}")
    check(n, near((o['width'], o['height']), (w, h)), 'size')
    check(n, math.isclose(math.degrees(o['angle']), a, abs_tol=.01), 'angle')
    check(n, math.isclose(math.degrees(o['slant']), 360 - sl, abs_tol=.01), f"slant {math.degrees(o['slant'])}")
o = only('TEXTSYM.BDF', 2)
check('TEXTSYM', [bcad.words(x) for x in o] == ['!"#$%&\'()*+,-./:;<=>?@', '[\\]^_`{|}~'], [bcad.words(x) for x in o])

# hatchings and fills
for n, first in (('HATCHBOX', 'polyline'), ('HATCHCIR', 'circle'), ('SOLIDBOX', 'polyline'), ('SOLIDCIR', 'circle')):
    o = only(n + '.BDF', 2)
    check(n, o[-1]['type'] == 'group' and o[0]['type'] == first, [x['type'] for x in o])
    g = o[-1]['objects']
    inside = (lambda p: 99.9 < p[0] < 190.1 and 99.9 < p[1] < 160.1) if 'BOX' in n else (lambda p: math.dist(p[:2], (200, 150)) < 50.4)
    check(n, all(inside(p) for x in g for p in x['points']), 'outside the outline')
    check(n, (len(g) == 1 and g[0]['type'] == 'solid') if 'SOLID' in n else len(g) > 30, len(g))
o = only('HATCHHOL.BDF', 3)
check('HATCHHOL', len(o[-1]['objects']) == 50 and o[0]['radius'] == 20, o[0])
for n, cols in (('REDGREEN', [1, 3]), ('GREENRED', [3, 1])):
    g = only(n + '.BDF', 2)
    check(n, [x['objects'][0]['color'] for x in g] == cols, 'order of colours')
    for x in g:
        x0 = 100 if x['objects'][0]['color'] == 1 else 140
        q = x['objects'][0]['points']
        check(n, {(round(p[0]), round(p[1])) for p in q} == {(x0, x0), (x0 + 80, x0), (x0 + 80, x0 + 80), (x0, x0 + 80)}, q)

# dimensions: the ends of the two extension lines
base = [(100, 150), (220, 180)]


def dim(n, move, groups=1):
    o = [x for x in all_of(n + '.BDF') if x['type'] == 'group']
    check(n, len(o) == groups and all(len(x['objects']) == 9 for x in o), 'group of 9')
    ends = [p[:2] for x in o[:1] for y in x['objects'] if y['type'] == 'polyline' for p in y['points']]
    for p in base:
        check(n, any(near(e, move(p)) for e in ends), f'no end at {move(p)}')


c, s3 = math.cos(math.radians(30)), math.sin(math.radians(30))
dim('DIMTURN', lambda p: (100 + (p[0] - 100) * c - (p[1] - 100) * s3, 100 + (p[0] - 100) * s3 + (p[1] - 100) * c))
dim('DIMMIRR', lambda p: (500 - p[0], p[1]))
dim('DIMSIZE', lambda p: (100 + 2 * (p[0] - 100), 100 + 2 * (p[1] - 100)))
dim('MACDIM', lambda p: p)
o = only('MACROIN2.BDF', 4)
check('MACROIN2', [x['center'][:2] for x in o[:2]] == [(150, 150), (300, 300)], [x.get('center') for x in o[:2]])
dim('MACROIN2', lambda p: p, 2)
mac = only('MACDIM.MCR', 2)
check('MACDIM.MCR', mac[0]['color'] == 3 and mac[0]['radius'] == 15, mac[0])
o = only('DIMANGRD.BDF', 3)
check('DIMANGRD', any(bcad.words(x).startswith('42\x0735') for x in o[2]['objects'] if x['type'] == 'text'), 'text')

o = all_of('CUTPOLY.BDF')
pts(o[0], [(260, 160), (300, 200), (380, 90)], 'CUTPOLY')
pts(o[1], [(100, 100), (125, 130)], 'CUTPOLY')
pts(o[2], [(125, 130), (150, 160), (220, 120), (260, 160)], 'CUTPOLY')
pts(only('SPLCLOSE.BDF')[0], [(100, 100), (150, 160), (220, 120), (100, 100)], 'SPLCLOSE', type='spline')
pts(only('SPLMOVE.BDF')[0], [(x + 150, y + 30) for x, y in ((100, 100), (150, 160), (220, 120), (300, 200), (380, 90))], 'SPLMOVE', type='spline')
l = objects('LAYNAME.BDF')
check('LAYNAME', set(l) == {'abcdefghijklmno', 'default'} and len(l['abcdefghijklmno']) == 1 and not l['default'], list(l))
l = objects('ALL.BDF')
check('ALL', {k: len(v) for k, v in l.items()} == {'notes': 0, 'walls': 6, 'default': 5}, {k: len(v) for k, v in l.items()})
o = only('MANY.BDF', 320)
got = sorted(tuple(sorted((tuple(map(round, p[:2])) for p in x['points']))) for x in o)
check('MANY', got == sorted(((20 + c_ * 20, 20 + r * 20), (30 + c_ * 20, 30 + r * 20)) for r in range(16) for c_ in range(20)), 'the grid')
print(done, 'checks,', bad, 'wrong')
