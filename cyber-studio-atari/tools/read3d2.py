#!/usr/bin/env python3
"""read3d2.py FILE.3D2 [-v] : lists the objects of a Stereo CAD-3D 2.0 file (see ../format.md)."""
import struct, sys
d = open(sys.argv[1], 'rb').read()
if d[:2] != b'\x3d\x02': sys.exit('not a .3D2 file')
count = struct.unpack('>H', d[2:4])[0]
print('objects in header:', count, ' size:', len(d))
p = 256
for i in range(count):
    name = d[p:p+9].split(b'\0')[0].decode('latin1'); p += 9
    nv = struct.unpack('>H', d[p:p+2])[0]; p += 2
    v = [struct.unpack('>3h', d[p+6*k:p+6*k+6]) for k in range(nv)]; p += 6*nv
    nf = struct.unpack('>H', d[p:p+2])[0]; p += 2
    f = [struct.unpack('>3HBB', d[p+8*k:p+8*k+8]) for k in range(nf)]; p += 8*nf
    ext = [(min(c)/100, max(c)/100) for c in zip(*v)] if v else []
    print(f'{name!r}: {nv} points, {nf} faces, x y z from-to {ext}, shades {sorted({x[4] for x in f})}')
    if '-v' in sys.argv:
        for q in v: print('  P', *(c/100 for c in q))
        for a,b,c,e,s in f: print('  F', a, b, c, 'edges', e, 'shade', s)
print('bytes left over:', len(d)-p)
