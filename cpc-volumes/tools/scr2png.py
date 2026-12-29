#!/usr/bin/env python3
"""scr2png.py IN OUT.pbm|png [offset] : a 16K Amstrad CPC mode 2 screen dump (&C000-&FFFF) as a 640x400 picture, white on black.
offset = bytes the hardware had scrolled the screen when it was dumped (0 if it had not)."""
import sys, subprocess
d = open(sys.argv[1], 'rb').read(); off = int(sys.argv[3]) if len(sys.argv) > 3 else 0
rows = []
for y in range(200):
    a = (off + (y >> 3)*80) & 0x7FF; base = (y & 7)*0x800
    line = [(d[base + ((a+x) & 0x7FF)] >> (7-b)) & 1 for x in range(80) for b in range(8)]
    rows += [line, line]
pgm = b'P5 640 400 255\n' + bytes(255*v for r in rows for v in r)
subprocess.run(['convert', 'pgm:-', sys.argv[2]], input=pgm, check=True)
