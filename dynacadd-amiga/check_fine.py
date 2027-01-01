#!/usr/bin/env python3
"""check_fine.py FINE_DIR READER_DIR: compare what the reader gets from testdata/fine with the numbers that were typed."""
import sys, math, struct
from pathlib import Path
sys.path.insert(0, sys.argv[2])
from read_dynacadd import read_native, read_def, read_settings
F = Path(sys.argv[1]); bad = []; done = 0
def ent(n): return read_native((F / n / 'Sheet.DPT').read_bytes())
def cm(v): return [cm(x) for x in v] if isinstance(v, (list, tuple)) else v * 2.54
def pts(e): return [tuple(round(c, 3) for c in p) for p in cm(e['values'])]
def conic(e):  # cx cy a b in cm, rotation start end in degrees
    v = e['values']; return [round(x * 2.54, 3) for x in v[:4]] + [round(math.degrees(x), 1) for x in v[4:]]
def eq(n, what, got, want):
    global done; done += 1
    ok = got == want
    if not ok and isinstance(want, (list, tuple)):
        flat = lambda a: [y for x in a for y in flat(x)] if isinstance(a, (list, tuple)) else [a]
        g, w = flat(got), flat(want)
        ok = len(g) == len(w) and all(abs(a - b) <= 0.02 for a, b in zip(g, w))
    if not ok: bad.append((n, what, got, want))
def lines(n, *segs, kind='2D_Line'):
    got = [pts(e) for e in ent(n) if e['entity'] == kind]
    eq(n, 'lines', got[:len(segs)], [list(s) for s in segs]); eq(n, 'count', len(got), len(segs))
L = ((2, 2), (12, 7))
for n in 'line line-colour line-style line-width line-layer layer-named layer-active layer-locked paper-a3 scale-2-1 origin-moved'.split():
    lines(n, L)
    e = ent(n)[0]
    eq(n, 'attr', (e['layer'], e['color'], e['style'], e['weight']), (5 if n in ('line-layer', 'layer-active', 'layer-locked') else 0, 3 if n == 'line-colour' else 1, 1 if n == 'line-style' else 0, 2 if n == 'line-width' else 0))
lines('two-lines', L, ((2, 10), (12, 10))); lines('layer-off', L, ((2, 10), (12, 10))); eq('layer-off', 'layers', [e['layer'] for e in ent('layer-off')], [5, 0])
lines('two-lines-one-deleted', L); lines('line-moved', ((4, 6), (14, 11))); lines('line-copied', L, ((2, 6), (12, 11)))
c, s = math.cos(math.radians(30)), math.sin(math.radians(30))
lines('line-rotated', ((2, 2), (2 + 10 * c - 5 * s, 2 + 10 * s + 5 * c))); lines('line-mirrored', ((26, 2), (16, 7)))
lines('line-negative', ((-5, -3), (12, 7))); lines('line-large', ((0, 0), (100000, 50000))); lines('line-fraction', ((1.2345678, 2.5), (12.000001, 7.333333)))
lines('units-mm', L); lines('units-inch', ((2.54, 2.54), (12.7, 7.62)))
lines('polyline-open', ((2, 2), (8, 2)), ((8, 2), (8, 8)), ((8, 8), (14, 8))); lines('polyline-closed', ((2, 2), (8, 2)), ((8, 2), (8, 8)), ((8, 8), (2, 2)))
def box(x0, y0, x1, y1): return [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
lines('box', *box(4, 5, 20, 14)); lines('section-outline', *box(12, 12, 24, 18))
hexa = [(10 + 4 * math.cos(math.radians(a)), 10 + 4 * math.sin(math.radians(a))) for a in range(0, 361, 60)]
lines('polygon', *[(hexa[i], hexa[i + 1]) for i in range(6)])
eq('point', 'point', pts_ if False else [tuple(round(x * 2.54, 3) for x in ent('point')[0]['values'][0])], [(5, 5)])
for n, want in [('circle', [10, 10, 3, 3, 0, 0, 360]), ('arc', [10, 10, 4, 4, 0, 0, 90]), ('arc-reversed', [10, 10, 4, 4, 0, 90, 360]),
                ('arc-across-0', [10, 10, 4.243, 4.243, 0, -45, 45]), ('ellipse', [10, 10, 6, 3, 0, 0, 360]),
                ('ellipse-turned', [10, 10, 5, 2, 36.9, 0, 360]), ('ellipse-arc', [10, 10, 6, 3, 0, 0, 90])]:
    e = ent(n); eq(n, 'conic', conic(e[0]), want); eq(n, 'count', len(e), 1)
eq('arc', 'type', ent('arc')[0]['entity'], '2D_Arc'); eq('ellipse-arc', 'type', ent('ellipse-arc')[0]['entity'], '2D_Ell_Arc')
for n in ('bezier', 'bspline'):
    e = ent(n)[0]; eq(n, 'type', e['entity'], '2D_B' + n[1:]); eq(n, 'points', pts(e), [(3, 5), (6, 12), (12, 12), (15, 5)])
eq('solid-triangle', 'solid', pts(ent('solid-triangle')[0]), [(5, 5), (15, 5), (10, 12), (10, 12)])
eq('solid-quad', 'solid', pts(ent('solid-quad')[0]), [(5, 5), (15, 5), (15, 12), (5, 12)])
def txt(n, s, anchor, wid=0.254, hei=0.3175, rot=0, slant=0, font='LEROY_R'):
    e = ent(n)[0]; v = e['values']
    eq(n, 'text', e['text'], s); eq(n, 'font', e['font'], font)
    if anchor: eq(n, 'anchor', cm(v[:2]), list(anchor))
    eq(n, 'size', cm(v[2:4]), [wid, hei]); eq(n, 'angles', [math.degrees(x) for x in v[4:6]], [slant, rot])
txt('text', 'HELLO 123', (5, 10)); txt('text-height', 'HELLO 123', (5, 10), hei=1.0); txt('text-width', 'HELLO 123', (5, 10), wid=0.8)
txt('text-turned', 'HELLO 123', (5, 10), rot=30); txt('text-slanted', 'HELLO 123', (5, 10), slant=-15)
txt('text-centre', 'HELLO 123', None); txt('text-right', 'HELLO 123', None); txt('text-font', 'HELLO 123', (5, 10), font='BRUSH')
txt('text-accents', 'ø5 ±0.1 45° äöüßÄ', (5, 10))
txt('text-long', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz 0123456789 ' * 3, (1, 10))
eq('text-multiline', 'lines', [e['text'] for e in ent('text-multiline')], ['LINE ONE', 'LINE TWO', 'THREE'])
circ = [conic(e)[:3] for e in ent('many-circles')]
eq('many-circles', 'count', len(circ), 300)
eq('many-circles', 'grid', sorted(circ), sorted([[1 + 1.3 * i, 1 + 1.2 * j, 0.3] for i in range(20) for j in range(15)]))
eq('offset', 'radii', [conic(e)[2] for e in ent('offset')], [3, 4])
e = ent('fillet'); lines('fillet', ((5, 5), (13, 5)), ((15, 12), (15, 7))); eq('fillet', 'arc', conic(e[2]), [13, 7, 2, 2, 0, 270, 360])
tri = lambda x, y, sx=1: [((x, y), (x + 3 * sx, y)), ((x + 3 * sx, y), (x + 3 * sx, y + 1)), ((x + 3 * sx, y + 1), (x, y))]
lines('figure-twice', *tri(5, 5), *tri(12, 5)); lines('figure-loose', *tri(5, 5)); lines('figure-mirrored', *tri(5, 5, -1)); lines('figure-scaled', *tri(5, 5, 3))
r = lambda x, y: (5 + x * c - y * s, 5 + x * s + y * c)
lines('figure-rotated', (r(0, 0), r(3, 0)), (r(3, 0), r(3, 1)), (r(3, 1), r(0, 0)))
lines('figure-nested', *tri(6, 6), *tri(6, 8), *tri(12, 6), *tri(12, 8))
eq('empty', 'count', len(ent('empty')), 0)
eq('group', 'types', [(e['entity'], e['group']) for e in ent('group')], [('2D_Line', 1), ('2D_Circle', 1)])
def dimtext(n, want): eq(n, 'dimtext', [e['text'] for e in ent(n) if e['entity'] == '2D_Text'], want)
for n, w in [('dim-horizontal', ['12,000']), ('dim-vertical', ['9,000']), ('dim-aligned', ['11,402']), ('dim-radius', ['R 4,000']), ('dim-diameter', ['ø8,000']),
             ('dim-angle', ['45,000°']), ('dim-precision-0', ['12']), ('dim-arrow-circles', ['12,000']), ('dim-arrow-ticks', ['12,000']),
             ('dim-arrow-open', ['12,000']), ('dim-text-above', ['12,000']), ('dim-chain', ['6,000', '5,000']), ('dim-baseline', ['6,000', '11,000'])]:
    dimtext(n, w)
for n, code, upi, wd, ht, sc in [('line', 6, 2.54, 29.7, 21, 1), ('units-mm', 5, 25.4, 297, 210, 1), ('units-inch', 1, 1, 11.693, 8.268, 1), ('paper-a3', 6, 2.54, 42, 29.7, 1), ('scale-2-1', 6, 2.54, 29.7, 21, 2)]:
    s_ = read_settings((F / n / 'Sheet.DWG').read_bytes())
    eq(n, 'settings', [s_['units_code'], s_['units_per_inch'], s_['width_inch'] * upi, s_['height_inch'] * upi, s_['scale']], [code, upi, wd, ht, sc])
for n, key, want in [('layer-off', 'hidden_layers', [5]), ('layer-locked', 'locked_layers', [5]), ('layer-active', 'active_layer', 5), ('origin-moved', 'page_origin_inch', [2 / 2.54, 2 / 2.54])]:
    eq(n, key, read_settings((F / n / 'Sheet.DWG').read_bytes())[key], want)
errs = []
allx = sorted(p.name[:-4] for p in F.glob('*.DEF'))
for n in allx:
    try:
        a = ent(n); b = read_def((F / f'{n}.DEF').read_bytes())['entities']
    except Exception as x: errs.append((n, str(x))); continue
    if len(a) != len(b): errs.append((n, f'DPT {len(a)} entities, DEF {len(b)}'))
print('checks', done, 'failed', len(bad), 'drawings', len(allx))
for x in bad: print(str(x)[:230])
print('DPT against DEF:', errs if errs else 'entity counts agree in all')
