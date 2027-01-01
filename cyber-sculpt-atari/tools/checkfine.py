#!/usr/bin/env python3
"""checkfine.py DIR : reads every file of new/testdata/fine and compares it with the numbers typed when it was made."""
import struct, sys, os

def d3(path):
    d = open(path, 'rb').read()
    assert d[:2] == b'\x3d\x02', 'magic'
    n, o, out = struct.unpack('>H', d[2:4])[0], 256, []
    for _ in range(n):
        name = d[o:o + 9].split(b'\0')[0].decode('latin1'); o += 9
        nv = struct.unpack('>H', d[o:o + 2])[0]; o += 2
        v = [struct.unpack('>3h', d[o + 6 * i:o + 6 * i + 6]) for i in range(nv)]; o += 6 * nv
        nf = struct.unpack('>H', d[o:o + 2])[0]; o += 2
        f = [struct.unpack('>3H2B', d[o + 8 * i:o + 8 * i + 8]) for i in range(nf)]; o += 8 * nf
        out.append((name, v, f))
    assert o == len(d), 'bytes left over'
    return out

def words(path):
    d = open(path, 'rb').read()
    return struct.unpack('>%dh' % (len(d) // 2), d)

def tmp(path):
    w = words(path); n = w[0]
    assert len(w) == 1 + 3 * n
    return list(zip(w[1:1 + n], w[1 + n:1 + 2 * n])), w[1 + 2 * n:]

A, B, C, D = (-3200, 0, -3200), (3200, 0, -3200), (0, 0, 3200), (5440, 0, 3200)
E, F, G = (-4800, 0, 1600), (-3200, 0, 1600), (-4000, 0, 3200)
f1 = (0, 1, 2, 0, 15)
def one(name, v, f): return [(name, list(v), list(f))]
TYPED = {
 'POINT': one('POINT', [(1000, 200, -500)], []),
 'EXTREME': one('EXTREME', [(5600, 5600, 5600), (-5600, -5600, -5600), (5600, -5600, 0), (-1, 1, -7), (0, 0, 0)], []),
 'EMPTY': one('EMPTY', [], []),
 'TRI': one('TRI', [A, B, C], [f1]),
 'TRIREV': one('TRIREV', [A, B, C], [(2, 0, 1, 0, 15)]),
 'TRIEDGE1': one('TRIEDGE1', [A, B, C], [(0, 1, 2, 4, 15)]),
 'TRIEDGE3': one('TRIEDGE3', [A, B, C], [(0, 1, 2, 7, 15)]),
 'TRICOL1': one('TRICOL1', [A, B, C], [(0, 1, 2, 0, 1)]),
 'TRICOL8': one('TRICOL8', [A, B, C], [(0, 1, 2, 0, 8)]),
 'QUAD': one('QUAD', [A, B, C, D], [f1, (1, 3, 2, 0, 15)]),
 'QUADOUT': one('QUADOUT', [A, B, C, D], [(0, 1, 2, 5, 15), (1, 3, 2, 6, 15)]),
 'TRISPLIT': one('TRISPLIT', [A, B, C, (0, 0, -3200)], [(0, 3, 2, 0, 15), (3, 1, 2, 0, 15)]),
 'VERTHIDE': one('VERTHIDE', [A, B, C, D], [f1, (1, 3, 2, 0, 15)]),
 'NAMES': one('Ab 1-x.z', [A, B, C], [f1]),
 'TWOOBJ': one('TRI1', [A, B, C], [f1]) + one('TRI2', [E, F, G], [f1]),
 'OBJHIDE': one('TRI1', [A, B, C], [f1]) + one('TRI2', [E, F, G], [f1]),
 'KILLED': one('TRI1', [A, B, C], [f1]),
 'ATTACH': one('BOTH', [A, B, C, E, F, G], [f1, (3, 4, 5, 0, 15)]),
 'QUADDET': one('QUADDET', [A, B, C], [f1]) + one('HALF', [B, C, D], [(0, 2, 1, 0, 15)]),
 'MANY12': [('P%02d' % (i + 1), [(-2750 + 500 * i, 0, 100 * i)], []) for i in range(12)],
}
P = [(-3200, 0, -1600), (-1600, 0, -1600), (-1600, 0, 1600), (1600, 0, -1600), (3200, 0, -1600), (1600, 0, 1600)]
TYPED['GLUEBASE'] = one('GLUEBASE', P, [f1, (3, 4, 5, 0, 15)])
TYPED['GLUED'] = one('GLUEBASE', P, [f1, (3, 4, 5, 0, 15), (1, 3, 5, 0, 15), (1, 5, 2, 0, 15)])
TYPED['ONELINE'] = one('ONELINE', [A, B, C], [f1])
# made by the program's tools: name, points, faces
BUILT = {'EXHOLE': (16, 32), 'EXNOCAP': (16, 16), 'EXCAPST': (16, 24), 'EXCAPEND': (16, 24), 'EXSEG3': (32, 64), 'EXLEN': (16, 32),
         'EXTWCW': (40, 80), 'EXTWCCW': (40, 80), 'EXTURN': (72, 144), 'EXVTW': (72, 144), 'EXLINE': (4, 4),
         'SPRING4': (16, 32), 'SPRING8': (32, 64), 'SPPART': (36, 68), 'SPNOCAP': (36, 64), 'PEXCONT': (36, 68), 'PEXFIXED': (36, 68),
         'PEXSCALE': (36, 68), 'SECT3': (15, 26), 'SECT3NC': (15, 24), 'SPHBIG': (762, 1520), 'SPHOCT': (6, 8)}
BUILTNAME = {'SPHBIG': 'BIGBALL', 'SPHOCT': 'OCTA'}
TEMPL = {'TPOINT': [[(3232, 1600)]], 'TLINE': [[(-3168, 0), (3232, 1600)]],
         'TSQUARE': [[(-1568, -1600), (1632, -1600), (1632, 1600), (-1568, 1600)]],
         'THOLE': [[(-1568, -1600), (1632, -1600), (1632, 1600), (-1568, 1600)], [(-608, -640), (672, -640), (672, 640), (-608, 640)]],
         'TSPLINE': 5, 'TPOLY3': 3}

def check(path):
    base, ext = os.path.basename(path).upper().split('.')
    if ext == '3D2':
        got = d3(path)
        if base in TYPED:
            assert got == TYPED[base], got
        else:
            nv, nf = BUILT[base]
            assert [(n, len(v), len(f)) for n, v, f in got] == [(BUILTNAME.get(base, base), nv, nf)], [(n, len(v), len(f)) for n, v, f in got]
    elif ext == 'TMP':
        pts, ends = tmp(path); want = TEMPL[base]
        if isinstance(want, int):
            assert len(pts) == want, pts
        else:
            polys, cur = [], []
            for p, e in zip(pts, ends):
                cur.append(p)
                if e: polys.append(cur); cur = []
            assert polys + ([cur] if cur else []) == want, polys
    elif ext == 'PTH':
        w = words(path); n = w[0]
        assert n == 4 and len(w) == 1 + 5 * n
        x, y, z, flag, scale = (list(w[1 + n * k:1 + n * (k + 1)]) for k in range(5))
        assert flag == [0, 0, 0, 10 if base == 'PLINEAR' else 11], flag
        assert scale == [180, 180, 180, 140 if base == 'PSCALE' else 180], scale
        assert z == [0, 0, 0, 35 if base in ('PHEIGHT', 'PSCALE') else 0], z
    elif ext == 'CS1':
        w = words(path)
        assert w[0] == 3 and w[1:4] == ((0, 1, 1000) if base == 'SEC3NC' else (1, 1, 1000)), w[:6]
        i, sizes, pos = 6, [], []
        for _ in range(3):
            n = w[i]; sizes.append(n); pos.append(w[i + 1 + 4 * n]); i += 4 + 4 * n
        assert (sizes, pos, i) == ([4, 8, 3], [0, 50, 100], len(w)), (sizes, pos)

bad = count = 0
for f in sorted(os.listdir(sys.argv[1])):
    p = os.path.join(sys.argv[1], f)
    if os.path.isfile(p) and f.split('.')[-1] in ('3D2', 'TMP', 'PTH', 'CS1'):
        count += 1
        try:
            check(p)
        except Exception as e:
            bad += 1; print('BAD', f, type(e).__name__, str(e)[:200])
print(count, 'files,', bad, 'wrong')
