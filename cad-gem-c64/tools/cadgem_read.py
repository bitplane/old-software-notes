#!/usr/bin/env python3
"""Read CAD GEM (C64) figure files (SEQ, extracted from the disk)."""
import sys

def read(path):
    v = open(path, 'rb').read().split(b'\r')
    if v and v[-1] == b'':
        v.pop()
    it = iter(v)
    num = lambda: float(next(it).decode('ascii').strip())
    npt, nln, nfig = int(num()), int(num()), int(num())
    names = [next(it).decode('latin-1') for _ in range(nfig)]
    figs = [dict(name=n, points=(int(num()), int(num())), lines=(int(num()), int(num()))) for n in names]
    pts = [(num(), num(), num()) for _ in range(npt)]
    lines = [(int(num()), int(num())) for _ in range(nln)]
    rest = list(it)
    if rest:
        raise ValueError('%d values left over' % len(rest))
    return figs, pts, lines

if __name__ == '__main__':
    for p in sys.argv[1:]:
        figs, pts, lines = read(p)
        print(p.split('/')[-1], 'figures', figs)
        print('  points', pts)
        print('  lines', lines)
