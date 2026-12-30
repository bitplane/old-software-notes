#!/usr/bin/env python3
"""Write an empty DOS 3.3 data disk (.do): 35 tracks, 16 sectors.  usage: blankdos.py OUT.do"""
import sys
img = bytearray(143360)
def sec(t, s): return (t*16+s)*256
v = bytearray(256)
v[1], v[2], v[3], v[6], v[0x27] = 17, 15, 3, 254, 122
v[0x30], v[0x31], v[0x34], v[0x35], v[0x36], v[0x37] = 18, 1, 35, 16, 0, 1
for t in range(35):
    if t not in (0, 17): v[0x38+4*t] = v[0x39+4*t] = 0xff     # free
img[sec(17, 0):sec(17, 0)+256] = v
for s in range(15, 1, -1):
    img[sec(17, s)+1], img[sec(17, s)+2] = 17, s-1
open(sys.argv[1], 'wb').write(img)
