#!/usr/bin/env python3
"""cam.py x,y,z ... - feet in the first perspective view of a new model (window maximised, 1024x768) to screen pixels. CAM=file for another view
cam.py -fit FILE < lines 'x y z u v' - work out a view from known points"""
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
if sys.argv[1] == '-fit':
    r = []
    pts = [list(map(float, l.split())) for l in sys.stdin if l.strip()]
    for x, y, z, u, v in pts:
        r += [[x, y, z, 1, 0, 0, 0, 0, -u*x, -u*y, -u*z, -u], [0, 0, 0, 0, x, y, z, 1, -v*x, -v*y, -v*z, -v]]
    P = np.linalg.svd(np.array(r))[2][-1].reshape(3, 4); np.savetxt(sys.argv[2], P)
    for x, y, z, u, v in pts:
        q = P @ [x, y, z, 1]; print(x, y, z, u, v, '->', *(q[:2]/q[2]).round(1))
else:
    P = np.loadtxt(os.environ.get('CAM', H + '/cam.txt'))
    for a in sys.argv[1:]:
        q = P @ [*map(float, a.split(',')), 1]; q = q[:2]/q[2]; print('%d,%d' % (round(q[0]), round(q[1])), end=' ')
