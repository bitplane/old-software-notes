#!/usr/bin/env python3
"""sheet_marks.py TAKE OUT.png NAME[:offset] ... : frames just before the named marks, in a grid with labels"""
import json, subprocess, sys, io, os
from PIL import Image, ImageDraw
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
take, out = sys.argv[1], sys.argv[2]
ev = json.load(open(W + '/rec/%s.json' % take))
marks = {e['name']: e['t'] for e in ev if e['kind'] == 'mark'}
ims = []
for a in sys.argv[3:]:
    n, _, off = a.partition(':')
    t = marks[n] + float(off or -0.3)
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(max(0, t)), '-i', W + '/rec/%s.mkv' % take, '-frames:v', '1', '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True).stdout
    im = Image.open(io.BytesIO(b)).convert('RGB').resize((480, 384), 0)
    ImageDraw.Draw(im).text((4, 372), '%s %.1f' % (a, t), fill=(0, 255, 0))
    ims.append(im)
cols = 4
S = Image.new('RGB', (cols * 484, ((len(ims) + cols - 1) // cols) * 388), (90, 90, 90))
for i, im in enumerate(ims): S.paste(im, ((i % cols) * 484, (i // cols) * 388))
S.save(out)
