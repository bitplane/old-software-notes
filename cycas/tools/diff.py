#!/usr/bin/env python3
"""diff.py A B - which chunks of two CYCAS files differ, and where"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import chunks
a, b = ([(t, d) for o, t, d in chunks(open(f, 'rb').read())] for f in sys.argv[1:3])
print('##', *[os.path.basename(f) for f in sys.argv[1:3]], 'chunks', len(a), len(b))
n = {}
for (t, d), (u, e) in zip(a, b):
    n[t] = n.get(t, 0) + 1
    if t != u or len(d) != len(e): print(' ', t, len(d), u, len(e)); continue
    i = 0
    while i < len(d):
        if d[i] != e[i]:
            j = i
            while j < len(d) and any(x != y for x, y in zip(d[j:j + 8], e[j:j + 8])): j += 1
            print('  %s no.%d @%d..%d: %s > %s' % (t, n[t], i, j, d[i:j][:40].hex(), e[i:j][:40].hex())); i = j
        else: i += 1
