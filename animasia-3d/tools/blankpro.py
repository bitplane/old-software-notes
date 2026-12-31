#!/usr/bin/env python3
"""usage: blankpro.py OUT.po [BLOCKS] [NAME] ; an empty ProDOS volume (280 blocks = 5.25in, 1600 = 3.5in)"""
import struct, sys
n = int(sys.argv[2]) if len(sys.argv) > 2 else 280
name = (sys.argv[3] if len(sys.argv) > 3 else 'DATA').encode()
d = bytearray(n * 512)
for i, b in enumerate((2, 3, 4, 5)):
    struct.pack_into('<HH', d, b * 512, b - 1 if i else 0, b + 1 if i < 3 else 0)
h = 2 * 512 + 4
d[h] = 0xF0 | len(name); d[h+1:h+1+len(name)] = name
d[h+30] = 0xC3; d[h+31] = 0x27; d[h+32] = 0x0D
struct.pack_into('<HH', d, h + 35, 6, n)
for b in range(7, n): d[6 * 512 + b // 8] |= 0x80 >> (b % 8)
open(sys.argv[1], 'wb').write(d)
