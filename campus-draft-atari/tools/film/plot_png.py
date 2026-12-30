#!/usr/bin/env python3
"""plot_png.py IN.PLO OUT.png - draws an A3 plot file of Campus Output, HPGL (40 units a mm: PU PD AA CI) or
MP3200 (10 units a mm: M D, W cx,cy,rx,ry,from,to in tenths of a degree). Only what these files use."""
import math, re, sys
from PIL import Image, ImageDraw
text = open(sys.argv[1], 'rb').read().decode('latin-1')
S = 4                                                   # picture pixels per mm
im = Image.new('L', (420 * S, 297 * S), 255); d = ImageDraw.Draw(im); at = (0.0, 0.0); n = 0
hpgl = 'PD' in text
k = S / (40 if hpgl else 10)
def px(p): return (p[0] * k, 297 * S - p[1] * k)
def arc(cx, cy, r, a0, sweep):
    steps = max(4, int(abs(sweep) / 2))
    pts = [(cx + r * math.cos(math.radians(a0 + sweep * i / steps)), cy + r * math.sin(math.radians(a0 + sweep * i / steps)))
           for i in range(steps + 1)]
    d.line([px(p) for p in pts], fill=0)
    return pts[-1]
for cmd in re.findall(r'(PU|PD|AA|CI|W|M|D)(-?[\d.,-]+)', text):
    name, v = cmd[0], [float(x) for x in cmd[1].strip(',').split(',')]
    n += 1
    if name in ('PU', 'PD', 'M', 'D'):
        for x, y in zip(v[::2], v[1::2]):
            if name in ('PD', 'D'):
                d.line([px(at), px((x, y))], fill=0)
            at = (x, y)
    elif name == 'AA':
        cx, cy = v[:2]
        at = arc(cx, cy, math.hypot(at[0] - cx, at[1] - cy), math.degrees(math.atan2(at[1] - cy, at[0] - cx)), v[2])
    elif name == 'CI':
        arc(at[0], at[1], v[0], 0, 360)
    elif name == 'W':
        cx, cy, r, _, a0, a1 = v[:6]
        arc(cx, cy, r, a0 / 10, ((a1 - a0) / 10) % 360 or 360)
im.save(sys.argv[2])
print(sys.argv[2], n, 'commands')
