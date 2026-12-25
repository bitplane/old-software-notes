#!/usr/bin/python3 -I
"""geo.py - the orchard as numbers, in feet from the southwest corner of the fence. Everything else reads its places from here."""
import math
W0, W1, H = 96, 114, 72
DX, DY, M = 18, 24, 12                      # tree to tree in a row, row to row, fence to tree
XS = [M + DX*i for i in range(6)]; YS = [M + DY*j for j in range(3)]
CROWN = 7.0
LOST = [(12, 60), (30, 60), (12, 36)]       # too close to the creek
G, R, W = 'Golden', 'Red', 'Winesap'
KIND = {(12,12):G, (30,12):R, (48,12):G, (66,12):W, (84,12):R,
        (30,36):W, (48,36):G, (66,36):R, (84,36):G,
        (48,60):R, (66,60):W, (84,60):G,
        (102,12):G, (102,36):W, (102,60):R}
COL = {G: 135, R: 170, W: 218}
BANK = [(45,79), (35,72), (24,66), (23,55), (13,51), (8,44), (-10,42)]   # upper bank, typed points of the spline
CREEK = 5
def ring(n, a, b, turn=0, cx=0, cy=0):
    """a leafy outline: 2n points, a and b feet from the middle in turn"""
    return [(round(cx + (a if i % 2 else b)*math.cos(math.radians(turn + 180*i/n)), 1), round(cy + (a if i % 2 else b)*math.sin(math.radians(turn + 180*i/n)), 1)) for i in range(2*n)]
LEAF = ring(9, 7.9, 5.6)
APPLES = [(4.3,.8), (2.2,4.1), (-1.9,4.2), (-4.4,.6), (-2.6,-3.4), (1.7,-4.1), (0,.3)]
def spline(P, n=24):
    """the program's smooth curve: a uniform cubic B-spline, first and last point mirrored"""
    Q = [(2*P[0][0]-P[1][0], 2*P[0][1]-P[1][1])] + P + [(2*P[-1][0]-P[-2][0], 2*P[-1][1]-P[-2][1])]; r = []
    for i in range(len(P)-1):
        a, b, c, d = Q[i:i+4]
        for k in range(n + (i == len(P)-2)):
            f = k/n; w = ((1-f)**3, 3*f**3-6*f*f+4, -3*f**3+3*f*f+3*f+1, f**3)
            r.append(tuple(sum(w[j]*(a,b,c,d)[j][m] for j in range(4))/6 for m in (0, 1)))
    return r
def closed(P, n=8):
    r = []; N = len(P)
    for i in range(N):
        a, b, c, d = (P[(i+j) % N] for j in (-1, 0, 1, 2))
        for k in range(n):
            f = k/n; w = ((1-f)**3, 3*f**3-6*f*f+4, -3*f**3+3*f*f+3*f+1, f**3); r.append(tuple(sum(w[j]*(a,b,c,d)[j][m] for j in range(4))/6 for m in (0, 1)))
    return r
def offset(L, d):
    r = []
    for i, p in enumerate(L):
        a, b = L[max(0, i-1)], L[min(len(L)-1, i+1)]; t = math.hypot(b[0]-a[0], b[1]-a[1]); r.append((p[0]-(b[1]-a[1])/t*d, p[1]+(b[0]-a[0])/t*d))
    return r
if __name__ == '__main__':
    A = spline(BANK); B = offset(A, CREEK); water = [p for p in A + B if 0 <= p[0] <= W1 and 0 <= p[1] <= H]
    r = max(math.hypot(*p) for p in closed(LEAF)); print('crown reaches', round(r, 2), 'ft from the trunk')
    print('width', W0, '=', M, '+', 4, 'x', DX, '+', M, '|', W1, '=', M, '+', 5, 'x', DX, '+', M, '| depth', H, '=', M, '+ 2 x', DY, '+', M)
    for L, name in ((A, 'upper bank'), (B, 'lower bank')):
        print(name, 'at the fence:', [tuple(round(v, 1) for v in p) for p, q in zip(L, L[1:]) if (p[1]-H)*(q[1]-H) < 0 or p[0]*q[0] < 0])
    for x in XS:
        for y in YS:
            d = min(math.hypot(x-a, y-b) for a, b in water)
            if d < 25: print((x, y), 'to the water', round(d, 1), 'LOST' if (x, y) in LOST else 'kept', '' if (d < 12) == ((x, y) in LOST) else '<<<<')
    from collections import Counter
    print('first', Counter(k for (x, y), k in KIND.items() if x < W0), 'all', Counter(KIND.values()), len(KIND))
    for lim, T in ((W0, 'before'), (W1, 'after')):
        for (x, y), k in KIND.items():
            if x > lim: continue
            near = sorted({KIND[q] for q in KIND if q != (x, y) and q[0] < lim and math.hypot(q[0]-x, q[1]-y) < 31}); beside = sorted({KIND[q] for q in KIND if q != (x, y) and q[0] < lim and math.hypot(q[0]-x, q[1]-y) < 25})
            need = {G: [R], R: [G], W: [G, R]}[k]
            print(T, (x, y), k, 'beside:', beside, '' if all(n in beside for n in need) else ('diagonal ok' if all(n in near for n in need) else '<<<<'))
