# goto.py WINDOW X Y : move the guest mouse pointer to X,Y by looking at the screen (PC-98 mouse.com scales motion unevenly)
import sys, subprocess, io, time, numpy as np
from PIL import Image
w, X, Y = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
T = np.load(__file__.replace('goto.py', 'cursor.npy'))          # RGB crop of the arrow, tip at 0,0
mask = np.argwhere((T.sum(2) == 144) | (T.sum(2) == 765))
def find():
    png = subprocess.run(['import','-window',w,'png:-'], capture_output=True, timeout=8).stdout
    a = np.array(Image.open(io.BytesIO(png)).convert('RGB')).astype(np.int16)
    h, wd = a.shape[0]-T.shape[0], a.shape[1]-T.shape[1]
    s = sum((np.abs(a[y:y+h, x:x+wd] - T[y, x]).sum(2) < 30).astype(np.int16) for y, x in mask)
    y, x = np.unravel_index(s.argmax(), s.shape)
    return (x, y) if s[y, x] >= 0.85*len(mask) else None
def rel(dx, dy):
    while dx or dy:
        a, b = max(-8, min(8, dx)), max(-8, min(8, dy))
        subprocess.run(['xdotool','mousemove_relative','--',str(a),str(b)], timeout=3); time.sleep(0.08); dx -= a; dy -= b
gain = 1.0
for i in range(14):
    p = find()
    if p is None: rel(-24, -16); continue
    dx, dy = X-p[0], Y-p[1]
    if abs(dx) <= 4 and abs(dy) <= 4: break
    rel(int(dx*0.6) or dx, int(dy*0.6) or dy); time.sleep(0.6)
print('pointer', find())
