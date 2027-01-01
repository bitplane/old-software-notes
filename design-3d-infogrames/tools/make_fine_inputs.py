#!/usr/bin/python3 -I
"""Write ASC_DESIGN input texts (the schema DESIGN_ASC dumps) and the boot script."""
import sys, pathlib
J = pathlib.Path(sys.argv[1])
PAL = ["0 0 0","15 15 15","2 12 4","15 4 1","3 4 15","0 12 13","6 6 6","15 8 2",
       "10 7 5","3 15 3","1 10 15","15 1 15","1 8 9","0 7 15","4 4 4","15 8 0"]

def ring(n, first=1):
    ids = list(range(first, first+n))
    return [[ids[(i-1) % n], ids[(i+1) % n]] for i in range(n)] if n > 2 else [[ids[1]], [ids[0]]]

def model(pts, faces=(), cons=None, col=None, pat=None, etat=None, objs=None, frame=None, pal=PAL):
    n = len(pts); faces = list(faces)
    cons = cons if cons is not None else [[] for _ in pts]
    col = col or [1]*n; pat = pat or [65535]*n; etat = etat or [0]*len(faces)
    if objs is None:
        fr = frame or [f(p[i] for p in pts) for i in range(3) for f in (min, max)]
        objs = [((1, n, 1, len(faces)), fr)]
    L = ["                    FILE : input", "", "Number of objects :", str(len(objs)-1), "",
         "Number of polygons :", str(len(faces)), "", "Number of points :", str(n), "",
         "OBJECT FILE", "first point   last point   first polygon   last polygon",
         "frame : minx maxx miny maxy minz maxz", ""]
    for k, (rng, fr) in enumerate(objs):
        L += [f"Object number : {k}", " ".join(map(str, rng)), "".join("%f " % v for v in fr), ""]
    L += ["POLYGON FILE", "number of vertices   list of points", "etat", ""]
    for k, (f, e) in enumerate(zip(faces, etat), 1):
        L += [f"polygon : {k}", f"{len(f)}   " + "".join(f"{i} " for i in f), str(e), ""]
    L += ["POINT FILE", "X Y Z", "color   line pattern", "number of connections     connections", ""]
    for k, (p, c, m, a) in enumerate(zip(pts, col, pat, cons), 1):
        L += [f"point : {k}", "".join("%f " % v for v in p), f"{c}  {m}", f"{len(a)}   " + "".join(f"{i} " for i in a), ""]
    L += ["PALETTE"] + list(pal)
    return "\n".join(L) + "\n"

SQ = [(0,0,0),(20,0,0),(20,20,0),(0,20,0)]
F = [[1,2,3,4]]
def sq(**kw):
    a = dict(pts=SQ, faces=F, cons=ring(4)); a.update(kw); return model(**a)
def patpal(i, v):
    p = list(PAL); p[i] = v; return p
def moved(i, xyz):
    p = list(SQ); p[i] = xyz; return p
oneway = ring(4); oneway[1] = [3]
two = SQ + [(40,0,0),(60,0,0),(60,20,0),(40,20,0)]
def hub(n):
    pts = [(0,0,0)] + [(10*(i+1), 10, 0) for i in range(n)]
    return model(pts, cons=[list(range(2, n+2))] + [[1]]*n)
T = {
 "sqbase": sq(),
 "sqcol2": sq(col=[2]*4), "sqcol1pt": sq(col=[2,1,1,1]), "sqcol15": sq(col=[15]*4),
 "sqdashf0": sq(pat=[61680]*4), "sqdashaa": sq(pat=[43690]*4), "sqdash1p": sq(pat=[61680,65535,65535,65535]),
 "sqdash1": sq(pat=[1]*4), "sqdash0": sq(pat=[0]*4),
 "sqetat1": sq(etat=[1]), "sqetat2": sq(etat=[2]), "sqetat3": sq(etat=[3]),
 "sqpalred": sq(pal=patpal(1, "15 0 0")),
 "sqnoface": sq(faces=[]), "sqnolink": sq(cons=None), "sqoneway": sq(cons=oneway),
 "sqclose": sq(faces=[[1,2,3,4,1]]), "sqrev": sq(faces=[[4,3,2,1]]),
 "sqhalf": sq(pts=moved(2, (20.5,20,0))), "sqz5": sq(pts=moved(2, (20,20,5))),
 "sqframe": sq(frame=[-5,25,-5,25,-5,5]),
 "sqrange0": sq(objs=[((0,4,0,1), [0,20,0,20,0,0])]),
 "sq2face": sq(faces=[[1,2,3],[1,3,4]]),
 "one2obj": model(two, faces=[[1,2,3,4],[5,6,7,8]], cons=ring(4)+ring(4,5),
                  objs=[((1,4,1,1),[0,20,0,20,0,0]), ((5,8,2,2),[40,60,0,20,0,0])]),
 "two1obj": model(two, faces=[[1,2,3,4],[5,6,7,8]], cons=ring(4)+ring(4,5)),
 "line": model([(0,0,0),(20,0,0)], cons=ring(2)),
 "point": model([(0,0,0)]),
 "hexagon": model([(20,0,0),(10,17,0),(-10,17,0),(-20,0,0),(-10,-17,0),(10,-17,0)], faces=[[1,2,3,4,5,6]], cons=ring(6)),
 "numbers": model([(1,-1,0.5),(0.25,0.125,0.1),(100,-100,1000),(10000,-10000,65536),(3.141593,-2.718282,0.001),(1000000,0,-1000000)]),
 # values past the expected range, to find the width of a field
 "xcol259": sq(col=[259]*4), "xetat258": sq(etat=[258]), "xpal255": sq(pal=patpal(1, "255 16 4660")),
 "hub10": hub(10), "hub11": hub(11),
}
R = J/"amiga/results"
boot = ["stack 40000", "cd Results:"]
for n, t in T.items():
    (R/"in"/f"{n}.txt").write_text(t, newline="\n")
    boot += [f"echo {n} >>log.txt", f"df0:c/ASC_DESIGN >>log.txt in/{n}.txt {n}", f"df0:c/DESIGN_ASC >>log.txt {n} {n}.asc"]
boot += ["echo DONE >>log.txt", "echo DONE"]
(J/"amiga/sys/s/startup-sequence").write_text("\n".join(boot) + "\n")
print(len(T))
