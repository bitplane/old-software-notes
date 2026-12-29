#!/usr/bin/env python3
"""Make an empty 800K ProDOS data disk from a .2mg whose files are all in the volume directory.
usage: blank800.py IN.2mg OUT.2mg   (removes every directory entry and rebuilds the free-block map)"""
import sys, struct
raw = bytearray(open(sys.argv[1], 'rb').read())
off = struct.unpack('<I', raw[24:28])[0]; d = memoryview(raw)[off:off+1600*512]
n, first = 2, True
while n:
    b = n*512
    for i in range(1 if first else 0, 13): d[b+4+i*39:b+4+(i+1)*39] = bytes(39)
    if first: struct.pack_into('<H', d, b+4+33, 0)
    n = struct.unpack('<H', d[b+2:b+4])[0]; first = False
free = bytearray(512)
for k in range(7, 1600): free[k//8] |= 0x80 >> (k % 8)
d[6*512:7*512] = free
d[7*512:] = bytes(len(d) - 7*512)
open(sys.argv[2], 'wb').write(raw)
