#!/usr/bin/env python3
"""unlz91.py IN.EXE OUT.bin - unpack the body of an LZEXE 0.91 program (for reading its strings)."""
import struct, sys
d = open(sys.argv[1], 'rb').read()
assert d[0x1c:0x20] == b'LZ91'
hp, cs = struct.unpack_from('<H', d, 8)[0], struct.unpack_from('<H', d, 0x16)[0]
info = (hp + cs) * 16
p = info - struct.unpack_from('<H', d, info + 8)[0] * 16
out = bytearray(); buf = cnt = 0
def byte():
    global p
    p += 1; return d[p - 1]
def word():
    a = byte(); return a | byte() << 8
def bit():
    global buf, cnt
    b = buf & 1; cnt -= 1
    if cnt == 0: buf, cnt = word(), 16
    else: buf >>= 1
    return b
buf, cnt = word(), 16
while True:
    if bit(): out.append(byte()); continue
    if not bit():
        n = (bit() << 1 | bit()) + 2
        span = byte() - 0x100
    else:
        lo, hi = byte(), byte()
        span = (lo | ((hi & ~7) << 5) | 0xE000) - 0x10000
        n = (hi & 7) + 2
        if n == 2:
            n = byte()
            if n == 0: break
            if n == 1: continue
            n += 1
    for _ in range(n): out.append(out[span])
open(sys.argv[2], 'wb').write(out)
