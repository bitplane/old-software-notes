#!/usr/bin/env python3
"""Reads Free_Dee models (.ASC text, .DEE binary): read_freedee.py FILE...   Points are (x, depth, height, flag)."""
import struct, sys
def read(path):
    data = open(path, 'rb').read()
    if path.upper().endswith('.DEE'):
        if len(data) % 26: raise ValueError(path + ': size is not a multiple of 26')
        return [struct.unpack_from('>dddH', data, o) for o in range(0, len(data), 26)]
    pts = []
    for line in data.decode('latin-1').splitlines():
        f = line.split()[:4]          # words after the four numbers are comments (eg.asc)
        if len(f) == 4: pts.append((float(f[0]), float(f[1]), float(f[2]), int(f[3])))
    return pts
if __name__ == '__main__':
    for p in sys.argv[1:]:
        pts = read(p)
        lines = sum(1 for q in pts[1:] if q[3])
        rng = [(min(q[i] for q in pts), max(q[i] for q in pts)) for i in range(3)] if pts else []
        print(p, len(pts), 'points', lines, 'lines', ' '.join('%s %g..%g' % (n, a, b) for n, (a, b) in zip(('x', 'depth', 'height'), rng)))
