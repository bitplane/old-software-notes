# our drawings: name -> (points, edge list, view or None, read points?, read edges?)
from math import cos, sin, pi
V = (25,-30,20,5,5,4)
def P(pts, edges, view=V, rp=True, re=True): return (pts, edges, view, rp, re)
def r(v):
    v = round(v, 3)
    return int(v) if v == int(v) else v
sq = [(0,0,0),(10,0,0),(10,0,10),(0,0,10)]
B = {}
# empty and smallest
B['nothing'] = P([], [], rp=False, re=False)
B['empty-data'] = P([], [])
B['point-one'] = P([(5,0,8)], [])
B['points-unread'] = P(sq, [1,2,3,4,1,0], re=False)
B['edges-only'] = P(sq, [1,2,0], rp=False)
B['edge-single'] = P(sq, [1])
# the edge list
B['pen-two-lines'] = P(sq, [1,2,0,3,4,0])
B['pen-lead-zero'] = P(sq, [0,1,2,0,3,4,0])
B['pen-double-zero'] = P(sq, [1,2,0,0,3,4,0])
B['edge-twice'] = P(sq, [1,2,1,0,3,4,0])
B['square-cross'] = P(sq, [1,2,3,4,1,3,0,2,4,0])
B['point-order'] = P([sq[0],sq[2],sq[1],sq[3]], [1,3,2,4,1,0])
B['edge-beyond'] = P(sq, [1,2,9,0])
B['edge-fraction'] = P(sq, [1,2.75,3,0])
B['point-unused'] = P(sq+[(20,0,0)], [1,2,3,4,1,0])
# planes and numbers
B['square-flat'] = P([(0,0,0),(10,0,0),(10,10,0),(0,10,0)], [1,2,3,4,1,0])
B['square-side'] = P([(0,0,0),(0,10,0),(0,10,10),(0,0,10)], [1,2,3,4,1,0])
B['square-negative'] = P([(0,0,0),(-10,0,0),(-10,0,-10),(0,0,-10)], [1,2,3,4,1,0], (25,-30,20,-5,0,-5))
B['square-decimal'] = P([(.5,.25,.125),(10.75,.25,.125),(10.75,.25,7.875),(.5,.25,7.875)], [1,2,3,4,1,0])
def sized(s): return P([(0,0,0),(s,0,0),(s,0,s),(0,0,s)], [1,2,3,4,1,0], tuple(float('%.6g' % (v*s/10)) for v in V))
B['square-million'] = sized(1000000)
B['square-e10'] = P([(0,0,0),(10000000000,0,0),(10000000000,0,10000000000),(0,0,10000000000)], [1,2,3,4,1,0], (0,-99999999,0,0,0,0))
B['square-thou'] = sized(.001)
B['numbers-digits'] = P([(.333333333333,.666666666666,3.14159265358979),(123456789.5,1.0000000001,-2.00000000049),
                         (100.000001,-7.123456789,65536.5)], [1,2,3,0])
B['numbers-limits'] = P([(.01,.009999,0),(999999999,1000000000,-999999999.4),(-.01,-.001,1e-30),(-1e-9,250000,-32768)], [1,2,3,4,0])
# shapes
B['hexagon'] = P([(r(5+5*cos(k*pi/3)),0,r(5+5*sin(k*pi/3))) for k in range(6)], list(range(1,7))+[1,0])
B['circle-24'] = P([(r(5+5*cos(k*pi/12)),0,r(5+5*sin(k*pi/12))) for k in range(24)], list(range(1,25))+[1,0])
B['arc-0-90'] = P([(r(10*cos(k*pi/12)),0,r(10*sin(k*pi/12))) for k in range(7)], list(range(1,8))+[0])
B['arc-across-0'] = P([(r(10*cos(k*pi/12)),0,r(10*sin(k*pi/12))) for k in range(-3,4)], list(range(1,8))+[0])
B['square-hole'] = P(sq+[(3,0,3),(7,0,3),(7,0,7),(3,0,7)], [1,2,3,4,1,0,5,6,7,8,5,0])
B['pyramid'] = P([(0,0,0),(10,0,0),(10,10,0),(0,10,0),(5,5,8)], [1,2,3,4,1,0,1,5,3,0,2,5,4,0])
# a flag beside fixed axes: things done to it
AX = [(0,0,0),(3,0,0),(0,3,0),(0,0,3)]
AE = [1,2,0,1,3,0,1,4,0]
L = [(4,0,4),(8,0,4),(8,0,5),(5,0,5),(5,0,10),(4,0,10)]
LE = [5,6,7,8,9,10,5,0]
def flag(f): return P(AX+[f(*p) for p in L], AE+LE)
B['flag'] = flag(lambda x,y,z:(x,y,z))
B['flag-moved'] = flag(lambda x,y,z:(x+6,y,z))
B['flag-turned'] = flag(lambda x,y,z:(4,y+(x-4),z))
B['flag-mirrored'] = flag(lambda x,y,z:(12-x,y,z))
B['flag-wide'] = flag(lambda x,y,z:(4+2*(x-4),y,z))
# larger ones
def grid():
    p=[]; e=[]
    for k in range(11):
        for a,b in (((k,0,0),(k,10,0)),((0,k,0),(10,k,0))):
            p += [a,b]; e += [len(p)-1,len(p),0]
    return p,e
B['grid-10'] = P(*grid())
B['helix-300'] = P([(r(5+5*cos(k*pi/15)),r(5+5*sin(k*pi/15)),r(k/30)) for k in range(300)], list(range(1,301)))
def scene():
    p=[(0,0,0),(8,0,0),(8,6,0),(0,6,0),(0,0,4),(8,0,4),(8,6,4),(0,6,4),(4,0,7),(4,6,7),(3,0,0),(3,0,2.5),(4.5,0,2.5),(4.5,0,0)]
    e=[1,2,3,4,1,0,5,6,7,8,5,0,1,5,9,6,2,0,4,8,10,7,3,0,9,10,0,11,12,13,14,0]
    def add(pts,chains):
        n=len(p); p.extend(pts)
        for c in chains: e.extend([n+i for i in c]+[0])
    add([(5.5,0,1),(7,0,1),(7,0,2.5),(5.5,0,2.5),(6.25,0,1),(6.25,0,2.5)], [[1,2,3,4,1],[5,6]])   # window
    add([(10,1,0),(13,1,0),(13,4,0),(10,4,0),(11.5,2.5,6)], [[1,2,3,4,1],[1,5,3],[2,5,4]])         # pyramid tree
    add([(r(4+7*cos(k*pi/8)),r(3+7*sin(k*pi/8)),-.5) for k in range(16)], [list(range(1,17))+[1]]) # ring
    return p,e
B['everything'] = P(*scene(), (26,-28,16,6,3,2))
B['flag-resaved'] = B['flag']
