# curves.py FCW DXF - compare the smooth paths of a FastCAD drawing with the points of the DXF the program made from it
import struct, sys
def spl(t, u, P, closed):            # point of a smooth path at parameter u, one unit to a span
    n = len(P); i = int(u); f = u - i
    if not closed and i >= n-1: i, f = n-2, u-(n-2)
    def g(j):
        if closed: return P[j % n]
        if j < 0: return tuple(2*a-b for a, b in zip(P[0], P[1]))
        if j >= n: return tuple(2*a-b for a, b in zip(P[-1], P[-2]))
        return P[j]
    a, b, c, d = (g(i+k) for k in (-1, 0, 1, 2))
    if t == 1: w = ((1-f)**3/6, (3*f**3-6*f*f+4)/6, (-3*f**3+3*f*f+3*f+1)/6, f**3/6)
    else: w = ((-f**3+2*f*f-f)/2, (3*f**3-5*f*f+2)/2, (-3*f**3+4*f*f+f)/2, (f**3-f*f)/2)
    return tuple(sum(q*p[k] for q, p in zip(w, (a, b, c, d))) for k in (0, 1))
def bez(u, P): f = u; w = ((1-f)**3, 3*f*(1-f)**2, 3*f*f*(1-f), f**3); return tuple(sum(q*p[k] for q, p in zip(w, P)) for k in (0, 1))
b = open(sys.argv[1], 'rb').read(); o = 128; paths = []
while o + 4 < len(b):
    n = struct.unpack_from('<I', b, o)[0]
    if n < 5: break
    if b[o+4] == 3:
        t, st, s, e, c, f = struct.unpack_from('<BBffHB', b, o+24); P = [struct.unpack_from('<ff', b, o+38+8*k) for k in range(c)]
        if t: paths.append((t, st, s, e, P, f >> 7))
    o += n
L = [l.strip() for l in open(sys.argv[2])]; V = []; k = L.index('ENTITIES') - 1 + 2; cur = None
while k < len(L)-1:
    c, v = L[k], L[k+1]
    if c == '0':
        if v == 'POLYLINE': V.append([])
        cur = {} if v == 'VERTEX' and V else None
        if cur is not None: V[-1].append(cur)
    elif cur is not None: cur[c] = v
    k += 2
for (t, st, s, e, P, cl), D in zip(paths, V):
    D = [(float(d['10']), float(d['20'])) for d in D if d.get('70') != '16']; w = 0
    for q in D:                      # distance from every DXF point to a fine sampling of our curve
        S = [spl(t, s+(e-s)*k/4000, P, cl) if t < 3 else bez(s+(e-s)*k/4000, P) for k in range(4001)]
        w = max(w, min(((q[0]-r[0])**2+(q[1]-r[1])**2)**.5 for r in S))
    print(f'type {t} closed {cl} from {s:.5g} to {e:.5g}, {len(P)} points: {len(D)} DXF points, furthest {w:.5f} from our curve; ends', D[0], D[-1], 'ours', [tuple(round(v, 4) for v in (spl(t, x, P, cl) if t < 3 else bez(x, P))) for x in (s, e)])
