#!/usr/bin/env python3
"""dcobj.py FILE [KIND...] - one line for each object of a DesignCAD .dc or .dcd drawing (only the given kinds, if any)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dcdump as D
S = D.ole(open(sys.argv[1], 'rb').read()); c = None; w = [int(x) for x in sys.argv[2:]]
for a, t, v in D.tags(S['Contents']):
    if t == 100: c = []
    if c is None: print('  -', t, D.show(v)[:300]); continue
    c.append((t, v))
    if t == 101:
        k = [y for x, y in c if x == 6023]
        if not w or (k and k[0] in w): print(' '.join('%d=%s' % (x, D.show(y)) if y is not None else '%d' % x for x, y in c)[:1300])
        c = None
