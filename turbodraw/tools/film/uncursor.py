#!/usr/bin/env python3
"""uncursor.py WORK : the X server drew its own X-shaped pointer over some stills (where the program hides its own).
Find it by shape and put back what is underneath, from the nearest still that doesn't have it there. Writes WORK/clean/."""
import json, os, sys
import numpy as np
from PIL import Image
W = sys.argv[1]; os.makedirs(f'{W}/clean', exist_ok=True)
load = lambda k: np.array(Image.open(f'{W}/stills/{k:05d}.png').convert('RGB'))
n = len(os.listdir(f'{W}/stills'))
ref = load(0)[150:200, 300:345]                       # DOS menu: nothing but the X cursor on black there
white = np.argwhere((ref == 255).all(2)) if (ref == 255).all(2).any() else np.argwhere(ref.sum(2) > 500)
y0, x0 = white.min(0); white = white - (y0, x0)
h, w = white.max(0) + 1
shape = np.zeros((h + 2, w + 2), bool); shape[white[:, 0] + 1, white[:, 1] + 1] = True
out = np.zeros_like(shape); out[0, :] = out[-1, :] = out[:, 0] = out[:, -1] = True; out &= ~shape
while True:                                            # everything reachable from outside without crossing the outline
    g = out.copy(); g[1:] |= out[:-1]; g[:-1] |= out[1:]; g[:, 1:] |= out[:, :-1]; g[:, :-1] |= out[:, 1:]; g &= ~shape
    if (g == out).all(): break
    out = g
mask = ~out
m = mask.copy(); m[1:] |= mask[:-1]; m[:-1] |= mask[1:]; m[:, 1:] |= mask[:, :-1]; m[:, :-1] |= mask[:, 1:]
my, mx = np.nonzero(m)
colour = load(0)[150 + y0 + white[0, 0], 300 + x0 + white[0, 1]]
hits = {}
for k in range(n):
    a = load(k); lit = (a == colour).all(2)
    ys, xs = np.nonzero(lit[:400 - h + 1, :640 - w + 1] if False else lit)
    cand = set(zip(ys - white[0, 0], xs - white[0, 1]))
    found = [(y, x) for y, x in cand if 0 <= y and 0 <= x and y + h <= 400 and x + w <= 640 and lit[y + white[:, 0], x + white[:, 1]].mean() > .97]
    if found: hits[k] = found
def boxes(k):
    for y, x in hits.get(k, []):
        yy, xx = my + y - 1, mx + x - 1
        ok = (yy >= 0) & (yy < 400) & (xx >= 0) & (xx < 640)
        yield yy[ok], xx[ok]
for k in range(n):
    a = load(k)
    for yy, xx in boxes(k):
        todo = np.ones(len(yy), bool)
        for d in range(1, 60):
            for j in (k - d, k + d):
                if 0 <= j < n and todo.any():
                    other = np.zeros((400, 640), bool)
                    for oy, ox in boxes(j): other[oy, ox] = True
                    take = todo & ~other[yy, xx]
                    b = load(j)
                    if abs(int((b[:, 64] > 0).sum()) - int((a[:, 64] > 0).sum())) < 60:      # same screen mode
                        a[yy[take], xx[take]] = b[yy[take], xx[take]]; todo &= ~take
            if not todo.any(): break
        a[yy[todo], xx[todo]] = 0
    Image.fromarray(a).save(f'{W}/clean/{k:05d}.png', compress_level=1)
print('stills', n, 'had the X pointer', len(hits), 'colour', colour.tolist(), 'size', w, h)
