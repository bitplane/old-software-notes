#!/usr/bin/env python3
"""Read a Vectoria 3D object: read_vectoria.py NAME  (reads NAME.DT1 and NAME.DT2)."""
import sys, struct
def block(path):
    d = open(path, 'rb').read()
    n, size = struct.unpack_from('<HH', d)
    return size, [d[4+size*i:4+size*(i+1)] for i in range(n)]
def real48(b):
    """Turbo Pascal 6-byte real"""
    if not b[0]: return 0.0
    m = int.from_bytes(b[1:], 'little'); neg = m >> 39
    v = ((m | 1 << 39) / (1 << 39)) * 2.0 ** (b[0] - 129)
    return -v if neg else v
def read(name):
    s1, a = block(name + '.DT1'); s2, c = block(name + '.DT2')
    assert s1 == 2 and s2 == 6, (s1, s2)
    ints = [struct.unpack('<h', x)[0] for x in a]
    recs = [tuple(ints[4*i:4*i+4]) for i in range(41)]
    edges = [(ints[164+2*i], ints[165+2*i]) for i in range(recs[0][1])]
    vals = [round(real48(x), 4) for x in c]
    pts = [tuple(vals[i:i+3]) for i in range(0, len(vals), 3)]
    return recs, pts, edges
if __name__ == '__main__':
    recs, pts, edges = read(sys.argv[1])
    print('records (points, edges, angle1, angle2) with points:', [(i, r) for i, r in enumerate(recs) if r[0]])
    print(len(pts), 'points:', pts)
    print(len(edges), 'edges:', edges)
