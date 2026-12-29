#!/usr/bin/env python3
"""check.py FOLDER - reads our drawings with radcad.py and compares their points with what was typed into Rad CAD"""
import math, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import radcad

L = [(100,100),(200,100),(200,140),(140,140),(140,220),(100,220),(100,100)]
def z(P): return [(p[0], p[1], p[2] if len(p) > 2 else 0) for p in P]
def move(P, dx, dy): return [(x+dx, y+dy, q) for x, y, q in z(P)]
def turn(P, axis, c, a):
    a = math.radians(a); co, si = math.cos(a), math.sin(a); out = []
    for x, y, q in z(P):
        dx, dy = x-c[0], y-c[1]
        if axis == 'X': out.append((x, c[1]+dy*co+q*si, q*co-dy*si))
        if axis == 'Y': out.append((c[0]+dx*co-q*si, y, q*co+dx*si))
        if axis == 'Z': out.append((c[0]+dx*co+dy*si, c[1]-dx*si+dy*co, q))
    return out
def scale(P, c, fx, fy): return [(c[0]+(x-c[0])*fx, c[1]+(y-c[1])*fy, q) for x, y, q in z(P)]
def circle(c, r, n): return z([(c[0]+r*math.cos(2*math.pi*k/n), c[1]+r*math.sin(2*math.pi*k/n)) for k in list(range(1, n+1))+[1]])
def line(y): return z([(100,y),(200,y)])
# the line 200,100-240,200 spun in quarter turns round x 150
S = [p for a in (0,-90,-180,-270) for p in turn([(200,100),(240,200)], 'Y', (150,150), a)]
SX = turn(S, 'X', (150,150), 30)
CY = lambda f: [(x, y*f, q) for x, y, q in z(P)]
MOV = move(L, 200, 0)

# name: list of (points now, points of the other state or None)
W = {
 'base': [(z(L), None)], 'base2': [(z(L), None)], 'numpt': [(z(L), None)],
 'mov': [(MOV, z(L))], 'movuu': [(MOV, z(L))], 'movcopy': [(MOV, z(L)), (move(L,200,180), None)],
 'scu': [(scale(L,(150,160),2,220/120), z(L))], 'scd': [(scale(L,(150,160),2,2), z(L))],
 'rz90': [(turn(L,'Z',(150,160),90), z(L))], 'rzm90': [(turn(L,'Z',(150,160),-90), z(L))],
 'rz360': [(z(L), z(L))], 'rx60': [(turn(L,'X',(150,160),60), z(L))], 'ry60': [(turn(L,'Y',(150,160),60), z(L))],
 'cir': [(circle((200,200),40,6), None)], 'cirfin': [(circle((300,200),40,6), None)],
 'sp': [(S, z([(200,100),(240,200)]))], 'spcopy': [(S, z([(200,100),(240,200)])), (move(S,320,0), None)],
 'spclean': [(S, None)], 'spuner': [(S, None)], 'spmov': [(move(S,170,100), S)],
 'spry30': [(turn(S,'Y',(150,150),30), S)], 'sprx30': [(SX, S)],
 'sprxy': [(turn(SX,'Y',(150,150),30), SX)], 'sprxz': [(turn(SX,'Z',(150,150),90), SX)],
 'offbase': [(line(200) and z([(40,200),(140,200)]), None)], 'off': [(z([(40,200),(-60,200)]), z([(40,200),(140,200)]))],
 'lines3': [(line(100),None),(line(200),None),(line(300),None)], 'uner1': [(line(100),None),(line(200),None),(line(300),None)],
 'short': [(line(100),None),(line(200),None)], 'unerpair': [(MOV, z(L))], 'erpair': [(line(300),None)], 'erall': [(line(300),None)],
}

def far(a, b): return max((abs(i-j) for p, q in zip(a, b) for i, j in zip(p, q)), default=0) if len(a) == len(b) else 1e9

bad = 0
for n, want in W.items():
    _, _, objs, extra = radcad.read(open(f'{sys.argv[1]}/{n}.cad', 'rb').read())
    worst = 1e9
    if len(objs) == len(want) and not extra:
        worst = 0
        for o, (now, other) in zip(objs, want):
            worst = max(worst, far([p[:3] for p in o['points']], now), 1e9 if (o['other'] is None) != (other is None) else 0)
            if other is not None and o['other']: worst = max(worst, far([p[:3] for p in o['other']['points']], other))
    bad += worst > 0.01
    print(f'{n:9} {len(objs)} objects, furthest point off by {worst:.4f}' + ('  WRONG' if worst > 0.01 else ''))
# the two that depend on the screen
for n, src, h in (('egavga', 'ega', 349), ('cgavga', 'cga', 199)):
    a = radcad.read(open(f'{sys.argv[1]}/{n}.cad', 'rb').read())[2]
    f = os.path.join(sys.argv[1], src + '.cad')
    if not os.path.exists(f): f = os.path.join(sys.argv[2], src + '.cad') if len(sys.argv) > 2 else None
    if f:
        b = radcad.read(open(f, 'rb').read())[2]
        worst = max(far([p[:3] for p in o['points']], [(x, y*479/h, q) for x, y, q, _ in s['points']]) for o, s in zip(a, b))
        bad += worst > 0.01
        print(f'{n:9} against {src}.cad with y x 479/{h}: off by {worst:.4f}')
print('wrong:', bad)
