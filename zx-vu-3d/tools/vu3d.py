#!/usr/bin/env python3
"""Reader for VU-3D (Psion, ZX Spectrum, 1982) data files in .tzx or .tap.
Usage: vu3d.py FILE...   See ../format.md."""
import struct, sys

SIZE, START = 12330, 32812

def blocks(d):
    """Data blocks (flag byte, data, checksum) of a .tzx or .tap tape."""
    if d[:8] != b'ZXTape!\x1a':                       # .tap
        p = 0
        while p + 2 <= len(d):
            n = d[p] | d[p+1] << 8; yield d[p+2:p+2+n]; p += 2 + n
        return
    p = 10
    while p < len(d):
        i = d[p]; p += 1
        if i == 0x10:
            n = int.from_bytes(d[p+2:p+4], 'little'); yield d[p+4:p+4+n]; p += 4 + n
        elif i == 0x11:
            n = int.from_bytes(d[p+15:p+18], 'little'); yield d[p+18:p+18+n]; p += 18 + n
        elif i == 0x20: p += 2
        elif i == 0x30: p += 1 + d[p]
        elif i == 0x32: p += 2 + int.from_bytes(d[p:p+2], 'little')
        else: raise ValueError('TZX block %#x not handled' % i)

def files(path):
    """(name, 12330 bytes) for each VU-3D data file on the tape."""
    name = None
    for b in blocks(open(path, 'rb').read()):
        if len(b) == 19 and b[0] == 0:
            length, start = struct.unpack('<HH', b[12:16])
            name = b[2:12].decode('latin1').rstrip() if (b[1], length, start) == (3, SIZE, START) else None
        else:
            if name is not None and len(b) == SIZE + 2: yield name, b[1:-1]
            name = None

def model(m):
    word = lambda o: struct.unpack_from('<h', m, o)[0]
    verts = [struct.unpack_from('<hhh', m, 2 + 6*i) for i in range(word(0)//6 + 1)]
    faces, o = [], 4158
    for _ in range(word(4156)):
        n = word(o); faces.append(list(struct.unpack_from('<%dh' % n, m, o + 2))); o += 2 + 2*n
    s = m[12292]
    view = dict(distance=word(12283), magnify=int(word(12288)*100/96)/100,
                rotation=[round((m[12306+k] + 256*m[12309+k])*360/1024) for k in (0, 1)],
                light='%s %s' % (('above', 'centre', 'below')[(s-1) % 3], ('left', 'centre', 'right')[(s-1)//3]))
    return verts, faces, view

if __name__ == '__main__':
    for path in sys.argv[1:]:
        for name, m in files(path):
            v, f, view = model(m)
            print('%s: "%s": %d vertices, %d faces, %s' % (path.rsplit('/', 1)[-1], name, len(v), len(f), view))
            print('  vertices', v); print('  faces', f)
