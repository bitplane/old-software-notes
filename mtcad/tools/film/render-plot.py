import argparse
from math import cos, radians, sin
from pathlib import Path
import re
from PIL import Image, ImageDraw, ImageFont

parser = argparse.ArgumentParser(description="Preview the HP-GL commands MTcad emits for this plan.")
parser.add_argument("plot", type=Path)
parser.add_argument("image", type=Path)
options = parser.parse_args()
source = options.plot.read_bytes()
_, _, xmax, ymax = map(int, re.search(rb'IW([0-9,]+)', source).group(1).split(b','))
scale = 0.12
margin = 25
image = Image.new('RGB', (round(xmax*scale)+2*margin, round(ymax*scale)+2*margin), 'white')
pen = ImageDraw.Draw(image)
def pixel(p):
    return p[0]*scale+margin, (ymax-p[1])*scale+margin

p = (0, 0)
pen_down = False
height_cm = .3
for i, segment in enumerate(re.split(rb'(LB[^\x03]*\x03)', source)):
    if i % 2:
        letter = segment[2:-1].lstrip(b'\x0f').decode('ascii')
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', round(height_cm*400*scale))
        pen.text(pixel(p), letter, font=font, fill='black', anchor='mm')
        continue
    for command in segment.split(b';'):
        op, args = command[:2], command[2:]
        if op in (b'PU', b'PD'):
            pen_down = op == b'PD'
            if args:
                a = tuple(map(int, args.split(b',')))
                if pen_down:
                    pen.line((pixel(p), pixel(a)), fill='black', width=2)
                p = a
        elif op == b'AA':
            x, y, turn, step = map(float, args.split(b','))
            dx, dy = p[0]-x, p[1]-y
            count = round(abs(turn)/step)
            points = [(x+dx*cos(a)-dy*sin(a), y+dx*sin(a)+dy*cos(a)) for a in (radians(turn*j/count) for j in range(count+1))]
            if pen_down:
                pen.line([pixel(v) for v in points], fill='black', width=2)
            p = points[-1]
        elif op == b'SI':
            _, height_cm = map(float, args.split(b','))
        elif op not in (b'', b'IN', b'LT', b'CS', b'CA', b'LO', b'IW', b'SP', b'DI', b'PG'):
            raise ValueError(command)

image.save(options.image)
