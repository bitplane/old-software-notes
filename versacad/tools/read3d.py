#!/usr/bin/env python3
"""Read a VersaCAD Design 5.3 3D scene (.3D).  read3d.py FILE.3D [-v]
The file is 32-byte records, each starting with a u16 type (little-endian). See format.md."""
import struct, sys

def rec(d, i):
    return d[32*i:32*i+32]

def kind(r):
    return struct.unpack_from('<H', r)[0]

def point(r):
    assert kind(r) == 2, 'expected a point record'
    return struct.unpack_from('<3d', r, 2)

def text(b):
    return b.split(b'\0')[0].decode('cp437', 'replace')

def read(path):
    d = open(path, 'rb').read()
    n = len(d) // 32
    assert n and kind(rec(d, 0)) == 1, 'no header record'
    version = struct.unpack_from('<H', rec(d, 0), 2)[0]
    objects = []
    for i in range(n):
        r = rec(d, i)
        if kind(r) != 4:
            continue
        npts, npolys = struct.unpack_from('<2H', r, 2)
        head = rec(d, i - 1)                     # object header record, type 18
        if not npts and kind(head) == 18:        # objects transferred from Create: counts only in the header
            npts, npolys = struct.unpack_from('<2H', head, 2)
        if i + 6 + npts >= n:
            continue
        color = struct.unpack_from('<H', head, 6)[0] if kind(head) == 18 else None
        m = [v for k in range(1, 7) for v in point(rec(d, i + k))][:16]
        pts = [point(rec(d, i + 7 + k)) for k in range(npts)]
        j, polys, pcol = i + 7 + npts, [], []
        while len(polys) < npolys and j < n:
            if kind(rec(d, j)) != 5:
                break
            nlines = struct.unpack_from('<H', rec(d, j), 2)[0]
            pcol.append(struct.unpack_from('<H', rec(d, j), 10)[0])   # 0 = the object's colour
            j += 1
            lines = []
            while len(lines) < nlines and j < n and kind(rec(d, j)) == 6:
                v = struct.unpack_from('<15H', rec(d, j), 2)
                lines += [v[a:a+3] for a in range(0, 15, 3)][:nlines - len(lines)]
                j += 1
            polys.append(lines)
        objects.append(dict(name=text(r[6:14]), group=text(r[14:22]), color=color,
                            matrix=[m[a:a+4] for a in range(0, 16, 4)], points=pts, polygons=polys, npolys=npolys, pcolors=pcol))
    return dict(version=version, objects=objects)

def world(obj, p):
    m = obj['matrix']                            # row vectors: rows 0-2 are the images of X, Y, Z; row 3 the position
    return tuple(p[0]*m[0][k] + p[1]*m[1][k] + p[2]*m[2][k] + m[3][k] for k in range(3))

if __name__ == '__main__':
    s = read(sys.argv[1])
    print('version', s['version'], ' objects', len(s['objects']))
    for o in s['objects']:
        w = [world(o, p) for p in o['points']]
        lo = [round(min(q[k] for q in w), 3) for k in range(3)]
        hi = [round(max(q[k] for q in w), 3) for k in range(3)]
        print(f"{o['name']!r} group {o['group']!r} color {o['color']} points {len(w)} "
              f"polygons {len(o['polygons'])}/{o['npolys']} world box {lo} .. {hi}")
        if any(o['pcolors']):
            print('  polygon colours', o['pcolors'])
        if '-v' in sys.argv:
            print('  matrix', [[round(v, 6) for v in row] for row in o['matrix']])
            for k, q in enumerate(w):
                print('  point', k, [round(v, 4) for v in q])
            for poly in o['polygons']:
                print('  polygon', [(a, b) for a, b, h in poly])
