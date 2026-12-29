#!/usr/bin/env python3
"""readcrd.py FILE... : print the polylines of 3D-Zeichnen .CRD files and the values of .PO files."""
import sys
def crd(path):
    rows = open(path, 'rb').read().decode('latin-1').split()
    n = int(rows[0]); lines, cur = [], []
    for r in rows[1:n + 1]:
        p = tuple(int(float(v)) for v in r.split(','))
        if p == (0, 0, 0):
            if cur: lines.append(cur)
            cur = []
        else:
            cur.append(p)
    if cur: lines.append(cur)
    return n, len(rows) - 1, lines
for f in sys.argv[1:]:
    if f.lower().endswith('.po'):
        v = open(f, 'rb').read().decode('latin-1').split()
        print(f, dict(zip('AL BE GA PH XV YV ZV MODE'.split(), v)))
    else:
        n, got, lines = crd(f)
        print(f, f'count {n}, entries {got}, {len(lines)} polylines')
        for l in lines: print('  ', ' '.join('%d,%d,%d' % p for p in l))
