#!/usr/bin/env python3
"""plt2png.py FILE.PLT OUT.png [mm x0 y0 x1 y1] - draws a plot file of DESI-III, 40 units to the mm. Run it with python3 -I."""
import sys, re
from PIL import Image, ImageDraw
b = open(sys.argv[1], 'rb').read().decode('latin-1'); a = [float(v) for v in sys.argv[3:7]] or [0, 0, 594, 420]
COL = ['#000', '#a05000', '#f00', '#f90', '#cc0', '#0a0', '#0aa', '#00f', '#f0f', '#f88', '#888']
W = 1400; k = W/(a[2]-a[0]); im = Image.new('RGB', (W, round((a[3]-a[1])*k)), 'white'); d = ImageDraw.Draw(im); at = (0, 0); pen = 1; n = 0
for m in re.finditer(r'(SP|PU|PD)([-\d.,]*);', b):
    if m[1] == 'SP': pen = int(m[2] or 1); continue
    v = [float(q)/40 for q in m[2].split(',') if q]
    for p in zip(v[::2], v[1::2]):
        if m[1] == 'PD': d.line([((q[0]-a[0])*k, im.height-(q[1]-a[1])*k) for q in (at, p)], fill=COL[pen % 11]); n += 1
        at = p
im.save(sys.argv[2]); print(n, 'strokes')
