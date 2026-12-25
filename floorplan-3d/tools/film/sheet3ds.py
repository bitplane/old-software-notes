#!/usr/bin/env python3
"""box3ds.py OUT.3ds X Y Z - write a plain box in millimetres as a 3DS file (one mesh, one green material)."""
import struct, sys
def ch(i, d): return struct.pack('<HI', i, len(d) + 6) + d
def main():
    x, y, z = map(float, sys.argv[2:5])
    v = [(a, b, c) for c in (0, z) for b in (0, y) for a in (0, x)]
    q = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6)]
    f = [t for a, b, c, d in q for t in ((a, b, c), (a, c, d))]
    verts = ch(0x4110, struct.pack('<H', 8) + b''.join(struct.pack('<3f', *p) for p in v))
    mat = ch(0x4130, b'GREEN\0' + struct.pack('<H', 12) + struct.pack('<12H', *range(12)))
    faces = ch(0x4120, struct.pack('<H', 12) + b''.join(struct.pack('<4H', *t, 7) for t in f) + mat)
    col = lambda i, n: ch(i, ch(0x0011, bytes([n // 4, n, n // 3])))
    m = ch(0xAFFF, ch(0xA000, b'GREEN\0') + col(0xA010, 90) + col(0xA020, 170) + col(0xA030, 0))
    ed = ch(0x3D3D, ch(0x3D3E, struct.pack('<I', 3)) + m + ch(0x0100, struct.pack('<f', 1)) + ch(0x4000, b'BOX\0' + ch(0x4100, verts + faces)))
    open(sys.argv[1], 'wb').write(ch(0x4D4D, ch(0x0002, struct.pack('<I', 3)) + ed))
main()
