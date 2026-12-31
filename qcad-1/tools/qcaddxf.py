#!/usr/bin/env python3
"""List the contents of a QCad 1.4.7 DXF or CXF font. usage: qcaddxf.py FILE...
DXF: unit, page, scale, dimension sizes, layers, one line per entity. CXF: one line per character."""
import sys

COL = 'black darkblue darkgreen darkcyan darkred darkmagenta darkyellow lightgray darkgray blue green cyan red magenta yellow white'.split()
UNIT = {1: 'inch', 4: 'mm', 5: 'cm', 6: 'm'}

def pairs(path):
    lines = open(path, encoding='latin-1').read().split('\n')
    return [(int(c), v.strip() if int(c) != 1 else v) for c, v in zip(lines[0::2], lines[1::2])]

def read(path):
    """-> header {var: [values]}, layers [(name, pairs)], entities [(type, pairs)]"""
    header, layers, ents, section, cur, var = {}, [], [], None, None, None
    it = iter(pairs(path))
    for code, val in it:
        if code == 0:
            cur = var = None
            if val == 'SECTION':
                section = next(it)[1]
            elif section == 'ENTITIES' and val not in ('ENDSEC', 'EOF'):
                cur = (val, []); ents.append(cur)
            elif section == 'TABLES' and val == 'LAYER':
                cur = (val, []); layers.append(cur)
        elif section == 'HEADER':
            if code == 9: var = val; header[var] = []
            elif var: header[var].append(val)
        elif cur:
            cur[1].append((code, val))
    return header, layers, ents

def hatch_edges(p):
    """The edges of a HATCH, in file order. QCad writes one flat list: loops are not separated."""
    edges = []
    for code, val in p:
        if code == 75: break
        if code == 72: edges.append({'type': int(val)})
        elif edges: edges[-1][code] = float(val)
    return edges

def font(path):
    """CXF font -> {character: [strokes]}; a stroke is ('L', x1,y1,x2,y2) or ('A', cx,cy,r,start,end)"""
    chars, cur = {}, None
    for line in open(path, encoding='latin-1').read().split('\n'):
        if line.startswith('['):
            cur = line[1]; chars[cur] = []
        elif cur and line[:2] in ('L ', 'A '):
            chars[cur].append((line[0],) + tuple(float(v) for v in line[2:].split(',')))
    return chars

def colour(v):
    return COL[int(v)] if 0 <= int(v) < len(COL) else v

def main():
    for path in sys.argv[1:]:
        if path.lower().endswith('.cxf'):
            print(path, 'font')
            for c, s in font(path).items():
                print(f'  [{c}] {s}')
            continue
        header, layers, ents = read(path)
        h = {k: ' '.join(v) for k, v in header.items()}
        u = int(h.get('$INSUNITS', 0))
        print(path, 'unit', UNIT.get(u, u), '| page', h.get('$PLIMMIN'), '-', h.get('$PLIMMAX'),
              '| scale', h.get('$PSVPSCALE'), '| dimtxt', h.get('$DIMTXT'), 'dimasz', h.get('$DIMASZ'))
        for _, p in layers:
            d = dict(p)
            if 2 in d:
                print('  layer', d[2], colour(d.get(62, 0)), d.get(6))
        for name, p in ents:
            d = dict(p)
            rest = ' '.join(f'{c}={v}' for c, v in p if c not in (8, 6, 39, 62))
            print(f'  {name} [{d.get(8)} {d.get(6)} w{d.get(39)} {colour(d.get(62, 0))}] {rest}')

if __name__ == '__main__':
    main()
