#!/usr/bin/python3 -I
# hatchcorner.py PNG X0 Y0 K ANGLE x,y ... - which corner of the shape's box a hatch line of distance 1 goes through (X0, Y0: pixel of 0,0; K: dots a unit)
import sys, math
from PIL import Image
f, X0, Y0, K, an = sys.argv[1], *map(float, sys.argv[2:6]); P = [tuple(map(float, q.split(','))) for q in sys.argv[6:]]
im = Image.open(f).convert('RGB'); px = im.load(); a = math.radians(an); nx, ny = -math.sin(a), math.cos(a)
def ins(x, y):   # inside, and further than .06 from every edge
    c = False
    for (x1, y1), (x2, y2) in zip(P, P[1:]+P[:1]):
        t = max(0, min(1, ((x-x1)*(x2-x1)+(y-y1)*(y2-y1))/((x2-x1)**2+(y2-y1)**2)))
        if math.hypot(x-x1-t*(x2-x1), y-y1-t*(y2-y1)) < .06: return False
        if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1)+x1: c = not c
    return c
s = c = n = 0
for j in range(im.height):
    for i in range(im.width):
        if px[i, j] != (0, 0, 0):
            x, y = (i-X0)/K, (Y0-j)/K
            if ins(x, y): u = 2*math.pi*(x*nx+y*ny); s += math.sin(u); c += math.cos(u); n += 1
ph = math.atan2(s, c)/2/math.pi; xs = [p[0] for p in P]; ys = [p[1] for p in P]
r = []
for name, x, y in (('lower left', min(xs), min(ys)), ('lower right', max(xs), min(ys)), ('upper left', min(xs), max(ys)), ('upper right', max(xs), max(ys))):
    d = (x*nx+y*ny-ph+.5) % 1-.5; r.append((abs(d), name, d))
print(f'{an:5g} dots {n} spread {math.hypot(s, c)/max(n,1):.3f}', ', '.join(f'{q[1]} {q[2]*K:+.1f} px' for q in sorted(r)))
