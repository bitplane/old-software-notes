#!/usr/bin/env python3
"""obread.py [-v] FILE... - read a Giga-CAD 1.0 (C64) object or macro file.
ob.NAME is a SEQ file (extract with: c1541 disk.d64 -read "ob.name,s" FILE), ma.NAME likewise.
The two layouts differ; a file whose name starts with "ma." is read as a macro file.
A coordinate is an unsigned 16-bit number, low byte first: value = (u - 32768) / 10.
Printed as (depth, right, down), as seen on the drawing screen (see format.md). -v lists every surface."""
import sys, struct
def num(d, pos):
    e = d.index(b'\r', pos); return int(float(d[pos:e])), e + 1
def read(path):
    d = open(path, 'rb').read(); pos = 0; head = []
    for _ in range(3):
        v, pos = num(d, pos); head.append(v)
    n_entries, n_points, n_names = head
    raw = d[pos:pos + 3*n_entries]; pos += 3*n_entries
    entries = [(struct.unpack_from('<H', raw, 3*i)[0], raw[3*i+2]) for i in range(n_entries)]
    pts = [tuple((u - 32768) / 10 for u in struct.unpack_from('<3H', d, pos + 6*i)) for i in range(n_points + 1)]
    pos += 6 * (n_points + 1)
    starts = [s for s, _ in entries] + [n_points + 1]
    surfaces = [dict(flag=entries[i][1], rule=entries[i][1] >> 6, macro=entries[i][1] & 63,
                     points=pts[starts[i]:starts[i+1]]) for i in range(1, n_entries)]
    names = d[pos:].split(b'\r')[:n_names]
    return dict(header=head, surfaces=surfaces, names=[n.decode('latin1') for n in names],
                rest=d[pos:], size=len(d))
def read_ma(path):
    """ma.NAME: number CR, macro name CR, then per surface: rule byte (0-3), point count byte, points; 0xFF ends."""
    d = open(path, 'rb').read(); number, pos = num(d, 0)
    e = d.index(b'\r', pos); name = d[pos:e].decode('latin1'); pos = e + 1
    surfaces = []
    while pos < len(d) and d[pos] != 0xff:
        rule, n = d[pos], d[pos+1]; pos += 2
        pts = [tuple((u - 32768) / 10 for u in struct.unpack_from('<3H', d, pos + 6*i)) for i in range(n)]
        pos += 6 * n; surfaces.append(dict(rule=rule, macro=0, points=pts))
    return dict(header=[number], surfaces=surfaces, names=[name], rest=d[pos:], size=len(d))
if __name__ == '__main__':
    verbose = '-v' in sys.argv
    for f in [a for a in sys.argv[1:] if a != '-v']:
        o = read_ma(f) if f.split('/')[-1].startswith('ma.') else read(f); c = [p for s in o['surfaces'] for p in s['points']]
        print(f.split('/')[-1], 'size', o['size'], 'header', o['header'], 'surfaces', len(o['surfaces']),
              'rules', sorted({s['rule'] for s in o['surfaces']}), 'macros', o['names'],
              'points/surface', sorted({len(s['points']) for s in o['surfaces']}))
        if c: print('  range', [(min(p[i] for p in c), max(p[i] for p in c)) for i in range(3)])
        if verbose:
            for n, s in enumerate(o['surfaces'], 1):
                print('  surface', n, 'rule', s['rule'], 'macro', s['macro'], s['points'])
