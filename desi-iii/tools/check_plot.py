#!/usr/bin/env python3
"""check_plot.py NAME.DIN NAME.PLT - for each line, circle, arc and rectangle of an A2 drawing, finds how far the nearest plotted strokes are from it. Run it with python3 -I."""
import sys, re, math, importlib.util, os
sp = importlib.util.spec_from_file_location('d', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'desi_din.py')); D = importlib.util.module_from_spec(sp); sp.loader.exec_module(D)
S = []; at = (0, 0)
for m in re.finditer(r'(PU|PD)([-\d,]+);', open(sys.argv[2], 'rb').read().decode('latin-1')):
    v = [int(q)/40 for q in m[2].split(',')]; p = (v[0], v[1])
    if m[1] == 'PD': S.append((at, p))
    at = p
def dist(p):
    b = 1e9
    for (x, y), (u, v) in S:
        dx, dy = u-x, v-y; l = dx*dx+dy*dy; t = max(0, min(1, ((p[0]-x)*dx+(p[1]-y)*dy)/l)) if l else 0; b = min(b, math.hypot(x+t*dx-p[0], y+t*dy-p[1]))
    return b
for e in D.read(sys.argv[1])[-1].items:
    d = e.data; P = []
    if e.type == 1: P = [tuple(d['a'][i]+(d['b'][i]-d['a'][i])*k/8 for i in (0, 1)) for k in range(9)]
    elif 6 <= e.type <= 11:
        for k in range(17):
            a = math.radians(d['begin']+d['sweep']*k/16); w = math.radians(d['turn']); x, y = d['radius']*math.cos(a), d['radius']*d['ratio']*math.sin(a)
            P.append((d['centre'][0]+x*math.cos(w)-y*math.sin(w), d['centre'][1]+x*math.sin(w)+y*math.cos(w)))
    elif e.type == 12: P = [(d['corner'][0]+d['width']*i, d['corner'][1]+d['height']*j) for i, j in ((0, 0), (1, 0), (1, 1), (0, 1), (.5, 0), (0, .5))]
    elif e.type in (4, 5): P = [(d['centre'][0]+d['radius']*math.cos(math.radians(d['begin']+360*k/d['sides'])), d['centre'][1]+d['radius']*math.sin(math.radians(d['begin']+360*k/d['sides']))) for k in range(d['sides'])]
    elif e.type == 23: P = d['points']
    if P: print(f"{D.KIND[e.type]:18} width {e.colour} pattern {e.pattern}: farthest {max(map(dist, P)):.3f} mm")
