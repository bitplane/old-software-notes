#!/usr/bin/env python3
"""cancel.py : find a button labelled Cancel on the guest screen and click it (inspectors ignore Escape
unless they are the utility kind). Does nothing if there is none. Template: cancel.png (16 colours)."""
import os, subprocess, sys
import numpy as np
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); W = os.environ.get('OC_W') or os.path.expanduser('~/work/landscape-3d-btw')
subprocess.run([D + '/g.py', 'shot', '_c'], check=True)
s = np.array(Image.open(W + '/shots/_c.png').convert('L'), dtype=np.int16)
t = np.array(Image.open(D + '/cancel.png').convert('L'), dtype=np.int16)
h, w = t.shape
v = np.lib.stride_tricks.sliding_window_view(s, (h, w))
ys, xs = np.nonzero(v[:, :, h // 2, w // 2] == t[h // 2, w // 2])
for y, x in zip(ys, xs):
    if (np.abs(v[y, x] - t).sum() < 255 * 3):
        subprocess.run([D + '/g.py', 'click', str(x + w // 2), str(y + h // 2)], check=True); sys.exit(0)
print('no Cancel button')
