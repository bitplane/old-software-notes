#!/usr/bin/env python3
"""pcxcheck.py EMPTY.PCX FILE.BDF...  -  compares each drawing with the picture (.PCX) that bCAD wrote beside it.

The pictures were made with the first view of a full-screen window: one dot is 1 mm, and 0,0 is 7 dots from the lower left corner.
EMPTY.PCX, a picture without anything drawn, gives the grid. Needs Pillow."""
import os
import sys

from PIL import Image

import bcad

RGB = {1: (170, 0, 0), 2: (255, 255, 0), 3: (0, 170, 0), 4: (0, 170, 170), 5: (0, 85, 170), 6: (170, 0, 170), 7: (170, 170, 170),
       9: (255, 170, 0), 10: (170, 85, 0), 11: (85, 85, 0), 12: (0, 85, 85), 13: (85, 0, 85), 14: (255, 170, 170), 15: (255, 255, 255)}

MARKED = (85, 85, 85)  # dark grey: a marked object


def inside(x, y, q):
    c = False
    for a, b in zip(q, q[1:] + q[:1]):
        if (a[1] > y) != (b[1] > y) and x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]:
            c = not c
    return c


def picture(layers):
    """dots as {(x, y): color}, y up"""
    d = {}
    for lay in layers:
        for q, color, solid, thick in bcad.strokes(lay['objects']):
            q = [p[:2] for p in q]
            for a, b in zip(q, q[1:] + (q[:1] if solid else [])):
                n = max(1, int(2 * max(abs(a[0] - b[0]), abs(a[1] - b[1]))))
                for i in range(n + 1):
                    d[round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n)] = color
            if solid:
                xs, ys = [p[0] for p in q], [p[1] for p in q]
                for x in range(int(min(xs)), int(max(xs)) + 2):
                    for y in range(int(min(ys)), int(max(ys)) + 2):
                        if inside(x, y, q):
                            d[x, y] = color
    return d


def main(empty, *files):
    grid = Image.open(empty).convert('RGB')
    w, h = grid.size
    g = grid.load()
    for f in files:
        p = os.path.splitext(f)[0] + '.PCX'
        with open(f, 'rb') as fh:
            ours = picture(bcad.read(fh.read()))
        im = Image.open(p).convert('RGB')
        q = im.load()
        real = {(x - 7, h - 1 - y): q[x, y] for x in range(w) for y in range(h) if q[x, y] != g[x, y]}
        near = [(i, j) for i in (0, -1, 1) for j in (0, -1, 1)]
        ours = {k: RGB[c] for k, c in ours.items() if 1 <= k[0] < w - 8 and 1 <= k[1] < h - 1}
        a = [k for k, c in ours.items() if not any(real.get((k[0] + i, k[1] + j)) in (c, MARKED) or c == g[k[0] + 7, h - 1 - k[1]] for i, j in near)]
        b = [k for k, c in real.items() if not any((c == MARKED and (k[0] + i, k[1] + j) in ours) or ours.get((k[0] + i, k[1] + j)) == c for i, j in near)]
        print(f'{os.path.basename(f)}: {len(ours)} dots of ours, {len(a)} not in the picture {a[:3]}; {len(real)} in the picture, {len(b)} not ours {b[:3]}')


if __name__ == '__main__':
    main(*sys.argv[1:])
