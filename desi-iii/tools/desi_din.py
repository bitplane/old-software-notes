#!/usr/bin/env python3
"""desi_din.py FILE [-l] - lists what a DESI-III binary drawing file holds (.din and .bin).
Works only from what saved files show; see format.md. Run it with python3 -I."""
import sys, struct, math
REC = {b'V05': 180, b'V07': 180, b'V08': 180, b'V03': 170}
KIND = {1:'line',2:'text',3:'symbol',4:'polygon',5:'polygon (side)',6:'arc',7:'sector',8:'segment',9:'ellipse arc',10:'ellipse sector',
        11:'ellipse segment',12:'rectangle',14:'dimension, text in the middle',15:'dimension, text at the left',16:'dimension, text at the right',
        17:'angle dimension',23:'curve',24:'curve, more points',25:'hatched area',26:'end of area',27:'chain',28:'end of chain'}
def text(b): return b.replace(b'\0', b' ').decode('cp437').rstrip()
def layer(m): return [i+1 for i in range(32) if m >> i & 1]
class Item:
    def __init__(s, r):
        s.raw = r; g = lambda f, o: struct.unpack_from('<'+f, r, o)
        s.used, s.prev, s.next, mask = g('iiiI', 0); s.layer = layer(mask)
        s.type, s.colour, s.pattern, s.tcolour, s.tsize, s.tpos = g('6h', 16)
        s.p = [g('2f', o) for o in (110, 118, 126)]; s.regs = g('4f', 138); s.box = g('4f', 154)
        s.data = {}; t, d = s.type, s.data; f = lambda o: g('f', o)[0]
        if t == 1: d.update(a=s.p[1], b=s.p[2])
        elif t == 2: d.update(at=s.p[2], text=text(r[42:122]), angle=math.degrees(f(28)), font=g('h', 32)[0], size=s.tsize, tcolour=s.tcolour, place=s.tpos)
        elif t == 3: d.update(at=s.p[2], name=text(r[42:62]), scale=s.p[1][0], turn=math.degrees(s.p[1][1]), mirror=g('2h', 102))
        elif t in (4, 5):
            n, R, a = f(42), f(46), f(50); x, y = s.p[2]
            d.update(sides=int(n), radius=R, vertex=(x, y), centre=(x-R*math.cos(a), y-R*math.sin(a)), begin=math.degrees(a))
        elif 6 <= t <= 11: d.update(centre=s.p[2], radius=f(46), begin=math.degrees(f(50)), sweep=math.degrees(f(54)), ratio=f(58), turn=math.degrees(f(42)))
        elif t == 12: d.update(corner=s.p[2], width=f(46), height=f(50))
        elif t in range(14, 23):
            w = g('i', 106)[0]
            d.update(reference=s.p[0], a=s.p[1], b=s.p[2], text=text(r[42:82]), arrow=w & 7, rounding=w >> 6 & 7, gap=w >> 16 & 7, place=w >> 19 & 3,
                     inside=w >> 21 & 1, size=w >> 22 & 1, direction=w >> 24 & 3, ext=w >> 26 & 3, level=w >> 28)
        elif t == 23: d.update(points=[g('2f', o) for o in range(42, 106, 8)], closed=g('h', 126)[0], n=g('h', 128)[0], between=g('h', 130)[0])
        elif t == 24: d.update(points=[g('2f', 106)]+[g('2f', o) for o in range(42, 106, 8)])      # the 9th point comes last in the record
        if t in range(4, 13) or t in (23, 25, 26):
            h = g('h', 34)[0]
            if g('h', 36)[0] > 0: d.update(hatch=dict(mode=h//1000, angle=h % 1000, colour=g('h', 36)[0], distance=f(38), shift=f(110)))
class Drawing:
    def __init__(s, h, version):
        s.version = version; g = lambda f, o: struct.unpack_from('<'+f, h, o)
        s.name = text(h[10:30 if version == 'V08' else 26]); s.first, s.last, s.count = g('iii', 34); s.numbers = g('6f', 54); s.active, s.detect, s.nodetect, s.has = map(layer, g('4I', 78))
        s.box = g('4f', 102); s.items = []; s.header = h
        s.origin = g('2f', 46); s.scale, s.unit = g('2f', 54); s.grid = g('2f', 62); s.window = g('2f', 70); s.seconds = g('i', 184)[0]
        names = 190
        if version == 'V03':      # one number for the grid; handles and fence as eight x, then eight y; the layer masks later
            s.grid = g('f', 62)*2; s.window = g('2f', 66); s.box = (0.,)*4; s.seconds = g('i', 310)[0]; names = 314
            s.active, s.detect, s.nodetect = map(layer, g('3I', 204)); s.has = layer(g('I', 216)[0])
            s.handles, s.fence = [[q for q in zip(g('8f', o), g('8f', o+32)) if q != (0, 0)] for o in (74, 138)]
        else:
            n, m = min(g('H', 1662)[0], 8), min(g('H', 1728)[0], 50); s.handles = [g('2f', 1664+8*i) for i in range(n)]; s.fence = [g('2f', 1730+8*i) for i in range(m)]
        s.layernames = {i+1: q for i in range(32) if (q := text(h[names+16*i:names+16+16*i]))}
def read(path):
    b = open(path, 'rb').read(); out = []; i = 0; v = b[13:16]
    if not b.startswith(b'DESI-III-BIN-') or v not in REC: raise SystemExit('not a DESI-III binary drawing file')
    L = REC[v]
    while i + L <= len(b):
        r = b[i:i+L]
        if r.startswith(b'DESI-III-BIN'):
            i += L
            if i + 12*L <= len(b) and not b[i:i+12].startswith(b'DESI-III-BIN'): out.append(Drawing(b[i:i+12*L], v.decode())); i += 12*L
            continue
        if struct.unpack_from('<I', r, 12)[0]:
            e = Item(r); I = out[-1].items
            if e.type == 24 and I and I[-1].type == 23: c = I[-1].data; c['points'] = (c['points']+e.data['points'])[:c['n']]; I[-1].more = e
            else: I.append(e)
        i += L
    return out
def show(v):
    if isinstance(v, float): return f'{v:.4g}'
    if isinstance(v, tuple): return '('+', '.join(f'{q:.7g}' if isinstance(q, float) else str(q) for q in v)+')'
    if isinstance(v, list): return ' '.join(map(show, v))
    if isinstance(v, dict): return ' '.join(f'{k}={show(q)}' for k, q in v.items())
    return str(v)
if __name__ == '__main__':
    for d in read(sys.argv[1]):
        print(f'{d.version} {d.name!r}: {len(d.items)+sum(hasattr(e, 'more') for e in d.items)} records (header says {d.count}), layers used {d.has}, active {d.active}, detectable {d.detect}, not detectable {d.nodetect}\n   sheet {show(d.window)} scale {d.scale:g} unit {d.unit:g} grid {show(d.grid)} origin {show(d.origin)} box {show(d.box)} handles {show(d.handles)} fence {show(d.fence)} layer names {d.layernames}')
        if '-l' in sys.argv:
            for e in d.items: print('  ', KIND.get(e.type, f'type {e.type}'), 'layer', *e.layer, 'width', e.colour, 'pattern', e.pattern, show(e.data))
