#!/usr/bin/env python3
"""findcur.py SHOT.png : find VersaCAD's small + cursor (7 to 9 dots each way) in an 800x600 shot."""
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('L'); W, H = im.size; p = im.load()
lit = lambda x, y: 0 <= x < W and 0 <= y < H and p[x, y] > 128
hits = []
for y in range(3, H - 3):
    for x in range(3, W - 3):
        if all(lit(x + d, y) for d in (-3, -2, 2, 3)) and all(lit(x, y + d) for d in (-3, -2, 2, 3)) \
           and not lit(x - 2, y - 2) and not lit(x + 2, y + 2) and not lit(x - 2, y + 2) and not lit(x + 2, y - 2) \
           and not lit(x - 6, y) and not lit(x, y - 6):
            hits.append((x, y))
print(hits[:5])
