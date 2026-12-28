#!/usr/bin/env python3
# dxfpng.py IN.dxf OUT.png - quick picture of the program's DXF (LINE, POLYLINE, CIRCLE, ARC,
# TEXT, INSERT). Arc bulges are ignored. Needs Pillow. A viewing aid, not the format reader.
import sys, math, collections
from PIL import Image, ImageDraw, ImageFont
L = open(sys.argv[1], encoding='latin1').read().split('\n')
ents = []
for i in range(0, len(L) - 1, 2):
    c, v = int(L[i]), L[i + 1].rstrip('\r')
    if c == 0: ents.append((v, {}))
    elif ents: ents[-1][1][c] = v
sec, blocks, main, cur, poly = None, {}, [], None, None
for t, d in ents:
    if t == 'SECTION': sec = d.get(2); continue
    if sec not in ('BLOCKS', 'ENTITIES') or t in ('ENDSEC', 'SEQEND', 'EOF'): continue
    if t == 'BLOCK': cur = blocks.setdefault(d.get(2), []); continue
    if t == 'ENDBLK': cur = None; continue
    if t == 'VERTEX': poly.append((float(d[10]), float(d[20]))); continue
    v = []
    (cur if sec == 'BLOCKS' else main).append((t, d, v))
    if t == 'POLYLINE': poly = v
lines, texts = [], []
def draw(lst, ox, oy, sx, sy):
    at = lambda x, y: (ox + x * sx, oy + y * sy)
    for t, d, v in lst:
        f = lambda k, z=0: float(d.get(k, z))
        if t == 'LINE': lines.append([at(f(10), f(20)), at(f(11), f(21))])
        elif t == 'POLYLINE' and v: lines.append([at(*p) for p in v + (v[:1] if int(f(70)) & 1 else [])])
        elif t in ('CIRCLE', 'ARC'):
            a0, a1 = (0, 360) if t == 'CIRCLE' else (f(50), f(51))
            if a1 <= a0: a1 += 360
            lines.append([at(f(10) + f(40) * math.cos(math.radians(a0 + (a1 - a0) * i / 32)),
                             f(20) + f(40) * math.sin(math.radians(a0 + (a1 - a0) * i / 32))) for i in range(33)])
        elif t == 'TEXT': texts.append((at(f(10), f(20)), f(40) * sy, d.get(1, '')))
        elif t == 'INSERT':
            draw(blocks.get(d[2], []), ox + f(10) * sx, oy + f(20) * sy, sx * f(41, 1), sy * f(42, 1))
draw(main, 0, 0, 1, 1)
pts = [p for l in lines for p in l]
for (x, y), h, s in texts: pts += [(x, y), (x + 0.6 * h * len(s), y + h)]
x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
k = 1000 / max(x1 - x0, y1 - y0)
P = lambda p: ((p[0] - x0) * k + 20, (y1 - p[1]) * k + 20)
im = Image.new('RGB', (int((x1 - x0) * k) + 40, int((y1 - y0) * k) + 40), 'white'); g = ImageDraw.Draw(im)
for l in lines: g.line([P(p) for p in l], fill='black')
for p, h, s in texts: g.text(P(p), s, fill='black', font=ImageFont.load_default(max(6, h * k)), anchor='ls')
im.save(sys.argv[2])
print(sys.argv[2], dict(collections.Counter(t for t, _, _ in main)), 'blocks', list(blocks))
