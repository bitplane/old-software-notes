#!/usr/bin/env python3
"""epscheck.py DRAWING EPS [DRAWING EPS ...] - how many strokes of the program's EPS are also in our reader's picture, and the other way round.
Texts are not compared. A stroke counts when both ends and its middle are within TOL mm (0.03) of a stroke of the other picture."""
import math, re, sys, collections, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cycas
def eps(f):
    t = open(f, encoding='latin-1').read().split('newpath', 1)[1].split('showpage')[0].split(); st = []; out = []; p = None
    for w in t:
        try: st.append(float(w)); continue
        except ValueError: pass
        if w == 'm': p = tuple(st[-2:])
        elif w == 'l': q = tuple(st[-2:]); out.append((p, q)); p = q
        elif w == 'c':
            v = [*p, *st[-6:]]; k = lambda t, i: (1 - t) ** 3 * v[i] + 3 * t * (1 - t) ** 2 * v[2 + i] + 3 * t * t * (1 - t) * v[4 + i] + t ** 3 * v[6 + i]
            q = [(k(t / 40, 0), k(t / 40, 1)) for t in range(41)]; out += list(zip(q, q[1:])); p = q[-1]
        elif w == 'a':
            x, y, r, a0, a1 = st[-5:]; a1 += 360 * (a1 < a0); q = [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / 90)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / 90))) for i in range(91)]; out += list(zip(q, q[1:])); p = q[-1]
        st = []
    return [tuple((x * 25.4 / 72, y * 25.4 / 72) for x, y in s) for s in out]
def ours(f):
    n = []; plan = cycas.Plan()
    for o, tag, e in cycas.read(open(f, 'rb').read(), n): plan.element(tag, e)
    out = []
    for s in plan.out:
        for d in re.findall(r'<path d="([^"]*)"', s):
            for sub in d.split('M')[1:]:
                if 'C' in sub:
                    v = [float(x) for x in sub.replace('C', ' ').split()]; k = lambda t, i: (1 - t) ** 3 * v[i] + 3 * t * (1 - t) ** 2 * v[2 + i] + 3 * t * t * (1 - t) * v[4 + i] + t ** 3 * v[6 + i]
                    q = [(k(t / 40, 0), -k(t / 40, 1)) for t in range(41)]; out += list(zip(q, q[1:])); continue
                q = [tuple(map(float, x.split())) for x in sub.replace('Z', '').split('L')]
                if 'Z' in sub: q.append(q[0])
                out += [((a[0], -a[1]), (b[0], -b[1])) for a, b in zip(q, q[1:])]
    return out
def near(p, many, tol):
    for a, b in many:
        L = math.dist(a, b); t = max(0, min(1, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / L / L)) if L else 0
        if math.dist(p, (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))) < tol: return True
    return False
def on(s, many, tol=float(os.environ.get('TOL', '.03'))):   # both ends and the middle lie on strokes of the other picture
    return all(near(p, many, tol) for p in (s[0], s[1], [(s[0][i] + s[1][i]) / 2 for i in (0, 1)]))
for d, f in zip(sys.argv[1::2], sys.argv[2::2]):
    A, B = eps(f), ours(d)
    if not A or not B: print(f'{os.path.basename(d):28} nothing to compare'); continue
    vote = collections.Counter()
    for s in A[:400]:
        for t in B[:400]:
            for t in (t, t[::-1]):
                dx, dy = t[0][0] - s[0][0], t[0][1] - s[0][1]
                if abs(t[1][0] - s[1][0] - dx) < .02 and abs(t[1][1] - s[1][1] - dy) < .02 and math.dist(*s) > .5: vote[round(dx, 1), round(dy, 1)] += 1; best = (dx, dy); vote.setdefault('x', 0)
    vote.pop('x', None)
    lo = lambda q: [min(p[i] for s in q for p in s) for i in (0, 1)]
    if len(vote) == 0 or vote.most_common(1)[0][1] < 3 < len(A):   # mostly curves: lay the lower left corners on each other
        (ax, ay), (bx, by) = lo(A), lo(B); ox, oy = bx - ax, by - ay; c = [(ox, oy)]
    else: (ox, oy), c = vote.most_common(1)[0][0], None
    c = c or [(t[0][0] - s[0][0], t[0][1] - s[0][1]) for s in A[:400] for t in B[:400] for t in (t, t[::-1]) if abs(t[0][0] - s[0][0] - ox) < .11 and abs(t[0][1] - s[0][1] - oy) < .11 and abs(t[1][0] - s[1][0] - ox) < .11 and abs(t[1][1] - s[1][1] - oy) < .11]
    ox, oy = (sorted(v)[len(v) // 2] for v in zip(*c)); A = [tuple((x + ox, y + oy) for x, y in s) for s in A]
    a, b = sum(on(s, B) for s in A), sum(on(s, A) for s in B); print(f'{os.path.basename(d):28} theirs {a}/{len(A)}  ours {b}/{len(B)}')
