#!/usr/bin/env python3
"""sheet.py OUT.png STILL... : the named stills side by side, three to a row."""
import sys
from PIL import Image, ImageDraw
fs = sys.argv[2:]
cols = 3 if len(fs) > 4 else 2
m = Image.new('RGB', (800 * cols, 600 * ((len(fs) + cols - 1) // cols)))
for i, f in enumerate(fs):
    m.paste(Image.open(f).convert('RGB'), ((i % cols) * 800, (i // cols) * 600))
    ImageDraw.Draw(m).text(((i % cols) * 800 + 4, (i // cols) * 600 + 588), f.split('/')[-1], fill=(255, 255, 0))
m.save(sys.argv[1])
