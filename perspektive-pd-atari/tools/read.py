#!/usr/bin/env python3
"""read.py FILE...  - reads Perspektive 1.1 files: .PER (the model), .CAD (TechnoBox/Campus export), .AOB (Arabesque export)."""
import struct, sys

def per(path):
    v = open(path, 'rb').read().decode('cp437').split()
    view = [tuple(float(x) for x in v[i:i+3]) for i in (0, 3, 6)]
    i, points = 9, []
    while int(v[i]) != 9999:
        points.append((int(v[i]), tuple(float(x) for x in v[i+1:i+4]))); i += 4
    i += 4                                  # 9999 0. 0. 0.
    faces = []
    while int(v[i]) != 9999:
        obj, ring = int(v[i]), [int(v[i+1])]
        i += 2
        while True:                         # a ring ends where its first number comes again
            n = int(v[i]); i += 1
            if n == ring[0]: break
            ring.append(n)
        faces.append((obj, ring))
    return {'viewpoint': view[0], 'target': view[1], 'centre': view[2], 'points': points, 'faces': faces}

def ffp(b):
    """Motorola Fast Floating Point: 24-bit mantissa, sign bit, 7-bit exponent (excess 64)."""
    w = struct.unpack('>I', b)[0]
    if not w: return 0.0
    return (-1 if w & 0x80 else 1) * (w >> 8) / 2**24 * 2.0**((w & 0x7f) - 64)

def cad(path):
    """Lines in mm: x = screen x / 2, y = 210 - screen y / 2 (y upwards)."""
    d = open(path, 'rb').read()
    n = struct.unpack('>I', d[0x1c:0x20])[0]          # bytes of line records
    out = []
    for o in range(0x40, 0x40 + n, 20):
        assert d[o:o+4] == b'\x02\x01\x14\x09', (path, o)
        out.append(tuple(round(ffp(d[o+4+4*k:o+8+4*k]), 3) for k in range(4)))
    return out

def aob(path):
    """Lines in units of 1/22.5 screen pixel, y downwards."""
    d = open(path, 'rb').read()
    assert d[:4] == b'tC\x00d', path
    words = struct.unpack('>I', d[8:12])[0]           # length of the records in 16-bit words
    out = []
    for o in range(18, 18 + 2*words, 26):
        r = struct.unpack('>13H', d[o:o+26])
        assert r[0] == 1 and r[12] == 0x0d, (path, o)
        out.append(r[4:8])                            # r[8:12] repeats the same box
    return out

if __name__ == '__main__':
    for p in sys.argv[1:]:
        e = p.rsplit('.', 1)[-1].upper()
        r = {'PER': per, 'CAD': cad, 'AOB': aob}[e](p)
        if e == 'PER':
            print(f"{p}: from {r['viewpoint']} to {r['target']} centre {r['centre']}, {len(r['points'])} points, {len(r['faces'])} faces")
        else:
            print(f"{p}: {len(r)} lines, first {r[:2]}")
