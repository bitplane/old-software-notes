#!/usr/bin/env python3
"""Reader for Easymodel 2.1 .emd scenes. Usage: emd.py FILE... [-f]    (-f also prints the first faces)
Little-endian: int32 M (textures + 1), (M-1) * String[254] texture paths, int32 nfaces, nfaces * 92-byte face,
int32 nobjects, nobjects * 84-byte object. See ../format.md."""
import struct, sys
def pstr(b): return b[1:1 + b[0]].decode('cp1252', 'replace')
def read(path):
    d = open(path, 'rb').read()
    (m,) = struct.unpack_from('<i', d, 0); p = 4
    textures = []
    for i in range(max(m - 1, 0)):
        textures.append(pstr(d[p:p + 255])); p += 255
    (nf,) = struct.unpack_from('<i', d, p); p += 4
    faces = []
    for i in range(nf):
        r = d[p:p + 92]; p += 92
        v = [struct.unpack_from('<5f', r, 24 * k) for k in range(3)]     # x y z u v, then 4 unused bytes
        colour, unknown = struct.unpack_from('<2I', r, 72)
        faces.append(dict(xyz=[a[:3] for a in v], uv=[a[3:] for a in v],
                          rgb=(colour & 255, colour >> 8 & 255, colour >> 16 & 255),
                          selected=r[80], smooth=r[81], texture=struct.unpack_from('<i', r, 84)[0]))
    (no,) = struct.unpack_from('<i', d, p); p += 4
    objs = []
    for i in range(no):
        r = d[p:p + 84]; p += 84
        first, last = struct.unpack_from('<2i', r, 0)
        bb = struct.unpack_from('<9f', r, 12)
        objs.append(dict(first=first, last=last, min=bb[0:3], max=bb[3:6], centre=bb[6:9], name=pstr(r[60:84])))
    return textures, faces, objs, len(d) - p
if __name__ == '__main__':
    for f in [a for a in sys.argv[1:] if a != '-f']:
        textures, faces, objs, rest = read(f)
        print('%s: %d faces, %d objects, textures %s, %d bytes left' % (f.split('/')[-1], len(faces), len(objs), textures, rest))
        for o in objs:
            print('  object faces %(first)d-%(last)d min %(min)s max %(max)s' % o, repr(o['name']),
                  'colours', sorted({x['rgb'] for x in faces[o['first']:o['last'] + 1]}))
        if '-f' in sys.argv:
            for x in faces[:4]:
                print('  ', x)
