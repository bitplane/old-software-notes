#!/usr/bin/env python3
"""prt.py FILE... - reads CADKEY 7 parts (.prt) and patterns (.ptn) and prints settings and objects. Layout: format.md beside it.
   As a module: read(path) -> (settings, views, objects), each object a dict."""
import struct, sys
F = lambda d, o, n: [round(v, 6) + 0.0 for v in struct.unpack_from('<%dd' % n, d, o)]
U = lambda d, o: struct.unpack_from('<H', d, o)[0]
I = lambda d, o: struct.unpack_from('<I', d, o)[0]
S = lambda b: b.split(b'\0')[0].decode('cp437')
UNITS = ('in', 'mm', 'ft', 'cm', 'yd', 'm')
KIND = {(2, 1): 'point', (2, 2): 'line', (2, 3): 'arc', (2, 4): 'conic', (2, 5): 'spline', (2, 6): 'polygon', (2, 7): 'polyline',
        (2, 19): 'hatching', (2, 150): 'hatch source', (3, 15): 'text', (4, 11): 'linear dim', (4, 12): 'radius dim',
        (4, 13): 'diameter dim', (4, 14): 'angular dim', (4, 16): 'label', (4, 17): 'arrow', (4, 18): 'witness line'}

def records(b):
    o = I(b, 4)
    while o < len(b):
        c, t, f, g, n = struct.unpack_from('<BBBBI', b, o)
        if n < 8 or o + n > len(b):
            raise ValueError('bad record at %d' % o)
        yield c, t, b[o + 8:o + n]
        o += n

def text_head(d):
    """notes, labels and dimension figures: x, y is the lower left corner of the (unturned) text, whatever the anchor"""
    x, y, z, h, asp, ang, sp = F(d, 64, 7)
    n = U(d, 131)
    return dict(at=(x, y, z), height=h, aspect=asp, angle=ang, spacing=sp, filled=d[124], underline=d[125],
                anchor=(d[127], d[128]), slant=d[130] - 31, text=d[133:133 + n].rstrip(b'\0\n').decode('cp437'), end=133 + n)

def obj(c, t, d):
    o = dict(kind=KIND.get((c, t), '(%d,%d)' % (c, t)))
    if (c, t) == (2, 150):   # no common header worth reading
        n = I(d, 76)
        o.update(hatching=I(d, 64), spacing=F(d, 68, 1)[0], outline=[I(d, 80 + 4 * i) for i in range(n)])
        return o
    o.update(num=I(d, 0), sub=U(d, 4), group=U(d, 8), colour=U(d, 12), ltype=U(d, 14), width=U(d, 16), pen=U(d, 18),
             view=U(d, 24), level=U(d, 48), xform=U(d, 52))
    if c == 2 and t == 1:
        o['p'] = F(d, 64, 3)
    elif c == 2 and t == 2:
        o['p1'], o['p2'] = F(d, 64, 3), F(d, 88, 3)
    elif c == 2 and t == 3:
        o['centre'] = F(d, 64, 3)
        o['radius'], o['start'], o['sweep'] = F(d, 88, 3)
    elif c == 2 and t == 4:
        o['flags'], o['numbers'] = d[64:68].hex(), F(d, 68, 18)
    elif c == 2 and t == 5:
        o['first'], o['last'] = F(d, 64, 3), F(d, 88, 3)
        o['closed'], o['threed'], o['pieces'], o['depth'] = d[112], d[113], U(d, 118), F(d, 120, 1)[0]
    elif c == 2 and t == 6:
        o['filled'], o['fill'] = d[64], U(d, 68)
        o['points'] = [F(d, 70 + 24 * i, 3) for i in range((len(d) - 70) // 24)]
    elif c == 2 and t == 7:
        o['closed'] = d[64]
        o['points'] = [F(d, 80 + 24 * i, 3) for i in range(I(d, 68))]
    elif c == 2 and t == 19:
        o['material'], n = U(d, 64), U(d, 68)
        o['first'], o['last'] = F(d, 76, 4), F(d, 108, 4)
        o['lines'] = [(F(d, 140 + 34 * i, 4), U(d, 172 + 34 * i)) for i in range(n)]   # ends, line type
    elif c in (3, 4) and t in (11, 15, 16):
        o.update(text_head(d))
        if t == 11:
            k = d[-107:]
            o.update(decimals=U(d, o['end'] + 10), unit=k[5], tol=k[6], scale=F(k, 25, 1)[0], tol_up=F(k, 57, 1)[0],
                     tol_down=F(k, 65, 1)[0], value=F(k, 89, 1)[0])
    elif c == 4 and t == 14:
        o.update(text_head(d))
        k = d[-99:]
        o.update(unit=k[5], tol=k[6], tol_up=F(k, 57, 1)[0], tol_down=F(k, 65, 1)[0], value=F(d, len(d) - 8, 1)[0])
    elif c == 4 and t in (12, 13):
        o.update(text_head(d))
        o['circle'], o['value'] = F(d, o['end'] + 35 + 10, 6), F(d, len(d) - 8, 1)[0]
    elif c == 4 and t in (17, 18):
        o['p1'], o['p2'] = F(d, 64, 3), F(d, 88, 3)
        o['arrow'] = I(d, 118)
    return o

def read(path):
    b = open(path, 'rb').read()
    settings, views, objects = {}, [], []
    for c, t, d in records(b):
        if (c, t) == (1, 200):
            mask = int.from_bytes(d[10:42], 'little')
            settings = dict(active_level=U(d, 4), unit=UNITS[U(d, 6)] if U(d, 6) < 6 else U(d, 6),
                            shown=[i + 1 for i in range(256) if mask >> i & 1],
                            groups=[S(d[o:o + 9]) for o in range(250, 295, 9) if d[o]],
                            xforms=d[5665] if len(d) > 5665 else None)
        elif (c, t) == (5, 129):
            views.append((U(d, 12), F(d, 72, 9), S(d[146:146 + U(d, 144)])))
        elif c in (2, 3, 4):
            objects.append(obj(c, t, d))
    return settings, views, objects

if __name__ == '__main__':
    for p in sys.argv[1:]:
        s, v, o = read(p)
        print('==', p, s, 'views', [n for n, *_ in v])
        for e in o:
            e = dict(e)
            e.pop('end', None)
            if 'lines' in e:
                e['lines'] = '%d, first %s' % (len(e['lines']), e['lines'][0])
            print('  ', e.pop('kind'), ' '.join('%s=%s' % kv for kv in e.items()))
