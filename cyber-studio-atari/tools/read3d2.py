#!/usr/bin/env python3
"""read3d2.py FILE [-v] : lists a Stereo CAD-3D 2.0 drawing (.3D2) or outline template (.XTR, .SPN). See ../format.md."""
import struct, sys

def read3d2(d):
    if d[:2] != b'\x3d\x02': raise ValueError('not a .3D2 file')
    count = struct.unpack('>H', d[2:4])[0]
    w = struct.unpack('>16h', d[4:36])
    head = dict(on=w[0:3], strength=w[3:6], ambient=w[6], height=w[7:10], depth=w[10:13], left_right=w[13:16],
                colours=struct.unpack('>16H', d[38:70]), sets=struct.unpack('>15H', d[70:100]),
                mode=struct.unpack('>H', d[100:102])[0])
    p, objects = 256, []
    for i in range(count):
        name = d[p:p+9].split(b'\0')[0].decode('latin1'); p += 9
        nv = struct.unpack('>H', d[p:p+2])[0]; p += 2
        v = [struct.unpack('>3h', d[p+6*k:p+6*k+6]) for k in range(nv)]; p += 6*nv
        nf = struct.unpack('>H', d[p:p+2])[0]; p += 2
        f = [struct.unpack('>3HBB', d[p+8*k:p+8*k+8]) for k in range(nf)]; p += 8*nf
        objects.append((name, v, f))
    return head, objects, len(d) - p

def read_template(d, spin):
    n, segments = struct.unpack('>HH', d[:4])
    p = 6 if spin else 4              # .SPN has one more word (always 1 here)
    points = [struct.unpack('>hh', d[p+4*k:p+4*k+4]) for k in range(n)]
    return segments, points, len(d) - p - 4*n

if __name__ == '__main__':
    path = sys.argv[1]; d = open(path, 'rb').read(); ext = path.rsplit('.', 1)[-1].lower()
    if ext in ('xtr', 'spn'):
        segments, points, left = read_template(d, ext == 'spn')
        print('segments', segments, ' points (x, y in tenths of a unit, y down):', *points)
    else:
        head, objects, left = read3d2(d)
        print('objects:', len(objects), ' size:', len(d))
        for k in ('on', 'strength', 'ambient', 'height', 'depth', 'left_right', 'mode'): print(f'  {k}: {head[k]}')
        print('  colours:', ' '.join(f'{c:03x}' for c in head['colours']))
        for name, v, f in objects:
            ext3 = [(min(c)/100, max(c)/100) for c in zip(*v)]
            print(f'{name!r}: {len(v)} points, {len(f)} faces, x y z from-to {ext3}, shades {sorted({x[4] for x in f})}')
            if '-v' in sys.argv:
                for q in v: print('  P', *(c/100 for c in q))
                for a, b, c, e, s in f: print('  F', a, b, c, 'edges', e, 'shade', s)
    print('bytes left over:', left)
