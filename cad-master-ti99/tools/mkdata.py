#!/usr/bin/env python3
"""mkdata.py SAVED.dsk OUT.dsk : a disk image holding only the SCREENS file of SAVED.dsk."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tidisk import files
f = [f for f in files(sys.argv[1]) if f['name'] == 'SCREENS'][0]
src = open(sys.argv[1], 'rb').read()
data = f['data']; n = len(data)//256
s = bytearray(360*256)
s[0:10] = b'CADDATA   '; s[10:12] = (360).to_bytes(2, 'big'); s[12] = 9; s[13:16] = b'DSK'
s[16] = 0x20; s[17] = 40; s[18] = 1; s[19] = 1
bm = bytearray(b'\xff'*200)
for i in range(360): bm[i//8] &= ~(1 << (i % 8)) & 0xff
for i in [0, 1, 2] + list(range(34, 34+n)): bm[i//8] |= 1 << (i % 8)
s[0x38:0x38+200] = bm
s[256:258] = (2).to_bytes(2, 'big')                       # file index: one descriptor, in sector 2
fdr = bytearray(src[f['fdr']*256:f['fdr']*256+256])
fdr[28:256] = bytes(228)
start, last = 34, n-1                                      # one contiguous cluster
fdr[28:31] = bytes([start & 0xff, ((start >> 8) & 0x0f) | ((last & 0x0f) << 4), last >> 4])
s[512:768] = fdr
s[34*256:34*256+len(data)] = data
s[34*256:34*256+9216] = bytes(9216)                        # the part the program never writes: leftovers of the old disk
open(sys.argv[2], 'wb').write(s)
