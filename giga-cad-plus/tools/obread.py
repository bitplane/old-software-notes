#!/usr/bin/env python3
"""obread.py [-v] FILE... - read a GIGA-CAD Plus object (SEQ file ob.NAME, extracted with: c1541 disk.d64 -read "ob.name,s" FILE).
Coordinates are stored in 1/16 unit; they are printed in units as (x depth, y right, z down). -v lists every surface."""
import sys, struct
def read(path):
    d = open(path, 'rb').read(); pos = 0; head = []
    for _ in range(3):
        e = d.index(b'\r', pos); head.append(int(d[pos:e])); pos = e + 1
    n_entries, n_points, third = head
    entries = [(struct.unpack_from('<H', d, pos + 3*i)[0], d[pos + 3*i + 2]) for i in range(n_entries)]
    pos += 3 * n_entries
    pts = [struct.unpack_from('<3h', d, pos + 6*i) for i in range(n_points + 1)]   # point 0 is a dummy
    pos += 6 * (n_points + 1)
    starts = [s for s, _ in entries] + [n_points + 1]
    surfaces = [(entries[i][1], pts[starts[i]:starts[i+1]]) for i in range(1, n_entries)]
    rest = d[pos:]
    parts = [s.decode('latin-1') for s in rest.split(b'\r')[:head[2]]]
    return dict(header=head, entries=entries, points=pts, surfaces=surfaces, tail=rest, parts=parts, size=len(d))
if __name__ == '__main__':
    verbose = '-v' in sys.argv
    for f in [a for a in sys.argv[1:] if a != '-v']:
        o = read(f); c = o['points'][1:]
        closed = sum(1 for _, p in o['surfaces'] if len(p) > 1 and p[0] == p[-1])
        print(f, 'size', o['size'], 'header', o['header'], 'surfaces', len(o['surfaces']), 'closed', closed,
              'flags', sorted({hex(x) for _, x in o['entries']}), 'points/surface', sorted({len(p) for _, p in o['surfaces']}))
        if c: print('  range (units)', [(min(p[i] for p in c)/16, max(p[i] for p in c)/16) for i in range(3)], 'dummy', o['points'][0], 'tail', o['tail'][:32], len(o['tail']))
        if o['parts']: print('  named parts', o['parts'])
        if verbose:
            for n, (flag, p) in enumerate(o['surfaces'], 1):
                print('  surface', n, hex(flag), [tuple(v/16 for v in q) for q in p])
