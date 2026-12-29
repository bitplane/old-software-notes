#!/usr/bin/env python3
"""Read TerrainMap 2.0 TIN, TGC, CTO and GRD files.   python3 -I tmapread.py FILE..."""
import struct, sys

def read(path):
    d = open(path, 'rb').read()
    if d[:4] != b'\x81\x96\x98\x00' or d[4:9] != b'ver10':
        raise ValueError('not a TerrainMap file')
    kind, one = struct.unpack_from('<2i', d, 12)
    r = {'kind': {1: 'TGC', 3: 'TIN', 4: 'GRD', 5: 'CTO'}.get(kind, kind)}
    p = 20
    def take(fmt):
        nonlocal p
        v = struct.unpack_from('<' + fmt, d, p); p += struct.calcsize('<' + fmt)
        return v
    def tin():
        n, = take('i')
        r['points'] = [take('4d')[1:] for _ in range(n)]            # first double always 0
        m, = take('i')
        rec = [take('7i') for _ in range(m)]                        # first int always 0
        r['triangles'] = [t[1:4] for t in rec]
        r['neighbours'] = [t[4:7] for t in rec]                     # -1 = outer edge
    def contours():
        r['contours'] = []
        while True:
            n, = take('i')
            if n == -1:
                break
            z, = take('d')
            r['contours'].append((z, [take('2d') for _ in range(n)]))
    if kind == 3:
        tin()
    elif kind == 1:
        tin(); contours()
    elif kind == 5:
        r['header'] = take('13d')   # x0 y0 z0, max x, max y, max z, interval, then 6 more (zero or start values)
        contours()
    elif kind == 4:
        r['header'] = take('6d')    # x0, y0, min z, width, height, z range
        rows, cols = take('2i')
        r['cell'] = take('2d')
        r['rows'] = [take('%dd' % cols) for _ in range(rows)]       # first row = lowest y
    else:
        raise ValueError('unknown kind %d' % kind)
    r['unread'] = len(d) - p
    return r

if __name__ == '__main__':
    for f in sys.argv[1:]:
        r = read(f)
        s = '%s: %s' % (f.rsplit('/', 1)[-1], r['kind'])
        if 'points' in r:
            z = [q[2] for q in r['points']]
            s += ', %d points%s, %d triangles' % (len(z), ' (z %g..%g)' % (min(z), max(z)) if z else '', len(r['triangles']))
        if 'contours' in r:
            s += ', %d contour lines at %s' % (len(r['contours']), sorted({round(c[0], 3) for c in r['contours']}))
        if 'rows' in r:
            v = [x for row in r['rows'] for x in row]
            s += ', %d rows x %d cols, cell %gx%g, z %g..%g, first %g last %g' % (len(r['rows']), len(r['rows'][0]), *r['cell'], min(v), max(v), v[0], v[-1])
        if 'header' in r:
            s += '\n    header ' + ' '.join('%g' % x for x in r['header'])
        print(s + ('' if not r['unread'] else '  UNREAD %d bytes' % r['unread']))
