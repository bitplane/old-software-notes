#!/usr/bin/env python3
"""Compare what the reader finds in testdata/fine/*.mi (and *Z.mi) with the numbers that were typed.
Usage: python3 -B -I check_fine.py [FINE_DIR]"""
import sys, os, math, gzip
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import mi_elements as m
F = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '..', '..', 'testdata', 'fine')

def close(a, b, t=1e-6):
    if isinstance(a, (tuple, list)):
        return len(a) == len(b) and all(close(x, y, t) for x, y in zip(a, b))
    return abs(a - b) <= t

class Fail(Exception):
    pass

def need(cond, what):
    if not cond:
        raise Fail(what)

def of(d, *kinds):
    return [e for k, e in d if k in kinds]

def lines(d):
    return sorted((e['p1'], e['p2']) for e in of(d, 'LIN'))

def has_lines(d, want):
    got = lines(d)
    need(len(got) == len(want), 'lines %d != %d: %s' % (len(got), len(want), got[:6]))
    left = list(got)
    for a, b in want:
        for g in left:
            if close(g, (a, b)) or close(g, (b, a)):
                left.remove(g)
                break
        else:
            need(False, 'no line %s-%s in %s' % (a, b, got[:6]))

def attr(d, kinds, key, value):
    got = [e.get(key) for e in of(d, *kinds)]
    need(got and all(g == value for g in got), '%s %s %s' % (kinds, key, got[:6]))

def circles(d, want):
    got = sorted((e['centre'], math.dist(e['centre'], e['on'])) for e in of(d, 'CIR'))
    need(len(got) == len(want) and all(close(a[0], b[0]) and close(a[1], b[1]) for a, b in zip(got, sorted(want))),
         'circles %s != %s' % (got[:6], sorted(want)[:6]))

def arc(d, c, r, a0, a1):
    e, = of(d, 'ARC')
    ang = lambda p: math.degrees(math.atan2(p[1] - c[1], p[0] - c[0])) % 360
    need(close(e['centre'], c) and close(math.dist(c, e['begin']), r) and close(ang(e['begin']), a0) and close(ang(e['end']), a1),
         'arc %s from %s to %s' % (e['centre'], ang(e['begin']), ang(e['end'])))

L0 = ((0, 0), (60, 40))
L1 = ((0, 40), (60, 0))
def rect(w=60, h=40):
    return [((0, 0), (w, 0)), ((w, 0), (w, h)), ((w, h), (0, h)), ((0, h), (0, 0))]

C = {}
def c(name):
    def f(g):
        C[name] = g
        return g
    return f

def line(name, want=(L0,), **kw):
    def f(d, h):
        has_lines(d, list(want))
        for k, v in kw.items():
            attr(d, ['LIN'], k, v)
    C[name] = f

line('line', colour='white', linetype='solid', pensize=None, linesize=None, info=None)
line('line-neg', [((-60, -40), (-10, -5))])
line('line-big', [((0, 0), (1000000, 500000))])
line('line-tiny', [((0, 0), (0.001, 0.0005))])
line('line-fraction', [((1.234567890123, 2.5), (33.333333333333, 7.000000001))])
line('line-red', colour='red')
line('line-dashed', linetype='dashed')
line('line-width', linesize=0.7)
line('line-pensize', pensize=0.5)
line('line-layer2', info=['LAYER: 1', 'LAYER: 2'])
line('line-layer-named', info=['LAYER: 1', 'LAYER: walls'])
line('line-moved', [((20, 10), (80, 50))])
line('line-rotated', [((0, 0), (-40, 60))])
line('line-mirrored', [((120, 0), (60, 40))])
line('line-copied', [L0, ((10, 0), (70, 40)), ((20, 0), (80, 40))])
line('line-deleted')
line('units-inch', [((0, 0), (2, 1))])
line('origin-moved', [((100, 50), (160, 90))])
@c('drawing-scale2')
def _(d, h):
    has_lines(d, [L0]); need(of(d, 'ASSE')[0]['scale'] == 2, 'scale')
line('part-deleted', [((0, 30), (20, 30))])

@c('line-info')
def _(d, h):
    has_lines(d, [L0]); need(any('material steel' in i for i in of(d, 'LIN')[0].get('info', [])), 'no info')
@c('line-layer-hidden')
def _(d, h):
    has_lines(d, [L0, L1]); need(sorted(str(e.get('info')) for e in of(d, 'LIN')) == ['None', "['LAYER: 1', 'LAYER: 2']"], 'layers')
def colours(name, want):
    def f(d, h):
        got = {e['p1'][1]: e['colour'] for e in of(d, 'LIN')}
        need(got == want, 'colours %s' % got)
    C[name] = f
colours('line-rgb', {10: 'rgb(255,128,0)', 20: 'rgb(51,102,153)', 30: 'rgb(0,128,0)'})
colours('line-rgb2', {10: 'rgb(64,0,0)', 20: 'rgb(0,64,0)', 30: 'rgb(0,0,64)', 40: 'rgb(255,0,128)'})
def order(name, first):
    def f(d, h):
        has_lines(d, [L0, L1])
        got = [e['colour'] for e in of(d, 'LIN')]
        need(got == first, 'order in file %s (records are newest first)' % got)
    C[name] = f
order('order-red-green', ['green', 'red'])
order('order-green-red', ['red', 'green'])
@c('empty')
def _(d, h):
    need(not of(d, 'LIN', 'CIR', 'ARC', 'PMA', 'TEX'), 'not empty')
@c('point')
def _(d, h):
    need(of(d, 'PMA')[0]['at'] == [(30, 20)], 'point')
C['rectangle'] = lambda d, h: has_lines(d, rect())
ZIG = [((0, 0), (20, 30)), ((20, 30), (40, 0)), ((40, 0), (60, 30))]
C['polygon-open'] = lambda d, h: (has_lines(d, ZIG), need(not of(d, 'COC'), 'has COC'))
def poly(name, lin, type_, n):
    def f(d, h):
        has_lines(d, lin)
        e, = of(d, 'COC')
        need(e['type'] == type_ and len(e['elements']) == n, 'COC %s %s' % (e['type'], e['elements']))
    C[name] = f
poly('polyline-open', ZIG, 'polyline', 3)
poly('polyline-closed', rect(), 'closed polyline', 4)
@c('polyline-arc')
def _(d, h):
    has_lines(d, [((0, 0), (30, 0)), ((40, 10), (40, 40))])
    f, = of(d, 'FIL'); need(close(f['centre'], (30, 10)) and close(math.dist(f['centre'], f['begin']), 10), 'fillet %s' % f)
    need(len(of(d, 'COC')[0]['elements']) == 3, 'COC')
C['circle'] = lambda d, h: circles(d, [((30, 20), 15)])
C['circle-concentric'] = lambda d, h: circles(d, [((30, 20), 15), ((30, 20), 8)])
C['arc-across-zero'] = lambda d, h: arc(d, (30, 20), 15, 270, 90)
C['arc-across-180'] = lambda d, h: arc(d, (30, 20), 15, 90, 270)
@c('arc-three-points')
def _(d, h):
    e, = of(d, 'ARC')
    r = math.dist(e['centre'], e['begin'])
    need(sorted([e['begin'], e['end']]) == [(15, 20), (45, 20)] and close(math.dist(e['centre'], (30, 35)), r), 'arc %s' % e)
def spline(name, order, closed, pts, key):
    def f(d, h):
        e, = of(d, 'BSPL')
        need(e['order'] == order and e['closed'] == closed and close(e[key][:len(pts)], pts), 'spline %s %s %s' % (e['order'], e['closed'], e.get(key)))
    C[name] = f
spline('spline-closed', 3, True, [(0, 0), (20, 30), (40, 0)], 'through')
spline('spline-control', 4, False, [(0, 0), (20, 30), (40, 0), (60, 30)], 'control')
spline('spline-order3', 3, False, [(0, 0), (20, 30), (40, 0), (60, 30)], 'through')

S = 'Plain text 123'
def text(name, strings=(S,), at=(10, 10), n=1, **kw):
    def f(d, h):
        t = of(d, 'TEX')
        need(len(t) == n, 'texts %d' % len(t))
        e = t[0]
        x = e['matrix']
        got = dict(e, angle=round(math.degrees(math.atan2(x[3], x[0])), 6), at=(x[2], x[5]), slant=round(math.degrees(e['slant_rad']), 6),
                   ratio=round(e['width'] / e['height'], 6))
        want = dict(text=list(strings), at=at, colour='white', height=3.5, angle=0, slant=0, ratio=1, adjust=1,
                    font='hp_i3098_v', filled=False, linespace=2.2)
        want.update(kw)
        for k, v in want.items():
            g = got[k]
            need(close(g, v) if isinstance(v, (int, float, tuple)) and not isinstance(v, bool) else g == v, '%s %r != %r' % (k, g, v))
        if 'frame' not in kw:
            need(got['frame'] is None, 'frame')
    C[name] = f
text('text')
text('text-size7', height=7)
text('text-angle30', angle=30)
text('text-slant15', slant=15)
text('text-ratio05', ratio=0.5)
text('text-adjust5', at=(30, 20), adjust=5)
text('text-adjust9', at=(30, 20), adjust=9)
text('text-font-block', font='hp_block_v')
text('text-filled', font='hp_block_v', filled=True)
text('text-red', colour='red')
text('text-two-lines', ('First line', 'Second line'), at=(10, 20))
text('text-linespace4', ('First line', 'Second line'), at=(10, 20), linespace=4)
A = '\u00c4\u00d6\u00dc \u00e4\u00f6\u00fc \u00df \u00e9 \u00f1 \u00f8 \u00b5 \u00b0'
text('text-accents', (A,))
text('text-high-bytes', (A.encode('latin-1').decode('hp_roman8'),))
text('text-symbols', ('d \x0e012\x0f',))
text('text-long', ('abcdefghij' * 24,))
text('text-punct', ('say "hi" {x} \\ # 100%',))
for kind, size in (('box', 0), ('balloon', 3.5), ('flag', 4.9985)):
    def f(d, h, size=size, kind=kind):
        t, = of(d, 'TEX'); b, = of(d, 'BAL')
        need(t['text'] == [S] and t['frame'] == b[0], 'frame ref %s %s' % (t['frame'], b[:1]))
        need({'box': '2', 'balloon': '2', 'flag': '3'}[kind] == b[-2] and close(float(b[-1]), size, 1e-3), 'BAL %s' % b[-2:])
    C['text-frame-' + kind] = f
def leader(name, arrow, size):
    def f(d, h):
        e, = of(d, 'LED'); circles(d, [((0, 0), 8)])
        need(e['arrow'] == arrow and sorted(e['points']) == [(8, 0), (25, 15), (45, 15)], 'LED %s %s' % (e['arrow'], e['points']))
        need(close(h['arrow'], size), 'arrow size %s' % h['arrow'])
    C[name] = f
leader('leader', 'arrow', 3.5)
leader('leader-dot', 'dot', 3.5)
leader('leader-arrow7', 'arrow', 7)

def dim(name, value=60, shown=60, at=(30, -12), rec=(), colour=None, lin=None):
    def f(d, h):
        has_lines(d, lin or rect())
        e, = of(d, 'DSGL')
        need(close(e['value'], value) and close(e['shown'], shown, 1e-3) and close(e['text_at'], at), 'DSGL %s %s %s' % (e['value'], e['shown'], e['text_at']))
        for s in rec:
            need(s in e['fields'], '%r not in DSGL' % s)
    C[name] = f
dim('dim-linear')
dim('dim-tolerance-two')
dim('dim-postfix', rec=[' mm'])
dim('dim-superfix', rec=['OVERALL'])
dim('dim-arrow-dot')
dim('dim-text7')
dim('dim-colour-red')
dim('dim-inch', shown=2.362)
dim('dim-aligned', 50, 50, (10, 30), lin=[((0, 0), (40, 30))])

def hatch(name, angle=45, dist=5, ref=(0, 0), colour='white', linetype='solid', extra=()):
    def f(d, h):
        e, = of(d, 'HAT')
        need(close(math.degrees(e['angle_rad']), angle) and close(e['distance'], dist) and close(e['ref'], ref) and e['colour'] == colour
             and e['linetype'] == linetype, 'HAT %s' % e)
        circles(d, list(extra))
        holes, = of(d, 'PFA')
    C[name] = f
hatch('hatch')
hatch('hatch-angle30', angle=30)
hatch('hatch-dist2', dist=2)
hatch('hatch-ref', ref=(3, 1))
hatch('hatch-red', colour='red')
hatch('hatch-dashed', linetype='dashed')
hatch('hatch-hole', extra=[((30, 20), 10)])
hatch('hatch-two-holes', extra=[((15, 20), 8), ((45, 20), 8)])
@c('hatch-pattern')
def _(d, h):
    e, = of(d, 'HAPP')
    got = [(x['offset'], x['distance'], round(math.degrees(x['angle_rad']), 6), x['colour'], x['linetype']) for x in e['lines']]
    need(got == [(0, 1, 0, 'white', 'solid'), (0.5, 2, 90, 'red', 'dashed')], 'HAPP %s' % got)
@c('hatch-manual')
def _(d, h):
    e, = of(d, 'HAT'); need(close(e['distance'], 5) and not of(d, 'LIN'), 'manual')

TRI = [((0, 0), (20, 0)), ((20, 0), (20, 10)), ((20, 10), (0, 0))]
def turn(p, deg):
    a = math.radians(deg)
    return (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a))
def apply(mat, p):
    return (mat[0] * p[0] + mat[1] * p[1] + mat[2], mat[3] * p[0] + mat[4] * p[1] + mat[5])
def part(name, places, pname='p', symbol=False, scale=1.0, hidden_line=False):
    """places: where the triangle's vertices appear, one function per placement."""
    def f(d, h):
        parts = {e['id']: e for e in of(d, 'ASSE')}
        top, = [e for e in parts.values() if e['name'] == 'Top']
        need(len(top['parts']) == len(places), 'placements %d' % len(top['parts']))
        # elements are listed per part, each part's records before the next part's
        got = []
        for pl in top['parts']:
            need(parts[pl['part']]['name'].split('`')[0] == pname, 'name %s' % parts[pl['part']]['name'])
        need(any(parts[pl['part']]['scale'] == scale or top['scale'] == scale for pl in top['parts']), 'scale')
        tri = [x for x in lines(d) if x != ((0, 30), (20, 30))]
        shared = len({pl['part'] for pl in top['parts']}) == 1 and len(places) > 1
        if shared:
            got = [(apply(pl['matrix'], a), apply(pl['matrix'], b)) for pl in top['parts'] for a, b in tri]
        else:
            got = tri
        want = [(fn(a), fn(b)) for fn in places for a, b in TRI]
        need(len(got) == len(want), 'lines %d != %d' % (len(got), len(want)))
        left = list(got)
        for a, b in want:
            for g in left:
                if close(g, (a, b)) or close(g, (b, a)):
                    left.remove(g); break
            else:
                need(False, 'no edge %s-%s in %s' % (a, b, left[:3]))
        st = [e for k, e in d if k == 'PSTAT' and e['symbol']]
        need(bool(st) == symbol, 'symbol %s' % st)
    C[name] = f
same = lambda p: p
part('part', [same])
part('part-moved', [lambda p: (p[0] + 30, p[1] + 20)])
part('part-turned', [lambda p: turn(p, 30)])
part('part-mirrored', [lambda p: (60 - p[0], p[1])])
part('part-scaled', [lambda p: (2 * p[0], 2 * p[1])])
part('part-twice', [same, lambda p: (p[0] + 40, p[1])])
part('part-shared-twice', [same, lambda p: (p[0] + 40, p[1])])
part('part-shared-turned', [lambda p: turn(p, 30), lambda p: (turn(p, 30)[0] + 40, turn(p, 30)[1])])
part('part-renamed', [same], pname='bracket')
part('part-hidden', [same])
part('part-symbol', [same], symbol=True, scale=2.0)

@c('everything')
def _(d, h):
    circles(d, [((15, 20), 5), ((90, 70), 5)])
    need(len(of(d, 'LIN')) == 5 and len(of(d, 'HAT')) == 1 and len(of(d, 'BSPL')) == 1 and len(of(d, 'ARC')) == 1, 'counts')
    need(of(d, 'PMA')[0]['at'] == [(70, 40)] and of(d, 'TEX')[0]['text'] == ['Everything 1:1'], 'point or text')
    need(of(d, 'BSPL')[0]['colour'] == 'red', 'spline colour')
@c('many')
def _(d, h):
    circles(d, [((i * 20 + 5, j * 10 + 4), 3) for i in range(10) for j in range(20)])
    has_lines(d, [((i * 20 + 10, j * 10), (i * 20 + 18, j * 10 + 8)) for i in range(10) for j in range(20)])

# added 1 January 2027
def curve(e, steps=200):
    """Points of a BSPL record (de Boor), over its t range."""
    k, u, p = e['order'], e['knots'], e['control']
    out = []
    for s in range(steps + 1):
        t = e['t'][0] + (e['t'][1] - e['t'][0]) * s / steps
        j = max(i for i in range(k - 1, len(p)) if u[i] <= t)
        d = [p[i] for i in range(j - k + 1, j + 1)]
        for r in range(1, k):
            for i in range(k - 1, r - 1, -1):
                lo, hi = u[i + j - k + 1], u[i + 1 + j - r]
                a = (t - lo) / (hi - lo)
                d[i] = tuple((1 - a) * x + a * y for x, y in zip(d[i - 1], d[i]))
        out.append(d[k - 1])
    return out
def on_ellipse(e, cx, cy, rx, ry):
    worst = max(abs(math.hypot((x - cx) / rx, (y - cy) / ry) - 1) for x, y in curve(e))
    need(worst < 1e-4, 'off the ellipse by %g of the radius' % worst)
def face(name, rgb, chosen, holes=()):
    def f(d, h):
        has_lines(d, rect())
        e, = of(d, 'PFA')
        need(e['face_colour'] == {'rgb': rgb, 'set': chosen} and len(e['holes']) == len(holes) and e['hatch'] is None,
             'PFA %s' % e)
        circles(d, list(holes))
    C[name] = f
face('face-plain', (47, 47, 100), False)
face('face-red', (255, 0, 0), True)
face('face-blue-hole', (0, 0, 255), True, holes=[((30, 20), 10)])
@c('circle-affine')
def _(d, h):
    e, = of(d, 'BSPL')
    need(not of(d, 'CIR') and e['closed'] and e['order'] == 4, 'kind')
    on_ellipse(e, 60, 20, 30, 15)
@c('part-affine')
def _(d, h):
    has_lines(d, [((2 * a[0], a[1]), (2 * b[0], b[1])) for a, b in TRI])
    e, = of(d, 'BSPL')
    on_ellipse(e, 28, 4, 4, 2)
part('part-moved-twice', [lambda p: (p[0] + 35, p[1] + 27)])
@c('line-url')
def _(d, h):
    has_lines(d, [L0]); need('URL: http://example.org/line' in of(d, 'LIN')[0]['info'], 'no URL')
@c('pixmap')
def _(d, h):
    has_lines(d, [L0])
    x, = [x for x in h['pixmaps'] if x['name'] != 'preview']
    need(x['name'] == 'quad' and (x['width'], x['height'], x['bits']) == (40, 20, 24), 'pixmap %s' % x['name'])
    need(close(x['box'], (10, 10, 10 + 40 * 25.4 / 150, 10 + 20 * 25.4 / 150)), 'box %s' % (x['box'],))
    px = lambda col, row: x['pixels'][row * 40 + col]
    need(len(x['pixels']) == 800 and [px(0, 0), px(39, 0), px(0, 19), px(39, 19)]
         == [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 255)], 'pixels')

def header(p):
    ls = m.read(p)
    head = [x for x in ls[ls.index('#~3') + 1:ls.index('#~31')] if x not in ('', '|~')]
    return {'arrow': float(head[-1]), 'unit': m.unit(p), 'pixmaps': m.pixmaps(p)}

def main():
    bad = n = files = 0
    for name in sorted(C):
        for suffix in ('.mi', 'Z.mi', '-mi250.mi', '-mi260.mi', '-mi270.mi'):
            p = os.path.join(F, name + suffix)
            if not os.path.exists(p):
                if suffix == '.mi':
                    print('NOFILE', name); bad += 1
                continue
            files += 1
            try:
                h = header(p)
                C[name](m.parse(p), h)
                need(h['unit'] == (('25.4', 'in') if name == 'units-inch' else ('1', 'mm')), 'unit %s' % (h['unit'],))
            except Exception as ex:
                print('DIFF', name + suffix, type(ex).__name__, str(ex)[:300]); bad += 1
        n += 1
    have = {f[:-3] for f in os.listdir(F) if f.endswith('.mi') and not f.endswith('Z.mi') and '-mi2' not in f}
    if have - set(C):
        print('NOT CHECKED', sorted(have - set(C)))
    print('%d drawings, %d files read, %d differences' % (n, files, bad))

main()
