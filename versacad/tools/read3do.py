#!/usr/bin/env python3
"""Read a VersaCAD Design 5.3 3D object file (.3DO, made by Create > Filer > Save).  read3do.py FILE.3DO
32-byte records, each starting with a u16 type (little-endian). See format.md."""
import struct, sys

def text(b):
    return b.split(b'\0')[0].decode('cp437', 'replace')

def read(path):
    d = open(path, 'rb').read()
    version, _, npoints, nsurfs, nobjs = struct.unpack_from('<5H', d, 0)
    points, objects, surfs = [], [], []
    for i in range(16, len(d) // 32):             # the first 512 bytes are settings
        r = d[32*i:32*i+32]
        kind = struct.unpack_from('<H', r)[0]
        if kind == 16 and len(points) < npoints:
            points.append(struct.unpack_from('<3d', r, 4))
        elif kind == 18:
            objects.append(dict(name=text(r[2:10]), group=text(r[10:18])))
        elif kind == 19:
            n, obj, colour = struct.unpack_from('<3H', r, 4)[0], None, struct.unpack_from('<H', r, 8)[0]
            surfs.append(dict(n=n, colour=colour, nodes=[]))
        elif kind == 20 and surfs:                # point numbers, from 1; further records if more than 15
            s = surfs[-1]
            s['nodes'] += struct.unpack_from('<15H', r, 2)[:s['n'] - len(s['nodes'])]
    return dict(version=version, npoints=npoints, nsurfs=nsurfs, nobjs=nobjs,
                points=points, objects=objects, surfaces=surfs)

if __name__ == '__main__':
    s = read(sys.argv[1])
    print('version', s['version'], ' points', s['npoints'], ' surfaces', s['nsurfs'],
          ' objects', [(o['name'], o['group']) for o in s['objects']])
    for k, p in enumerate(s['points'], 1):
        print('  point', k, [round(v, 4) for v in p])
    for k, f in enumerate(s['surfaces'], 1):
        print('  surface', k, 'colour', f['colour'], f['nodes'])
