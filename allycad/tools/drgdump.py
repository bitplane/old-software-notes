#!/usr/bin/env python3
"""drgdump.py FILE.DRG - list the records of an AllyCAD 3.6 drawing and decode lines and arcs (see ../format.md)."""
import struct, sys
def records(d):
    i = 0
    while i + 8 <= len(d):
        size, typ = struct.unpack_from('<II', d, i)
        if size < 8 or i + size > len(d): break
        yield i, typ, d[i:i+size]; i += size
    if i != len(d): print(f'  stopped at {i} of {len(d)}')
def pts(r, n): return [tuple(-v / 1e5 for v in struct.unpack_from('<2d', r, 12 + 16*k)) for k in range(n)]
for f in sys.argv[1:]:
    d = open(f, 'rb').read(); print(f, len(d), 'bytes')
    end = 0
    for off, typ, r in records(d):
        end = off + len(r)
        out = f'  @{off:<6} type {typ:<3} size {len(r)}'
        if typ == 3 and len(r) == 60:
            pen, lt, w = struct.unpack_from('<IHf', r, 48)
            out += f'  LINE {pts(r, 2)} pen {pen} linetype {lt} width {w:g}'
        elif typ == 4 and len(r) == 84 and r[8:12] == bytes(4):
            pen, lt, w, asp, ang = struct.unpack_from('<IHfff', r, 64)
            out += f'  ARC start/centre/end {pts(r, 3)} pen {pen} linetype {lt} width {w:g} aspect {asp:g} angle {ang:g}'
        else:
            s = [x for x in r[8:].split(b'\0') if len(x) > 3 and all(32 <= c < 127 for c in x)]
            if s: out += '  ' + ' '.join(x.decode() for x in s[:4])
        print(out)
    # entity data follows the header records; entities sit inside group records, so find them by signature
    i = end
    while i + 60 <= len(d):
        size, typ = struct.unpack_from('<II', d, i); r = d[i:i+size]
        if (size, typ) == (60, 3) and len(r) == 60 and r[8:12] == bytes(4):
            pen, lt, w = struct.unpack_from('<IHf', r, 48)
            print(f'  @{i:<6} LINE {pts(r, 2)} pen {pen} linetype {lt} width {w:g}'); i += 60
        elif (size, typ) == (84, 4) and len(r) == 84 and r[8:12] == bytes(4):
            pen, lt, w, asp, ang = struct.unpack_from('<IHfff', r, 64)
            print(f'  @{i:<6} ARC/ELLIPSE start/centre/end {pts(r, 3)} pen {pen} linetype {lt} width {w:g} aspect {asp:g} angle {ang:g}'); i += 84
        else: i += 1
