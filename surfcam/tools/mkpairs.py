# mkpairs.py OUTDIR - our own small IGES files, each differing from line-base in one thing or holding one kind of entity
import sys, math, os
from mkiges import I as Base, flat, nurb, plane

class I(Base):
    def add(s, t, par, form=0, level=0, color=0, matrix=0, status='00000000', font=0, weight=0):
        s.e.append((t, par, form, level, color, matrix, status, font, weight)); return 2*len(s.e)-1
    def save(s, fn):
        H = lambda x: '%dH%s' % (len(x), x)
        def num(v):
            if isinstance(v, int): return str(v)
            if isinstance(v, str): return v
            r = repr(float(v)); return r.replace('e', 'D') if 'e' in r else r
        g = [H(','), H(';'), H(s.name), H(s.name+'.IGS'), H('OWN'), H('1.0'), 32, 38, 6, 308, 15, H(s.name), 1.0, 1 if s.unit == 'IN' else 2, H(s.unit), 8, 0.08, H('961201.120000'), 0.00001, 2000000.0, H('NONE'), H('NONE'), 6, 0]
        def wrap(toks, w):
            L = []; c = ''
            for i, t in enumerate(toks):
                t = num(t) + (';' if i == len(toks)-1 else ',')
                if len(c)+len(t) > w: L.append(c); c = ''
                c += t
            return L+[c]
        G = wrap(g, 72); D = []; P = []
        for n, (t, par, form, lev, col, mat, st, font, wt) in enumerate(s.e):
            pl = wrap([t]+par, 64); p0 = len(P)+1
            for l in pl: P.append(l.ljust(64) + '%8d' % (2*n+1))
            D.append('%8d%8d%8d%8d%8d%8d%8d%8d%8s' % (t, p0, 0, font, lev, 0, mat, 0, st))
            D.append('%8d%8d%8d%8d%8d%8s%8s%8s%8d' % (t, wt, col, len(pl), form, '', '', '', 0))
        with open(fn, 'w', newline='') as f:
            for c, L in (('S', ['Test part'.ljust(72)]), ('G', G), ('D', D), ('P', P)):
                for i, l in enumerate(L): f.write(l.ljust(72) + c + '%7d' % (i+1) + '\r\n')
            f.write(('S%7dG%7dD%7dP%7d' % (1, len(G), len(D), len(P))).ljust(72) + 'T%7d' % 1 + '\r\n')

H = lambda x: '%dH%s' % (len(x), x)
def line(g, a, b, **k):
    k.setdefault('level', 1); return g.add(110, flat([a, b]), **k)
SUB = '00010000'
def note(g, x, y, text, h=0.25, ang=0.0, **k):
    k.setdefault('level', 1)
    return g.add(212, [1, len(text), len(text)*h*0.8, h, 1, math.pi/2, float(ang), 0, 0, float(x), float(y), 0., H(text)], **k)
def leader(g, tip, tail, **k):
    k.setdefault('level', 1)
    return g.add(214, [1, 0.18, 0.06, 0., float(tip[0]), float(tip[1]), float(tail[0]), float(tail[1])], form=2, **k)
def dim(g):  # 3.0000 above a line from 1,1 to 4,1
    line(g, (1, 1, 0), (4, 1, 0))
    n = note(g, 2.1, 2.07, '3.0000', status='00010100')
    l1 = leader(g, (1, 2), (2.0, 2), status='00010100'); l2 = leader(g, (4, 2), (3.0, 2), status='00010100')
    w = [g.add(106, [1, 3, 0., x, 1., x, 1.1, x, 2.15], form=40, level=1, status='00010100') for x in (1., 4.)]
    g.add(216, [n, l1, l2, w[0], w[1]], level=1, status='00000100')

def files():
    F = {}
    def f(name, unit='IN'):
        def dec(fn): F[name] = (unit, fn); return fn
        return dec
    base = ((1, 1, 0), (4, 1, 0))
    for name, ab, k in (('line-base', base, {}),
        ('line-red', base, {'color': 2}), ('line-blue', base, {'color': 4}),
        ('line-layer5', base, {'level': 5}), ('line-dashed', base, {'font': 2}),
        ('line-wide', base, {'weight': 8}), ('line-blanked', base, {'status': '01000000'}),
        ('line-end-moved', ((1, 1, 0), (4, 2, 0)), {}), ('line-z', ((1, 1, 0), (4, 1, 2.5)), {}),
        ('line-reversed', ((4, 1, 0), (1, 1, 0)), {}),
        ('line-negative', ((-1, -1, -1), (-4, -1, -1)), {}),
        ('line-huge', ((0, 0, 0), (1000000, 250000, 0)), {}),
        ('line-tiny', ((0, 0, 0), (0.000125, 0.0000625, 0)), {})):
        f(name)(lambda g, ab=ab, k=k: line(g, *ab, **k))
    f('line-mm', 'MM')(lambda g: line(g, *base))
    f('empty')(lambda g: None)
    f('point')(lambda g: g.add(116, [1., 2., 3., 0], level=1))
    f('circle')(lambda g: g.add(100, [0., 3., 3., 4., 3., 4., 3.], level=1))
    f('arc-0-90')(lambda g: g.add(100, [0., 3., 3., 5., 3., 3., 5.], level=1))
    f('arc-270-90')(lambda g: g.add(100, [0., 3., 3., 3., 1., 3., 5.], level=1))
    @f('ellipse')
    def _(g):  # 4 wide, 2 high, centre 3,2
        m = g.add(124, [1., 0., 0., 3., 0., 1., 0., 2., 0., 0., 1., 0.], status=SUB)
        g.add(104, [0.25, 0., 1., 0., 0., -1., 0., 2., 0., 2., 0.], form=1, level=1, matrix=m)
    f('polyline-open')(lambda g: g.add(106, [2, 4, 1., 1., 0., 3., 1., 0., 3., 2., 0., 5., 4., 1.], form=12, level=1))
    f('polyline-closed')(lambda g: g.add(106, [2, 4, 1., 1., 0., 4., 1., 0., 2.5, 3., 0., 1., 1., 0.], form=12, level=1))
    @f('composite')
    def _(g):  # line, quarter circle, line
        a = line(g, (1, 1, 0), (3, 1, 0), status=SUB)
        b = g.add(100, [0., 3., 2., 3., 1., 4., 2.], level=1, status=SUB)
        c = line(g, (4, 2, 0), (4, 4, 0), status=SUB)
        g.add(102, [3, a, b, c], level=1)
    f('nurbs-cubic')(lambda g: g.add(126, nurb(3, [0, 0, 0, 0, 1, 1, 1, 1], [(1, 1, 0), (2, 3, 0), (4, 3, 0), (5, 1, 0)], [1]*4), level=1))
    f('nurbs-weight')(lambda g: g.add(126, nurb(3, [0, 0, 0, 0, 1, 1, 1, 1], [(1, 1, 0), (2, 3, 0), (4, 3, 0), (5, 1, 0)], [1, 3, 1, 1]), level=1))
    f('surf-flat')(lambda g: g.add(128, plane(1., 1., 4., 3.), level=1))
    f('surf-flat-red')(lambda g: g.add(128, plane(1., 1., 4., 3.), level=1, color=2))
    f('text')(lambda g: note(g, 1, 2, 'SURFCAM TEST 123'))
    f('text-big')(lambda g: note(g, 1, 2, 'SURFCAM TEST 123', h=0.5))
    f('dim-linear')(dim)
    f('leader')(lambda g: leader(g, (1, 1), (3, 2)))
    @f('group')
    def _(g):
        a = line(g, (1, 1, 0), (4, 1, 0), status='00000000'); b = g.add(100, [0., 3., 3., 4., 3., 4., 3.], level=1)
        g.add(402, [2, a, b], form=1)
    @f('subfigure')
    def _(g):  # a definition of one line from 0,0 to 1,0, placed at 2,2 and at 2,4 (twice the size)
        a = line(g, (0, 0, 0), (1, 0, 0), status=SUB)
        d = g.add(308, [0, H('TICK'), 1, a], status='00000200')
        g.add(408, [d, 2., 2., 0., 1.], level=1); g.add(408, [d, 2., 4., 0., 2.], level=1)
    @f('matrix')
    def _(g):  # the base line turned 90 degrees about z and moved by 6,0,0
        m = g.add(124, [0., -1., 0., 6., 1., 0., 0., 0., 0., 0., 1., 0.], status=SUB); line(g, *base, matrix=m)
    @f('colour-def')
    def _(g):
        c = g.add(314, [100., 50., 0., H('ORANGE')], status='00000200'); line(g, *base, color=-c)
    @f('many')
    def _(g):  # 20 x 15 points = 300, spacing 0.4 x 0.35, layer 1
        for j in range(15):
            for i in range(20): g.add(116, [i*0.4, j*0.35, 0., 0], level=1)
    return F

if __name__ == '__main__':
    o = sys.argv[1]
    for name, (unit, fn) in files().items():
        g = I(unit, name.upper().replace('-', '_')); fn(g); g.save(os.path.join(o, name + '.igs'))
    print(' '.join(files()))
