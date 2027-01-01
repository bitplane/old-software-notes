#!/usr/bin/env python3
"""check.py FOLDER - reads every file of table.py with pvread.py and compares it with what was typed."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from pvread import read
from table import T

def get(r, key):
    head, _, field = key.partition('.')
    if not field:
        return r[head]
    if head == 's':
        return r['settings'][field]
    lst = r['parts' if head[0] == 'p' else 'details']
    return lst[int(head[1:])][field]

bad = n = 0
for name, pair, what, want in T:
    r = read(os.path.join(sys.argv[1], name + '.PVI'))
    for k, v in want.items():
        n += 1
        got = get(r, k)
        if got != v:
            bad += 1
            print(name, k, 'expected', repr(v), 'got', repr(got))
r = read(os.path.join(sys.argv[1], 'BIG.PVI'))
kinds = {}
for d in r['details']:
    kinds[d['kind']] = kinds.get(d['kind'], 0) + 1
print('BIG:', kinds, [p['kind'] for p in r['parts']].count('cylinder'), 'cylinders')
have = {f[:-4] for f in os.listdir(sys.argv[1]) if f.endswith('.PVI')}
print('not in the table:', sorted(have - {t[0] for t in T}))
print(len(T), 'files,', n, 'values compared,', bad, 'differ')
