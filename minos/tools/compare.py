#!/usr/bin/env python3
"""Compare the finished solids minos.py reads from an .IDS file with the program's own IGES or VRML file.

    compare.py FILE.ids FILE.igs|FILE.wrl

Says which object has the same corners, within 0.0015.
"""
import re
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import minos


def iges(path):
    """The straight lines (110), as pairs of end points, and a count of entity kinds."""
    kinds, params, text = {}, {}, ''
    d = [l for l in open(path, encoding='latin-1') if l[72:73] == 'D']
    p = [l for l in open(path, encoding='latin-1') if l[72:73] == 'P']
    for l in d[::2]:
        kinds[int(l[:8])] = kinds.get(int(l[:8]), 0) + 1
    for l in p:
        params[int(l[64:72])] = params.get(int(l[64:72]), '') + l[:64].strip()
    lines, polys = [], []
    for v in params.values():
        n = [float(x.replace('D', 'E')) if x.strip() else 0. for x in v.rstrip('; ').split(';')[0].split(',')]
        if n[0] == 110:
            lines.append((tuple(n[1:4]), tuple(n[4:7])))
        elif n[0] == 102:
            polys.append(int(n[1]))
    return kinds, lines, polys


def vrml(path):
    s = open(path, encoding='latin-1').read()
    pts = [tuple(map(float, t.split())) for b in re.findall(r'point\s*\[([^\]]*)\]', s) for t in re.split(r',', b) if t.strip()]
    faces = []
    for b in re.findall(r'coordIndex\s*\[([^\]]*)\]', s):
        f = []
        for i in re.findall(r'-?\d+', b):
            if int(i) < 0:
                faces.append([pts[k] for k in f])
                f = []
            else:
                f.append(int(i))
    return pts, faces


def volume(rings):
    v = 0
    for r in rings:
        for a, b in zip(r[1:], r[2:]):
            v += minos.dot(r[0], minos.cross(a, b)) / 6
    return v


def close(points): return {tuple(round(v, 3) + 0. for v in q) for q in points}


def same(a, b):
    def near(p, q): return any(max(abs(x - y) for x, y in zip(p, r)) < .0015 for r in q)
    return len(a) == len(b) and all(p in b or near(p, b) for p in a) and all(p in a or near(p, a) for p in b)


def main(drawing, other):
    if other.endswith('.wrl'):
        pts, rings = vrml(other)
        theirs = close(pts)
        print('%s: %d corners, %d faces, volume %.3f' % (other, len(theirs), len(rings), volume(rings)))
    else:
        kinds, lines, polys = iges(other)
        theirs = close(q for l in lines for q in l)
        print('%s: %s; %d different corners, %d outlines' % (other, ', '.join('%d x %d' % (n, k) for k, n in sorted(kinds.items())),
                                                              len(theirs), len(polys)))
    good, every = False, set()
    for c in minos.File(drawing).cells:
        for el in c.tops():
            f = minos.faces(el)
            ours = close(q for rings in f for r in rings for q in r)
            every |= ours
            if f and same(ours, theirs):
                good = True
                print('   the same corners as: %s; %d faces, %d outlines, volume %.3f' % (
                    minos.say(el), len(f), sum(map(len, f)), minos.measure(el)[0]))
    if not good and same(every, theirs):
        good = True
        print('   the same corners as all solids, shapes and patches together')
    if not good:
        print('   NO OBJECT HAS THE SAME CORNERS')
    return not good


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:3]))
