#!/usr/bin/env python3
"""Compare the reader's output for testdata/fine with the numbers that were typed: check_set.py FINE_DIR"""
import sys, os
from math import cos, sin, radians
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from read_vectoria import read

def chain(n, o=0): return [(o + i, o + i + 1) for i in range(n - 1)]
def rect4(p, q, plane='xz', t=0):
    """corners in the program's order: origin, opposite, (opposite a, origin b), (origin a, opposite b)"""
    (a0, b0), (a1, b1) = p, q
    put = {'xz': lambda a, b: (a, t, b), 'xy': lambda a, b: (a, b, t), 'yz': lambda a, b: (t, a, b)}[plane]
    return [put(a0, b0), put(a1, b1), put(a1, b0), put(a0, b1)], [(0, 2), (2, 1), (1, 3), (3, 0)]
def extrude(pts, edges, axis, to):
    n = len(pts)
    top = [tuple(to if i == axis else c for i, c in enumerate(p)) for p in pts]
    return pts + top, edges + [(i, i + n) for i in range(n)] + [(a + n, b + n) for a, b in edges]
def ellipse(cx, cy, rx, ry, plane='xz', t=0):
    """25 points, 0.25 radian apart; the last edge closes the gap"""
    put = {'xz': lambda a, b: (a, t, b), 'xy': lambda a, b: (a, b, t), 'yz': lambda a, b: (t, a, b)}[plane]
    return [put(cx + rx * cos(.25 * k), cy + ry * sin(.25 * k)) for k in range(25)], chain(25) + [(24, 0)]
def revol(prof, steps, angle):
    return [(x * cos(radians(angle * k / steps)), -x * sin(radians(angle * k / steps)), z) for k in range(steps + 1) for x, z in prof]
def move(sh, f): return [f(*p) for p in sh[0]], sh[1]

rect = rect4((-30, 30), (30, -30))
tri = [(10, 10, 10), (50, 10, 10), (10, 10, 40), (10, 10, 10)]
base = extrude(tri, chain(4), 1, 30)
circle20 = ellipse(0, 0, 20, 20)
def both(a, b, joined=False):
    n = len(a[0])
    e = a[1] + ([(i, i + n) for i in range(n)] if joined else []) + [(x + n, y + n) for x, y in b[1]]
    return a[0] + b[0], e
r1, r2 = rect4((-60, 30), (-20, -10)), rect4((20, 40), (60, 0))
pl = [(-40, -20), (-10, 30), (20, -10), (50, 20)]

# name: {object number: (points, edges)}; None for edges = only the number of edges is checked
E = {
    'POINT': ([(20, -30, 10)], [(0, 0)]),
    'LINE': ([(-40, 0, 0), (50, 0, 0)], chain(2)),
    'PLINE': ([(x, 0, z) for x, z in pl], chain(4)),
    'PCLOSE': ([(-30, 0, -20), (40, 0, -20), (0, 0, 40), (-30, 0, -20)], chain(4)),
    'RECT': rect, 'DESTR': rect,
    'RECTXY': rect4((-30, -20), (40, 20), 'xy'),
    'RECTYZ': rect4((-30, 30), (30, -30), 'yz'),
    'RECTD': rect4((-30, 30), (30, -30), t=30),
    'OFFGRID': ([(x, 7, z) for x, z in [(-43, -27), (-11, 38), (29, -5), (57, 23)]], chain(4)),
    'CIRCLE': ellipse(0, 0, 40, 40),
    'ELLIPSE': ellipse(0, 0, 60, 20),
    'ELLXY': ellipse(30, 30, 20, 10, 'xy'),       # clicked at Y=-30, stored at Y=+30
    'ELLYZ': ellipse(20, 10, 30, 15, 'yz'),
    'PRISM': extrude([(-20, -10, -20), (40, -10, -20), (-20, -10, 30), (-20, -10, -20)], chain(4), 1, 30),
    'SURF': extrude([(x, -20, z) for x, z in pl], chain(4), 1, 20),
    'CYLINDER': extrude(*ellipse(0, 30, 40, 40, 'xy'), 2, 30),
    'JOINT': both(r1, r2, True), 'TWO': both(r1, r2),
    'ANNUL': (r1[0] + r2[0], r1[1]), 'ANNOPT': (r1[0] + r2[0], r1[1]),
    'REV1': (revol([(20, 30), (40, -30)], 4, 90), 13),
    'REV2': (revol([(20, 30), (40, -30)], 4, 180), 13),
    'REV3': (revol([(20, 30), (40, -30)], 8, 90), 25),
    'REVZ': (revol([(20, 30), (40, -30)], 4, 0), 13),
    'REVZOPT': ([(20, 0, 30), (40, 0, -30)], [(0, 0), (1, 1), (0, 1)]),
    'CONE': (revol([(0, 40), (30, -20)], 8, 360), 25),
    'MANY': (revol([(10, 70), (40, 60), (50, 40), (30, 20), (20, 0), (30, -20), (60, -50), (40, -70)], 24, 360), 367),
    'BASE': base, 'PERSP': base, 'OBSH': base, 'OBSV': base, 'OBSN': base,
}
def T(name, f, src=base): E[name] = move(src, f)
T('TRX', lambda x, y, z: (x + 30, y, z)); T('TRY', lambda x, y, z: (x, y - 45, z)); T('TRZ', lambda x, y, z: (x, y, z + 15))
T('FAR', lambda x, y, z: (x + 900, y, z))
def turn(a, b, d): t = radians(d); return a * cos(t) - b * sin(t), a * sin(t) + b * cos(t)
T('ROTX', lambda x, y, z: (x,) + turn(y, z, 10))
T('ROTY', lambda x, y, z: (turn(x, z, 30)[0], y, turn(x, z, 30)[1]))   # -30 in the box
T('ROTZ', lambda x, y, z: turn(x, y, 90) + (z,))
T('ELASTX', lambda x, y, z: (x * 1.2 ** 2, y, z)); T('ELASTY', lambda x, y, z: (x, y / 1.2, z)); T('ELASTZ', lambda x, y, z: (x, y, z * 1.2 ** 3))
T('BIG', lambda x, y, z: (x * 1.2 ** 30, y, z)); T('TINY', lambda x, y, z: (x / 1.2 ** 40, y, z))
T('ZOOM', lambda x, y, z: (x * 1.44, y * 1.44, z * 1.44)); T('ZOOMBIG', lambda x, y, z: tuple(c * 1.2 ** 20 for c in (x, y, z)))
T('FLIPX', lambda x, y, z: (-x, y, z)); T('FLIPY', lambda x, y, z: (x, -y, z)); T('FLIPZ', lambda x, y, z: (x, y, -z))
T('FLIPXY', lambda x, y, z: (y, x, z)); T('FLIPXZ', lambda x, y, z: (z, y, x)); T('FLIPYZ', lambda x, y, z: (x, z, y))

X = {n: {1: v} for n, v in E.items()}
X.update({
    'OBJ2': {2: circle20}, 'OBJEFF': {2: circle20},
    'TWOOBJ': {1: rect, 2: circle20}, 'OBJ5': {1: rect, 5: circle20}, 'OBJFORTY': {1: rect, 40: circle20},
    'COPY2': {1: rect, 2: rect}, 'COPYFLIP': {1: base, 2: move(base, lambda x, y, z: (-x, y, z))},
    'COPYMOVE': {1: rect, 2: move(rect, lambda x, y, z: (60 - x, y, z))},
    'SCENE1': {1: rect}, 'SCENE2': {1: rect}, 'SCENE3': {1: rect, 2: ellipse(0, 0, 30, 30)},
})
ANGLES = {'OBSH': (90, 45), 'OBSV': (45, 70), 'OBSN': (-45, 45)}
SCENE = {'SCENE1': {1: (206, 325)}, 'SCENE2': {1: (96, 275)}, 'SCENE3': {1: (126, 305), 2: (346, 205)}}

if __name__ == '__main__':
    d = sys.argv[1]
    names = sorted(f[:-4] for f in os.listdir(d) if f.endswith('.DT1'))
    bad = [n + ': no expectation' for n in names if n not in X] + [n + ': file missing' for n in X if n not in names]
    for n in names:
        if n not in X: continue
        got = read(os.path.join(d, n))
        if sorted(got['objects']) != sorted(X[n]): bad.append('%s: objects %s' % (n, sorted(got['objects']))); continue
        for k, (pts, edges) in X[n].items():
            o = got['objects'][k]
            if len(o['points']) != len(pts): bad.append('%s/%d: %d points, expected %d' % (n, k, len(o['points']), len(pts))); continue
            worst = max(abs(a - b) / max(1, abs(b)) for p, q in zip(o['points'], pts) for a, b in zip(p, q))
            if worst > 2e-4: bad.append('%s/%d: points differ by %g' % (n, k, worst))
            if isinstance(edges, int):
                if len(o['edges']) != edges: bad.append('%s/%d: %d edges, expected %d' % (n, k, len(o['edges']), edges))
            elif sorted(o['edges']) != sorted(edges): bad.append('%s/%d: edges %s' % (n, k, o['edges']))
            if (o['angle_h'], o['angle_v']) != ANGLES.get(n, (45, 45)): bad.append('%s/%d: angles' % (n, k))
        if got['scene'] != SCENE.get(n, {}): bad.append('%s: scene %s' % (n, got['scene']))
    print(len(names), 'drawings,', len(bad), 'differences')
    for b in bad: print(' ', b[:200])
