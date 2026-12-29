#!/usr/bin/env python3
"""tbxread.py FILE.TBX... - read tbxCAD drawings (Atari ST). See ../format.md.
Reads the lines, circles/arcs, ellipse count, Bezier curves and labels; the rest is returned as "tail" (not decoded)."""
import sys

def read(path):
    data = open(path, 'rb').read()
    pos = 0

    def line():
        nonlocal pos
        end = data.find(b'\r\n', pos)
        if end < 0:
            raise ValueError('unexpected end of file')
        s = data[pos:end]
        pos = end + 2
        return s.decode('latin-1')

    def num():
        return float(line().lstrip('\x00'))

    def count():
        n = int(num())
        return max(n, 0)

    version = int(line())
    if version >= 0:
        raise ValueError('not a tbxCAD file')
    d = {'version': version}
    d['lines'] = []
    for _ in range(count()):
        x1, y1, x2, y2, m, b, attr, layer = [num() for _ in range(8)]
        d['lines'].append({'p1': (x1, y1), 'p2': (x2, y2), 'slope': m, 'intercept': b, 'attr': int(attr), 'layer': int(layer)})
    d['arcs'] = []
    for _ in range(count()):
        cx, cy, r, a1, a2, attr, layer = [num() for _ in range(7)]
        d['arcs'].append({'centre': (cx, cy), 'radius': r, 'start': a1 / 10, 'end': a2 / 10,
                          'circle': a1 == 0 and a2 == 0, 'attr': int(attr), 'layer': int(layer)})
    d['ellipses'] = count()
    if d['ellipses']:
        d['tail'] = data[pos:]          # ellipse record not known
        return d
    d['beziers'] = []
    for _ in range(count()):
        v = [num() for _ in range(9)]
        d['beziers'].append({'points': [tuple(v[i:i + 2]) for i in (0, 2, 4, 6)], 'ninth': v[8]})
    d['labels'] = []
    for _ in range(count()):
        x, y, a, b, height = num(), num(), num(), num(), num()
        end = data.find(b'\x00', pos)   # the text ends with CR LF NUL and may hold CR or CR LF itself
        if end < 0:
            raise ValueError('label text without end')
        text = data[pos:end].decode('latin-1').rstrip('\r\n')
        pos = end + 1
        d['labels'].append({'at': (x, y), 'f3': a, 'f4': b, 'height': height, 'text': text})
    d['tail'] = data[pos:]
    return d

if __name__ == '__main__':
    for p in sys.argv[1:]:
        d = read(p)
        print(f"{p}: version {d['version']}, {len(d['lines'])} lines, {len(d['arcs'])} circles/arcs, "
              f"{d['ellipses']} ellipses, {len(d.get('beziers', []))} beziers, {len(d.get('labels', []))} labels, "
              f"{len(d.get('tail', b''))} bytes not decoded")
        if len(sys.argv) == 2:
            for k in ('lines', 'arcs', 'beziers', 'labels'):
                for r in d.get(k, [])[:20]:
                    print(' ', k[:-1], r)
            print('  tail', d.get('tail', b'')[:80])
