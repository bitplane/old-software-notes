import os, re
from PIL import Image
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# frame the finished part: bounding box of everything not black in the drawing area, with a margin, at 16:9
im = Image.open(W + '/sh/r_d10.png').convert('RGB').crop((2, 36, 1154, 628))
x0, y0, x1, y1 = im.point(lambda v: 255 if v > 40 else 0).getbbox()
x0, y0, x1, y1 = x0 + 2, y0 + 36, x1 + 2, y1 + 36
h = round((y1 - y0) * 1.04); w = round(h * 16 / 9); cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
top = max(36, min(cy - h // 2, 628 - h)); left = max(2, min(cx - w // 2, 1154 - w))
box = (left, top, left + w, top + h)
p = W + '/tools/render.py'; s = open(p).read()
s = re.sub(r"crop\(\([\d, ]+\)\)\.resize\(\(1280, 720\)", "crop(%r).resize((1280, 720)" % (box,), s)
open(p, 'w').write(s)
print('part', (x0, y0, x1, y1), 'crop', box)
