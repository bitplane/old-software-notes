#!/usr/bin/env python3
"""check.py FILM SHEETPREFIX - stills of 2 s or more, and contact sheets with a picture every 5 s"""
import subprocess, sys
from PIL import Image, ImageChops, ImageDraw
F, P = sys.argv[1:3]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '4', '-i', F, '-vf', 'scale=640:360', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
prev, start, i, tiles = None, 0, 0, []
def end(i):
    if (i - start) / 30 >= 2: print('still %.1f s at %.1f' % ((i - start) / 30, start / 30))
while True:
    raw = p.stdout.read(640 * 360)
    if len(raw) < 640 * 360: break
    im = Image.frombytes('L', (640, 360), raw)
    if prev is not None and sum(ImageChops.difference(im, prev).histogram()[48:]) >= 4: end(i); start = i
    if i % 150 == 75:
        t = im.copy(); d = ImageDraw.Draw(t); d.rectangle((590, 345, 640, 360), fill=0); d.text((595, 347), '%d' % (i // 30), fill=255); tiles.append(t)
    prev = im; i += 1
end(i)
for k in range(0, len(tiles), 30):
    part = tiles[k:k + 30]; out = Image.new('L', (644 * 5, 364 * ((len(part) + 4) // 5)), 120)
    for n, t in enumerate(part): out.paste(t, ((n % 5) * 644, (n // 5) * 364))
    out.resize((out.width * 3 // 5, out.height * 3 // 5), Image.LANCZOS).save('%s%d.png' % (P, k // 30))
print('frames', i, 'sheets', (len(tiles) + 29) // 30)
