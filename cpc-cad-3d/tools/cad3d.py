#!/usr/bin/env python3
"""cad3d.py NAME.BIN NAME1.BIN  - read a body saved by CAD 3D (DIMensionNEW, Amstrad CPC, 1986).
The two files may still carry their 128-byte AMSDOS header (as extracted from a disk) or not."""
import sys, struct

def body(path):
    d = open(path, 'rb').read()
    # AMSDOS header: sum of bytes 0..66 is stored at 67..68
    if len(d) >= 128 and sum(d[:67]) & 0xffff == d[67] | d[68] << 8:
        return d[128:128 + (d[24] | d[25] << 8)]
    return d

def read(points_file, info_file):
    pts, info = body(points_file), body(info_file)
    w = lambda o: struct.unpack_from('<H', info, o)[0]
    base = 0x87F0                              # load address of the points file
    end, nobj = w(0x281), info[0x283]          # end of the points; number of objects
    text = [info[0x288 + 12*i:0x288 + 12*i + 12].decode('latin1').rstrip() for i in range(4)]
    objects = []
    for k in range(nobj):
        r = info[32*k:32*k + 32]
        per_plane = r[10] + 2                  # low byte of the word &DD00+n-1
        planes = r[12] + 1                     # low byte of the word &C500+m
        start = (r[8] | r[9] << 8) - base
        obj = []
        for l in range(planes):
            plane = []
            for i in range(per_plane):
                y, x, z = struct.unpack_from('<3h', pts, start + 6*(l*per_plane + i))
                plane.append((x/10, y/10, z/10))
            obj.append(plane)
        objects.append(obj)
    return dict(name=text[0], date=text[1], time=text[2], password=text[3], points=(end - base)//6, objects=objects)

if __name__ == '__main__':
    b = read(sys.argv[1], sys.argv[2])
    print('name=%(name)r date=%(date)r time=%(time)r password=%(password)r points=%(points)d' % b)
    for k, o in enumerate(b['objects']):
        print('object %d: %d planes of %d points' % (k, len(o), len(o[0])))
        for l, p in enumerate(o):
            print('  plane %d:' % l, ' '.join('(%g,%g,%g)' % q for q in p))
