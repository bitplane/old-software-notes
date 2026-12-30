#!/usr/bin/env python3
# rec.py DIR: read changed screens from DIR/rec.fifo, keep each as DIR/f/FRAME.png
import sys, os
from PIL import Image
d = sys.argv[1]; os.makedirs(d + '/f', exist_ok=True)
with open(d + '/rec.fifo', 'rb') as p:
    while True:
        h = p.readline().split()
        if not h: break
        if h[0] == b'E': open(d + '/f/end', 'w').write(h[1].decode()); break
        fr, w, ht, n = map(int, h[1:])
        buf = p.read(n)
        Image.frombuffer('RGB', (w, n // 4 // w), buf, 'raw', 'BGRX', 0, 1).save('%s/f/%06d.png' % (d, fr), compress_level=1)
