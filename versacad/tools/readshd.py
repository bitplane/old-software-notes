#!/usr/bin/env python3
"""Read a VersaCAD Design 5.3 shade file (.SHD): the screen polygons of one 3D view.  readshd.py FILE.SHD [-v]"""
import struct, sys

def read(path):
    d = open(path, 'rb').read()
    h, w, f = struct.unpack_from('<2Hf', d, 0)
    i, polys = 8, []
    while i + 8 <= len(d):
        n, color, shade = struct.unpack_from('<2Hf', d, i)
        if not 3 <= n <= 200 or i + 8 + 8*n > len(d):
            break
        v = struct.unpack_from('<%df' % (2*n), d, i + 8)
        polys.append((color, shade, list(zip(v[0::2], v[1::2]))))
        i += 8 + 8*n
    return dict(height=h, width=w, value=f, polygons=polys, rest=len(d) - i)

if __name__ == '__main__':
    s = read(sys.argv[1])
    p = s['polygons']
    print(f"view {s['width']}x{s['height']}  header float {s['value']:.4f}  polygons {len(p)}  bytes left {s['rest']}")
    if p:
        xs = [x for _, _, v in p for x, y in v]; ys = [y for _, _, v in p for x, y in v]
        print(f"x {min(xs):.1f}..{max(xs):.1f}  y {min(ys):.1f}..{max(ys):.1f}  shade {min(q[1] for q in p):.3f}..{max(q[1] for q in p):.3f}"
              f"  colors {sorted({q[0] for q in p})}")
    if '-v' in sys.argv:
        for c, sh, v in p:
            print(c, round(sh, 3), [(round(x, 1), round(y, 1)) for x, y in v])
