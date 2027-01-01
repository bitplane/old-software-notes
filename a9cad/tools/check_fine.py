#!/usr/bin/env python3
"""Compare testdata/fine/*.dxf, read with dxf_read.py, with the numbers that were typed when they were drawn.
Usage: python3 -B -I check_fine.py FINE_FOLDER"""
import sys, os, math, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dxf_read import read, get

def L(x1, y1, x2, y2, **kw):
    return ('LINE', {10: x1, 20: y1, 11: x2, 21: y2, **{int(k[1:]): v for k, v in kw.items()}})
def T(s='BASE', **kw):
    return ('TEXT', {1: s, 40: 1.0, **{int(k[1:]): v for k, v in kw.items()}})
BASE = L(1, 1, 9, 5)
def E(kind, **kw):
    return (kind, {int(k[1:]): v for k, v in kw.items()})
RECT = E('LWPOLYLINE', c90=4, c70=1)
def filled(mode, angle=None, col=0, bk=0, solid_color=None):
    h = {2: 'SOLID' if mode == 1 else '_USER'}
    if angle is not None:
        h[52] = angle
    if solid_color is not None:
        h[62] = solid_color
    return [('LWPOLYLINE', {90: 4, 70: 1, 'fill_mode': mode, 'fill_color': col, 'fill_bk_color': bk}), ('HATCH', h)]
def INS(x, y, **kw):
    return ('INSERT', {10: x, 20: y, **{int(k[1:]): v for k, v in kw.items()}})
W = {
 'empty': [],
 'base-line': [BASE],
 'line-color-30': [L(1, 1, 9, 5, c62=30)],
 'line-color-byblock': [L(1, 1, 9, 5, c62=0, c370=0)],
 'line-after-settings-ok': [L(1, 1, 9, 5, c62=0, c370=0, c6='Continuous')],
 'line-dashdot': [L(1, 1, 9, 5, c6='DASHDOT')],
 'line-center': [L(1, 1, 9, 5, c6='CENTER')],
 'line-dashdot-ltscale': [L(1, 1, 9, 5, c6='DASHDOT')],
 'line-lineweight-211': [L(1, 1, 9, 5, c370=211)],
 'line-penwidth': [('LINE', {10: 1, 20: 1, 11: 9, 21: 5, 'pen_width': 0.25})],
 'line-layer-walls': [L(1, 1, 9, 5, c8='Walls')],
 'line-layer-accented': [L(1, 1, 9, 5, c8='Wände é')],
 'line-moved': [L(11, 6, 19, 10)],
 'line-copied': [BASE, L(1, 4, 9, 8)],
 'line-rotated-90': [L(1, 1, -3, 9)],
 'line-scaled-2': [L(1, 1, 17, 9)],
 'line-mirrored-keep': [BASE, L(-1, 1, -9, 5)],
 'line-mirrored-delete': [L(-1, 1, -9, 5)],
 'line-erased': [BASE],
 'line-undone': [BASE],
 'line-offset': [BASE, L(1 - 1 / math.sqrt(5), 1 + 2 / math.sqrt(5), 9 - 1 / math.sqrt(5), 5 + 2 / math.sqrt(5))],
 'line-broken': [L(1, 1, 3, 2), L(5, 3, 9, 5)],
 'line-trimmed': [L(1, 1, 5, 3), L(5, 0, 5, 6)],
 'line-extended': [L(1, 1, 9, 5), L(9, 0, 9, 6)],
 'lines-unjoined': [L(0, 0, 4, 0), L(4, 0, 4, 3)],
 'lines-joined': [E('LWPOLYLINE', c90=3, c70=0)],
 'line-negative': [L(-12.5, -7.25, -0.125, -0.5)],
 'line-far': [L(1000000, 2000000, 1000004, 2000003)],
 'line-tiny': [L(0, 0, 0.00004, 0.00003)],
 'line-decimals': [L(0.123456789, 1.000000001, 3.14159265358979, 2.71828182845905)],
 'line-pasted': [BASE, INS(3, 7)],
 'rectangle-base': [RECT],
 'rectangle-penwidth': [('LWPOLYLINE', {90: 4, 70: 1, 'pen_width': 0.25})],
 'rectangle-hatch-bdiagonal': filled(2, 45),
 'rectangle-hatch-fdiagonal': filled(5, 135),
 'rectangle-hatch-diagcross': filled(4),
 'rectangle-hatch-horizontal': filled(6, 0),
 'rectangle-hatch-vertical': filled(7, 90),
 'rectangle-solid-fillcolor-5': filled(1, col=5, solid_color=5),
 'rectangle-hatch-bdiagonal-bkcolor-2': filled(2, 45, bk=2),
 'circle-in-solid-rectangle': filled(1, col=5, solid_color=5) + [E('CIRCLE', c10=3, c20=2, c40=1)],
 'arc-300-60': [E('ARC', c10=0, c20=0, c40=5, c50=300, c51=60)],
 'arc-90-0': [E('ARC', c10=0, c20=0, c40=5, c50=90, c51=0)],
 'ellipse-other-axis-longer': [E('ELLIPSE', c10=0, c20=0, c11=0, c21=4, c40=0.5)],
 'point-typed': [E('POINT', c10=2, c20=3)],
 'point-style': [E('POINT', c10=2, c20=3)],
 'text-base': [T(c11=0, c21=0, c73=1)],
 'text-height-2-5': [('TEXT', {1: 'BASE', 40: 2.5})],
 'text-color-1': [T(c62=1)],
 'text-lowercase': [T('Base lower')],
 'text-accents': [T('Grüße é à ñ ø ° ± µ')],
 'text-long': [T('The quick brown fox jumps over the lazy dog. ' * 6 + 'END')],
 'text-empty': [],
 'text-h-center': [T(c72=2)],    # the panel said Center; 2 means right
 'text-h-right': [T(c72=1)],     # the panel said Right; 1 means centre
 'text-h-aligned': [('TEXT', {1: 'BASE', 72: 3})],
 'text-h-fit': [T(c72=5)],
 'text-v-baseline': [T()],
 'text-v-top': [T(c73=3)],
 'text-v-center': [T(c73=2)],
 'text-rotation-90': [T(c50=90)],
 'text-penwidth': [('TEXT', {1: 'BASE', 'pen_width': 0.1})],
 'text-style-new': [T(c7='NOTE')],
 'text-style-italic': [T(c7='NOTE')],
 'group-unpasted': [BASE, E('CIRCLE', c10=5, c20=1, c40=1)],
 'group-pasted': [BASE, E('CIRCLE', c10=5, c20=1, c40=1), INS(13, 1)],
 'group-pasted-twice': [BASE, E('CIRCLE', c10=5, c20=1, c40=1), INS(13, 1), INS(25, 1)],
 'insert-base': [INS(13, 1)],
 'insert-rotated-90': [INS(13, 1, c50=90)],
 'insert-scaled-2': [INS(13, 1, c41=2, c42=2, c43=2)],
 'insert-mirrored': [INS(9, 1, c42=-1, c50=180)],
 'insert-exploded': [L(13, 2, 21, 6), E('CIRCLE', c10=17, c20=2, c40=1)],
 'insert-nested': [INS(13, 1), L(13, 8, 21, 8), INS(25, 1)],
 'dim-base': [E('DIMENSION', c13=0, c23=0, c14=8, c24=6, c42=10)],
 'dim-textheight-arrow': [E('DIMENSION', c42=10)],
 'dim-precision-1': [E('DIMENSION', c42=10)],
 'dim-tolerance': [E('DIMENSION', c42=10)],
 'settings-geometry': [L(1, 1, 9, 5, c62=0)],
 'lines-300': [L(i // 2, 10 if i % 4 in (1, 2) else 0, (i + 1) // 2, 10 if (i + 1) % 4 in (1, 2) else 0) for i in range(300)],
 'mix': filled(2, 45) + [E('CIRCLE', c10=10, c20=2, c40=2), E('ARC', c10=16, c20=2, c40=2, c50=0, c51=180),
          E('ELLIPSE', c10=22, c20=2, c11=3, c21=0, c40=1 / 3), E('LWPOLYLINE', c90=4, c70=0),
          E('TEXT', c1='MIXED DRAWING', c8='Notes'), E('DIMENSION', c42=6)],
}

def val(e, k):
    if isinstance(k, str):
        return e.get('a9', {}).get(k)
    v = get(e, k)
    if v is None and k == 8:
        return '0'
    return v

def same(got, want, code):
    if isinstance(want, str):
        return got is not None and (got.strip() if code != 1 else got) == want
    if got is None:
        return False
    return math.isclose(float(got), want, rel_tol=1e-9, abs_tol=1e-6)

folder = sys.argv[1]
bad, done = 0, 0
names = sorted(os.path.basename(f)[:-4] for f in glob.glob(folder + '/*.dxf'))
for n in names:
    if n not in W:
        print('no expectation for', n); bad += 1; continue
    got, want = read('%s/%s.dxf' % (folder, n))['entities'], W[n]
    if len(got) != len(want):
        print(n, 'count', len(got), 'expected', len(want), [e['type'] for e in got][:8]); bad += 1; continue
    for i, (e, (kind, codes)) in enumerate(zip(got, want)):
        wrong = [(k, val(e, k), v) for k, v in codes.items() if not same(val(e, k), v, k)]
        if e['type'] != kind or wrong:
            print(n, i, e['type'], 'expected', kind, wrong[:4]); bad += 1
            break
    done += 1
# settings that are not on an object
def hv(n, var):
    return read('%s/%s.dxf' % (folder, n))['header'].get(var)
for n, var, want in [('line-dashdot-ltscale', '$LTSCALE', 0.25), ('point-style', '$PDMODE', 34), ('point-style', '$PDSIZE', 0.5),
                     ('settings-geometry', '$LIMMIN', -100), ('settings-geometry', '$LIMMAX', 100)]:
    v = hv(n, var)
    if not v or not math.isclose(float(v[0]), want):
        print(n, var, v, 'expected', want); bad += 1
for n, code, want in [('dim-base', 140, 0.2), ('dim-textheight-arrow', 140, 0.6), ('dim-textheight-arrow', 41, 0.5),
                      ('dim-precision-1', 271, 1), ('dim-tolerance', 71, 1)]:
    v = read('%s/%s.dxf' % (folder, n))['dimstyles']['STANDARD'].get(code)
    if v is None or not math.isclose(float(v), want):
        print(n, 'DIMSTYLE', code, v, 'expected', want); bad += 1
missing = sorted(set(W) - set(names))
print(done, 'files compared;', bad, 'differences;', 'missing:', missing)
