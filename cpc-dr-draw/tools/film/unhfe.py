#!/usr/bin/env python3
# unhfe.py IN.hfe BASE.dsk OUT.dsk : put the sectors of an MFM HFE image back into a copy of a CPC .dsk
import sys
h = open(sys.argv[1], 'rb').read(); d = bytearray(open(sys.argv[2], 'rb').read())
assert h[:8] == b'HXCPICFE'
lut = int.from_bytes(h[0x12:0x14], 'little') * 512
def sectors(t):
    off = int.from_bytes(h[lut+4*t:lut+4*t+2], 'little') * 512; n = int.from_bytes(h[lut+4*t+2:lut+4*t+4], 'little')
    raw = b''.join(h[off+i:off+i+256] for i in range(0, ((n + 511) // 512) * 512, 512))[:n // 2]
    bits = ''.join(format(b, '08b')[::-1] for b in raw); bits += bits[:20000]
    sync = '0100010010001001' * 3; at = 0; found = {}; ident = None
    while True:
        at = bits.find(sync, at)
        if at < 0: return found
        at += len(sync)
        byte = lambda k: int(bits[at+16*k+1:at+16*k+16:2], 2)
        mark = byte(0)
        if mark == 0xFE: ident = byte(3)
        elif mark in (0xFB, 0xF8) and ident is not None and ident not in found:
            found[ident] = bytes(byte(k) for k in range(1, 513)); ident = None
ext = d[:8] == b'EXTENDED'; off = 0x100; changed = 0
for t in range(d[0x30]):
    size = d[0x34+t] * 256 if ext else d[0x32] + 256 * d[0x33]
    if not size: continue
    got = sectors(t); p = off + 256
    for k in range(d[off+0x15]):
        e = d[off+0x18+8*k:off+0x20+8*k]; n = (e[6] | e[7] << 8) if ext else 128 << d[off+0x14]
        s = got[e[2]]
        if d[p:p+n] != s[:n]: changed += 1
        d[p:p+n] = s[:n]; p += n
    off += size
open(sys.argv[3], 'wb').write(d); print('sectors changed:', changed)
