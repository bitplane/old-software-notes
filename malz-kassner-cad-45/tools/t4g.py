#!/usr/bin/env python3
"""t4g.py FILE.t4g... - objects of a Malz++Kassner TVG 4.50 drawing (plain cp1252 text, numbers may be empty = 0).
Coordinates are printed from the sheet's lower left corner in mm (A4 upright: file value + 105, + 148.5)."""
import re, sys
for path in sys.argv[1:]:
    t = open(path, encoding='cp1252').read().replace('\r', '')
    assert t.startswith('Malz++Kassner TVG'), 'not a TVG file'
    sec = dict(re.findall(r'^=(\w+)=;\n(.*?)^=END=;', t, re.M | re.S))
    print(path)
    # each block's objects first, then the drawing's; an item runs to the next |...| line
    for bname in re.findall(r'^\|BLK\|\n.*,"([^"]*)",\n', sec.get('BLOCK', ''), re.M):
        print(f' block definition: {bname}')
    items = [(sec_, t_, b_) for sec_ in ('BLOCK', 'OBJECT') for t_, b_ in re.findall(r'^\|(OBJ \w+|INS)\|\n(.*?)(?=^\|)', sec.get(sec_, ''), re.M | re.S)]
    for where, typ, body in items:
        dx, dy = (0, 0) if where == 'BLOCK' else (105, 148.5)   # block points are relative to the insertion point
        typ = typ.replace('OBJ ', '')
        lines = body.split('\n')
        if typ == 'INS':  # header, name, matrix row 1, matrix row 2, position
            n = lambda v: float(v or 0)
            m1, m2, pos = (lines[i].rstrip(';').split(',') for i in (2, 3, 4))
            print(f' insert {lines[1].strip(",")}: matrix {n(m1[0]):.2f} {n(m1[1]):.2f} / {n(m2[0]):.2f} {n(m2[1]):.2f} at {n(pos[0]) + 105:.2f}, {n(pos[1]) + 148.5:.2f}')
            continue
        a = lines[0].rstrip(';').split(',')
        print(f' {typ}: output colour {a[5] or "-"} screen colour {a[6] or "-"} width {a[7] or 0} layer {a[10]} class {a[11] or "-"}'.replace('  ', ' '))
        for l in lines[1:]:
            f = l.rstrip(';').split(',')
            if len(f) >= 6 and f[2] == '3':
                print(f'   point kind {f[1]}: {float(f[4] or 0) + dx:.2f}, {float(f[5] or 0) + dy:.2f}')
            elif '"' in l:
                print('   text/font:', l.rstrip(';'))
