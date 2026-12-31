#!/usr/bin/env python3
"""check.py DIR : read every NAME.pattern in DIR with knit_read and compare it with what the program's BASIC listing
gives for the numbers and key presses in spec.py (the model below follows the listing line by line)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec import D
from knit_read import read
T = math.trunc

def generated(d):
    sts, rows, style = d['sts'], d['rows'], d['style']
    ke, vd = sts*4, rows*4; be = 10+ke
    je = T(d['chest']); he, ga, zd, le = d['rib'], d['arm'], d['neck'], d['wrist']
    ye = math.floor(je+je*.05265)/2*ke
    xe = T(math.floor(je+je*.05265)/2*sts)
    te = T(xe/math.pi + xe/je)          # xe%, te%, c%, ca%, re% are integer variables in the listing
    neck_x = be+math.floor((((xe-te)/2)/sts)*ke)
    m = be+T(ye)//2 if ye == int(ye) else be+math.floor(ye/2)
    Y = lambda v: T(20+v*vd)
    p = [(m, 20), (be, 20), (be, Y(he)), (be, Y(ga))]
    se = (je/57)*ke
    if style == 0:
        back = p+[(T(be+se), Y(ga)), (neck_x, Y(zd)), (m, Y(zd))]; top = 5
    elif style == 1:
        c = T((zd*vd+20)/30)
        back = p+[(be, Y(zd)-c), (neck_x, Y(zd)), (m, Y(zd))]; top = 5
    else:
        c = T((zd*vd)/74.75)
        q = p+[(T(be+se), Y(ga))]
        for dy in (c, c*2, c*4): q.append((T(q[-1][0]+se), q[-1][1]+dy))
        back = q+[(q[7][0], Y(zd)-c), (neck_x, Y(zd)), (m, Y(zd))]; top = 9
    k = d['keys']
    dip = Y(zd) - 4*k.count('/') + 4*k.count(':')
    front = back[:-1] + [(neck_x+8, Y(zd)), (m, dip)]
    re = T((xe/math.pi)+(sts*2.7))*4
    cc = 0
    ye2 = ye*.75 if style == 0 else ((zd-ga)-c/vd)*2*ke
    xe2 = T(xe*.75)
    t = T(be+(ye2/2)-(re/2)); m2 = T(be+(ye2/2))
    we = le-(zd-ga)
    sl = [(m2, 20), (t, 20), (t, Y(he))]
    if style == 0:
        ca = T((je*sts)/24)
        sl += [(be, Y(we)), (T(be+se), Y(we)), (be+math.floor((((xe2-ca)/2)/sts)*ke), Y(le)), (m2, Y(le))]; stop = 5
    elif style == 1:
        sl += [(be, Y(we)), (m2, Y(we))]; stop = 4
    else:
        ca = T((je*sts)/24)
        ve = ((back[10][0]-back[9][0])/ke)*vd
        q = sl+[(be, Y(we)), (T(be+se), Y(we))]
        for dy in (c, c*2, c*4): q.append((T(q[-1][0]+se), q[-1][1]+dy))
        n = be+math.floor((((xe2-ca)/2)/sts)*ke)
        y8 = T(Y(le)-ve-c*2); y9 = T(y8+c*1.5); y10 = T(y9+c*.5)
        sl = q+[(T(n-se), y8), (T(n+se), y9), (m2, y10)]; stop = 10
    out = [(back, -1, top), (front, -1, top), (sl, -1, stop)]
    return out

def ge(X, Y, n, t, ops):
    """PROCge: n = number of points (D%), t = T%"""
    seq = []
    for o in ops:
        if o in ('view', 'shot'): continue
        if o in ('nx', 'ins', 'del'): seq.append(o)
        else: seq += ['LRUd'[i] for tok in o.split() for i in ['LRUd'.index(tok[0])] for _ in range(int(tok[1:]))]
    seq.append('ret')
    E = 1
    while seq:
        a, b = X[E]-12, Y[E]+14
        while True:
            k = seq.pop(0)
            if k == 'L' and a > 14: a -= 4
            elif k == 'R' and a < 744: a += 4
            elif k == 'd' and b > 34: b -= 4
            elif k == 'U': b += 4
            elif k == 'ins':
                for i in range(n+1, E, -1): X[i], Y[i] = X[i-1], Y[i-1]
                n += 1; t += E < t
            elif k == 'del':
                for i in range(E, n+1): X[i], Y[i] = X[i+1], Y[i+1]
                n -= 1; t -= E < t
            if k in ('ret', 'nx') or E == n: break
        X[E], Y[E] = a+12, b-14
        if k == 'nx': E += 1
        if k == 'ret' or E == n: break
    return n, t

def piece(p, centre):
    X, Y = [0]*40, [0]*40; X[0], Y[0] = centre, 20; n = 1
    def point(m):
        nonlocal n
        x, y = X[n-1], Y[n-1]
        for tok in m.split():
            v = int(tok[1:])*4; x += {'L': -v, 'R': v}.get(tok[0], 0); y += {'U': v, 'd': -v}.get(tok[0], 0)
        X[n], Y[n] = x, y; n += 1
    for m in [p['base'], p['rib']]+p['side']+p['arm']: point(m)
    t = n-1
    for m in p['top']: point(m)
    for ops in p.get('edit', []): n, t = ge(X, Y, n, t, ops)
    if not p.get('mirror', True):
        for m in p['more']: point(m)
    return X, Y, n, t, -1 if p.get('mirror', True) else 0

def free(d):
    sts, rows = d['sts'], d['rows']; ke = sts*4; step = 1 if d['unit'] == 'i' else 10
    j = 0
    while j <= 714/ke: j += step
    centre = 10+(j//2)*ke
    X, Y, n, t, mir = piece(d['back'], centre)
    pts = lambda: [(X[i], Y[i]) for i in range(n)]
    back = (pts(), mir, t)
    for i in range(n): X[i] = centre+(centre-X[i])
    X[n], Y[n] = X[n-1], Y[n-1]; X[n-1] = X[n-2]-8; t += 1; n += 1
    for ops in d['front']: n, t = ge(X, Y, n, t, ops)
    front = (pts(), mir, t)
    X, Y, n, t, mir = piece(d['sleeve'], centre)
    return [back, front, (pts(), mir, t)]

if __name__ == '__main__':
    bad = 0; done = 0
    for name, d in D.items():
        f = os.path.join(sys.argv[1], name+'.pattern')
        if not os.path.exists(f): continue
        if d.get('abandon'):
            b = open(f, 'rb').read(); print(name, len(b), 'bytes, %d of them zero' % b.count(0)); continue
        done += 1
        try: pat = read(f)
        except ValueError as e: bad += 1; print(name, 'unreadable', e, os.path.getsize(f)); continue
        want = free(d) if d['style'] == 3 else generated(d)
        step = (1 if d['unit'] == 'i' else 10 if d['style'] == 3 else 5)
        errs = []
        if (pat['grid_step'], pat['stitches_per_unit'], pat['rows_per_unit']) != (step, d['sts'], d['rows']):
            errs.append('header %s' % [pat['grid_step'], pat['stitches_per_unit'], pat['rows_per_unit']])
        for pc, (pts, mir, top) in zip(pat['pieces'], want):
            got = [(int(x), int(y)) for x, y in pc['points']]
            if got != pts or pc['mirror'] != (mir != 0) or pc['top_index'] != top:
                errs.append('%s got %s top %s mir %s\n      want %s top %s' % (pc['name'], got, pc['top_index'], pc['mirror'], pts, top))
        if len(pat['pieces']) != 3: errs.append('%d pieces' % len(pat['pieces']))
        if errs: bad += 1; print(name, *errs, sep='\n   ')
    print(done, 'compared,', bad, 'differ')
