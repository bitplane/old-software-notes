#!/usr/bin/env python3
"""piread.py FILE OUT.png - GIGA-CAD Plus picture pi.NAME / hv.NAME (PRG taken off the disk): a C64 hires bitmap.
2 bytes load address (0x2000), then 8192 bytes: 25 rows of 40 cells of 8 bytes (8000), 192 more. Set bit = dark."""
import sys
from PIL import Image
d = open(sys.argv[1], 'rb').read()
print('load address $%04X, %d bytes; last 192: %s' % (d[0] | d[1] << 8, len(d) - 2, sorted(set(d[8002:]))[:12]))
b = d[2:8002]; im = Image.new('L', (320, 200), 255)
for i, v in enumerate(b):
    cell, line = divmod(i, 8); row, col = divmod(cell, 40)
    for k in range(8):
        if v & (128 >> k): im.putpixel((col*8 + k, row*8 + line), 0)
im.resize((640, 400), Image.NEAREST).save(sys.argv[2])
