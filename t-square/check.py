#!/usr/bin/env python3
"""check.py DIR - compares the reader's answers for the drawings in DIR (NAME.drw) with the numbers that were typed."""
import sys, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('tsqread', os.path.join(here, 'tsqread.py')); t = importlib.util.module_from_spec(s); s.loader.exec_module(t)
A, B = [50, 50], [150, 100]
def L(a=A, b=B, **k): return dict(kind='line', **{'from': list(a), 'to': list(b)}, **dict(dict(pen=1, linetype=1, level=1), **k))
def C(c, r, **k): return dict(kind='circle', centre=list(c), radius=r, **k)
def SQ(**k): P = [(50, 50), (110, 50), (110, 110), (50, 110)]; return [L(P[i], P[(i+1) % 4], **k) for i in range(4)]
def HA(wd=3, a=45, **k): return SQ(mark=52) + [dict(kind='hatch', spacing=wd, angle=a, **dict(dict(pen=2, linetype=1, level=4), **k))]
def T(text='Test', at=(50, 50), h=8, w=4, **k): return dict(kind='text', text=text, height=h, width=w, **dict(dict(angle=0, slant=0, font=1, level=5), **k)), list(at)
def txt(*a, **k): d, at = T(*a, **k); d['base0'] = at; return d
def DIM(a=(50, 80), b=(150, 80), fig='100.00', arrow=1, h=5, ext=None):
    ext = ext or [((150, 55), (150, 85)), ((50, 55), (50, 85))]
    return [L(p, q, level=6, pen=3, mark=2) for p, q in ext] + [dict(kind='dimension', arrow=arrow, line=[*a, *b], fig=fig, figh=h, level=6, pen=3)]
def SY(sx=1, sy=1, turn=0, name='GATE', **k): return [dict(kind='symbol', at=[100, 100], scale=[sx, sy], turn=turn, name=name, level=2, **k)]
X = [L(), L((50, 100), (150, 50))]
E = {
 'base-line': [L()], 'line-pen2': [L(pen=2)], 'line-type3': [L(linetype=3)], 'line-level7': [L(level=7)], 'line-reversed': [L(B, A)],
 'line-shifted': [L((60, 60), (160, 110))], 'line-erased': [], 'two-lines': X, 'two-lines-swapped': X[::-1], 'two-lines-one-erased': X[1:],
 'node-cross': X + [dict(kind='node', at=[100, 75], level=15)], 'line-decimals': [L((50.125, 50.375), (150.625, 100.875))], 'line-negative': [L(A, (-50, -30))],
 'line-far': [L(A, (1100, 800))], 'line-scale-1000': [L()], 'line-scale-0.1': [L()], 'line-origin-moved': [L()], 'sheet-a0': [L()], 'sheet-a4': [L()],
 'levels-both-on': [L(), L((50, 120), (150, 120), level=2)], 'levels-one-off': [L(), L((50, 120), (150, 120), level=2)],
 'square': SQ(), 'circle': [C((100, 100), 40)], 'circle-radius45': [C((100, 100), 45)],
 'part-circle-over-0': [dict(kind='part circle', centre=[100, 100], radius=40, from_deg=300, to_deg=60)],
 'arc-upper': [dict(kind='arc', centre=[100, 100], radius=40, from_deg=0, to_deg=180)],
 'arc-lower': [dict(kind='arc', centre=[100, 100], radius=40, from_deg=180, to_deg=0)],
 'text-base': [txt()], 'text-height16': [txt(h=16)], 'text-width8': [txt(w=8)], 'text-angle90': [txt(angle=90)], 'text-slant15': [txt(slant=15)],
 'text-font2': [txt(font=2)], 'text-font3': [txt(font=3)], 'text-accents': [txt('é è ê ë à ç ü ö ä ñ Ä Ö Ü É £ ° ± µ ½ ¼ ²', (50, 150))],
 'text-long': [txt('0123456789'*12, (20, 50), h=5, w=3)], 'text-empty': [],
 'dim-level': DIM(), 'dim-upright': DIM((80, 50), (80, 130), '80.00', ext=[((55, 130), (85, 130)), ((55, 50), (85, 50))]), 'dim-slant': None, 'dim-reversed': DIM((150, 80), (50, 80), ext=[((50, 55), (50, 85)), ((150, 55), (150, 85))]),
 'dim-arrow3': DIM(arrow=3), 'dim-decimals0': DIM(fig='100'), 'dim-text10': DIM(h=10),
 'hatch': HA(), 'hatch-spacing6': HA(wd=6), 'hatch-angle135': HA(a=135), 'hatch-pen5': HA(pen=5), 'hatch-type3': HA(linetype=3), 'hatch-erased': SQ(mark=52),
 'symbol': SY(), 'symbol-turned90': SY(turn=90), 'symbol-scale2x1': SY(sx=2), 'symbol-mirrored': SY(sx=-1, turn=360), 'symbol-own-line': SY(name='ONE'),
}
for n, gap in (('text-three-lines', 12), ('text-three-lines-feed20', 20)):
    E[n] = [txt(w_, (50, 150 - gap*k)) for k, w_ in enumerate(('First line', 'Second line', 'Third line'))]
E['dim-slant'] = DIM((32, 74), (112, 134), ext=[((127, 114), (109, 138)), ((47, 54), (29, 78))])
def NOTE(*end): return [L((50, 50), (90, 90)), L((90, 90), end)]
head = dict(kind='arrowhead', at=[50, 50], angle=45, level=3, pen=2)
E['label'] = NOTE(110, 90) + [head, txt('Label', (91, 91))]
E['balloon'] = NOTE(95, 90) + [C((101, 90), 6), head, txt('7', (99, 86))]
E['parallel'] = [L(), L((147.7639, 104.4721), (47.7639, 54.4721), mark=52), L((152.2361, 95.5279), (52.2361, 45.5279), mark=52)]
def same(a, b):
    if isinstance(a, (int, float)): return abs(a - b) < 0.002 or (isinstance(b, float) and abs(abs(a - b) - 360) < 0.002 and a == 0)
    if isinstance(a, list): return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    return a == b
def check(name, objs):
    bad = []
    for e, o in zip(E[name], objs):
        o = dict(o)
        if 'figure' in o: o['fig'], o['figh'] = o['figure']['text'], o['figure']['height']
        if 'base' in o: o['base0'] = o['base'][:2]
        bad += ['%s: %r not %r' % (k, o.get(k), v) for k, v in e.items() if k not in o or not same(v, o[k])]
    if len(objs) != len(E[name]): bad.append('%d objects, not %d' % (len(objs), len(E[name])))
    return bad
if __name__ == '__main__':
    n_ok = 0; rest = []
    for f in sorted(os.listdir(sys.argv[1])):
        if not f.lower().endswith('.drw'): continue
        name = f[:-4]; objs = t.parse(os.path.join(sys.argv[1], f))['objects']
        if name == 'many':   # 20 x 8 circles of radius 5 and the lines above them, 20 and 32 apart
            got = sorted((tuple(o['centre']), o['radius']) for o in objs if o['kind'] == 'circle') + sorted((tuple(o['from']), tuple(o['to'])) for o in objs if o['kind'] == 'line')
            want = sorted(((20.0 + 20*i, 20.0 + 32*j), 5.0) for i in range(20) for j in range(8)) + sorted(((15.0 + 20*i, 32.0 + 32*j), (25.0 + 20*i, 32.0 + 32*j)) for i in range(20) for j in range(8))
            if got == want and len(objs) == 320: n_ok += 1
            else: print('many differs', len(objs))
            continue
        if E.get(name) is None: rest.append(name); continue
        bad = check(name, objs)
        if bad: print(name, bad[:6])
        else: n_ok += 1
    print(n_ok, 'as typed; not compared by this script:', ' '.join(rest))
