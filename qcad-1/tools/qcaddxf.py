#!/usr/bin/env python3
"""List the contents of a QCad 1.4.7 DXF: unit, layers and one line per entity. usage: qcaddxf.py FILE..."""
import sys

COL = 'black darkblue darkgreen darkcyan darkred darkmagenta darkyellow lightgray darkgray blue green cyan red magenta yellow white'.split()
UNIT = {1: 'inch', 4: 'mm'}

def pairs(path):
    lines = open(path, encoding='latin-1').read().splitlines()
    return [(int(c), v.strip() if int(c) != 1 else v) for c, v in zip(lines[0::2], lines[1::2])]

def read(path):
    header, layers, ents, section, cur, var = {}, [], [], None, None, None
    it = iter(pairs(path))
    for code, val in it:
        if code == 0:
            cur = None
            if val == 'SECTION':
                section = next(it)[1]
            elif section == 'ENTITIES' and val not in ('ENDSEC', 'EOF'):
                cur = (val, []); ents.append(cur)
            elif section == 'TABLES' and val == 'LAYER':
                cur = (val, []); layers.append(cur)
        elif section == 'HEADER':
            if code == 9: var = val
            else: header.setdefault(var, val)
        elif cur:
            cur[1].append((code, val))
    return header, layers, ents

def colour(v):
    return COL[int(v)] if 0 <= int(v) < len(COL) else v

for path in sys.argv[1:]:
    header, layers, ents = read(path)
    u = int(header.get('$INSUNITS', 0))
    print(path, 'unit', UNIT.get(u, u))
    for _, p in layers:
        d = dict(p)
        if 2 in d:
            print('  layer', d[2], colour(d.get(62, 0)), d.get(6))
    for name, p in ents:
        d = dict(p)
        rest = ' '.join(f'{c}={v}' for c, v in p if c not in (8, 6, 39, 62))
        print(f'  {name} [{d.get(8)} {d.get(6)} w{d.get(39)} {colour(d.get(62, 0))}] {rest}')
