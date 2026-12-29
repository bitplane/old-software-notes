#!/usr/bin/env python3
"""tmread.py FILE.pro ... : version line and points of a Terramodel project (DBVersion 9.00 seen)."""
import re, struct, sys
for f in sys.argv[1:]:
    d = open(f, 'rb').read()
    print(f.split('/')[-1], d.split(b'\r\n')[0].decode('latin1'))
    # 81 10 00 00 (named) or 01 08 00 00 (no name), E N Z as doubles, u32 0x08000000|point number, then for named points u16 name length, name
    for m in re.finditer(rb'(\x81\x10|\x01\x08)\x00\x00(.{24})(...)\x08(..)', d, re.S):
        e, n, z = struct.unpack('<3d', m[2])
        num = int.from_bytes(m[3], 'little')
        name = d[m.end():m.end()+struct.unpack('<H', m[4])[0]].decode('latin1') if m[1][0] == 0x81 else ''
        print('  point', num, name or '-', n, e, z if z > -1e20 else 'no elevation')
    # polyline: xx 06, u32 n, u8 layer index (0 = first layer), 00 00, u8 colour, 00 00 00 00, 43 01 00 10, 14 zero bytes, 8 fixed bytes,
    # then n vertices of 22 bytes: east, north (doubles), radius (float), u16 type (1 plain, 5 rounded corner). Circles are polylines too.
    for m in re.finditer(rb'.\x06(.)\x00\x00\x00(.)\x00\x00(.)\x00\x00\x00\x00\x43\x01\x00\x10.{14}.{8}', d, re.S):
        n = m[1][0]
        v = [struct.unpack_from('<2dfH', d, m.end() + 22 * i) for i in range(n)]
        print('  pline layer', m[2][0], 'colour', m[3][0], ' '.join('(N%g E%g%s)' % (b, a, ' r%g' % r if t == 5 else '') for a, b, r, t in v))
