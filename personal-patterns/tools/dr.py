#!/usr/bin/env python3
"""dr.py drag X1 Y1 X2 Y2 [X3 Y3 ...]  (press at the first point, move through the rest, release)
   dr.py right X Y | shift X Y (shift-click) | crop NAME (picture of the drawing window into e2/d/)"""
import os, sys, time, subprocess
W = os.path.expanduser('~/work/personal-patterns')
sys.path.insert(0, W + '/scripts')
import pp
cmd, a = sys.argv[1], sys.argv[2:]
if cmd == 'drag':
    pts = [(int(a[i]), int(a[i + 1])) for i in range(0, len(a), 2)]
    pp.xdo('mousemove', *pts[0]); time.sleep(0.3)
    pp.xdo('mousedown', 1); time.sleep(0.2)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for s in range(1, 9):
            pp.xdo('mousemove', round(x0 + (x1 - x0) * s / 8), round(y0 + (y1 - y0) * s / 8)); time.sleep(0.03)
    time.sleep(0.2); pp.xdo('mouseup', 1); time.sleep(0.6)
elif cmd == 'shift':
    pp.xdo('keydown', 'shift'); pp.click(int(a[0]), int(a[1])); pp.xdo('keyup', 'shift'); time.sleep(0.4)
elif cmd == 'crop':
    os.makedirs(W + '/e2/d', exist_ok=True)
    subprocess.run(['import', '-window', 'root', '-crop', '420x430+302+180', '+repage', f'{W}/e2/d/{a[0]}.png'], env=pp.ENV, check=True)
