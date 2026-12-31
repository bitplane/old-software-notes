#!/usr/bin/env python3
"""mfm.py IN.mfm OUT.dsk : HxC MFM image (as MAME writes it) -> extended CPC DSK."""
import sys, struct
d = open(sys.argv[1], 'rb').read()
assert d[:6] == b'HXCMFM'
ntr, nsd = struct.unpack_from('<HB', d, 7)
off = struct.unpack_from('<I', d, 15)[0]
tracks = {}
for i in range(ntr * nsd):
    t, s, size, o = struct.unpack_from('<HBII', d, off + 11*i)
    bits = ''.join(f'{b:08b}' for b in d[o:o+size]); bits = bits * 3
    sync = '0100010010001001' * 3
    p = 0; idam = None; secs = {}
    def byte(q): return int(bits[q+1:q+16:2] or '0', 2)
    while True:
        p = bits.find(sync, p)
        if p < 0 or p >= size*8: break
        p += 48; m = byte(p)
        if m == 0xFE: idam = bytes(byte(p+16*k) for k in range(1, 5))
        elif m in (0xFB, 0xF8) and idam:
            n = 128 << min(idam[3], 6)
            secs.setdefault(idam, bytes(byte(p+16*k) for k in range(1, n+1))); idam = None
    tracks[(t, s)] = secs
hdr = bytearray(256); hdr[:34] = b'EXTENDED CPC DSK File\r\nDisk-Info\r\n'; hdr[0x30] = ntr; hdr[0x31] = nsd
body = b''; k = 0
for t in range(ntr):
    for s in range(nsd):
        secs = tracks[(t, s)]
        if not secs: k += 1; continue
        ti = bytearray(256); ti[:12] = b'Track-Info\r\n'; ti[0x10] = t; ti[0x11] = s
        ti[0x14] = min(list(secs)[0][3], 6); ti[0x15] = len(secs); ti[0x16] = 0x4E; ti[0x17] = 0xE5
        data = b''
        for j, (c, v) in enumerate(secs.items()):
            ti[0x18+8*j:0x18+8*j+8] = bytes(c) + b'\0\0' + struct.pack('<H', len(v)); data += v
        data += bytes(-len(data) % 256)
        hdr[0x34+k] = (256 + len(data)) // 256; k += 1; body += bytes(ti) + data
open(sys.argv[2], 'wb').write(bytes(hdr) + body)
