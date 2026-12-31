#!/usr/bin/env python3
"""readcrd.py FILE... : print the polylines of 3D-Zeichnen .CRD files and the values of .PO files."""
import sys

def num(s):
    v = float(s)            # raised points can be negative or not whole, e.g. -30, 62.5, 50.001
    return int(v) if v == int(v) else v

def read_crd(path):
    """-> (count, entries, extra): entries are the count (x,y,z) tuples; extra = lines after them (only an empty file has one)."""
    rows = open(path, 'rb').read().decode('latin-1').split()
    n = int(rows[0])
    entries = [tuple(num(v) for v in r.split(',')) for r in rows[1:n + 1]]
    if len(entries) != n:
        raise ValueError(f'{path}: {n} entries announced, {len(entries)} found')
    return n, entries, rows[n + 1:]

def polylines(entries):
    """0,0,0 ends a line; empty lines are dropped; a line of one point draws nothing."""
    lines, cur = [], []
    for p in entries:
        if p == (0, 0, 0):
            if cur:
                lines.append(cur)
            cur = []
        else:
            cur.append(p)
    if cur:
        lines.append(cur)
    return lines

def read_po(path):
    """-> dict: AL, BE, GA (degrees), PH, XV, YV, ZV, VIEW (0..4 = V0..V4)."""
    v = [num(s) for s in open(path, 'rb').read().decode('latin-1').split()]
    return dict(zip('AL BE GA PH XV YV ZV VIEW'.split(), v))

if __name__ == '__main__':
    for f in sys.argv[1:]:
        if f.lower().endswith('.po'):
            print(f, read_po(f))
        else:
            n, entries, extra = read_crd(f)
            lines = polylines(entries)
            print(f, f'{n} entries, {len(lines)} polylines')
            for l in lines:
                print('  ', ' '.join(','.join(map(str, p)) for p in l))
