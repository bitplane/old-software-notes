#!/usr/bin/env python3
"""pcl.py FILE OUT.png  -  the picture in a file that bCAD printed for an HP LaserJet (raster graphics only). Needs Pillow."""
import re
import sys

from PIL import Image

d = open(sys.argv[1], 'rb').read()
rows, p, rest = [], 0, b''
while p < len(d):
    m = re.compile(rb'\x1b\*b(\d+)W').match(d, p)
    if m:
        n = int(m[1])
        rows.append(d[m.end():m.end() + n])
        p = m.end() + n
    else:
        rest += d[p:p + 1]
        p += 1
print(len(rows), 'rows of', {len(r) for r in rows}, 'bytes; other commands', rest)
w = max(map(len, rows))
im = Image.frombytes('1', (w * 8, len(rows)), b''.join(r.ljust(w, b'\0') for r in rows))
Image.eval(im.convert('L'), lambda v: 255 - v).save(sys.argv[2])
