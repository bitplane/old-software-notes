#!/usr/bin/env python3
"""epson.py FILE OUT.png - the picture in a file that bCAD printed for an EPSON (ESC A 8 and ESC Z graphics only). Needs Pillow."""
import sys
from PIL import Image
d = open(sys.argv[1], 'rb').read()
p, y, rows, other, x = 0, 0, [], [], 0
while p < len(d):
    if d[p:p+2] == b'\x1bA': p += 3
    elif d[p:p+2] == b'\x1bZ':
        n = d[p+2] + 256*d[p+3]; rows.append((y, d[p+4:p+4+n])); p += 4 + n
    else:
        if d[p] == 10: y += 8
        elif d[p] not in (13, 12): other.append((p, d[p]))
        p += 1
w = max(len(r) for _, r in rows)
im = Image.new('L', (w, y + 8), 255)
for top, r in rows:
    for i, b in enumerate(r):
        for k in range(8):
            if b & (0x80 >> k): im.putpixel((i, top + k), 0)
print(len(rows), 'bands of', w, 'columns; other bytes', other[:8])
im.resize((w, round(im.height * 240 / 72)), 0).convert('1').save(sys.argv[2])
