#!/usr/bin/env python3
"""Read a VersaCAD 5.3 .2D drawing.  python3 -I read2d.py FILE.2D [--svg OUT.svg]; a .2DL library is listed symbol by symbol.
Covers what the test drawings show (see ../format.md): lines, rectangles, circles/arcs/ellipses/polygons,
text, Bezier segments, points, symbols, hatch lines and linear and angular dimensions (lines and arc only;
arrowheads and slashes are reported, not drawn)."""
import math, struct, sys

def objects(path):
    d = open(path, 'rb').read()
    magic, ver, nhdr, nobj, nsym, nsymrec = struct.unpack_from('<6H', d, 0)
    if magic != 0x0800 or ver != 52:
        raise ValueError('not a .2D drawing of the kind known here')
    recs = [d[i * 128:(i + 1) * 128] for i in range(len(d) // 128)]
    objs = decodeall(recs[nhdr:nhdr + nobj])                 # nobj counts records, a long text takes two
    syms = {}                                                # record number of a definition -> it
    for i in range(nhdr + nobj, nhdr + nobj + nsym):
        r = recs[i]
        number, first, count = struct.unpack_from('<3H', r, 0x14)
        syms[i] = dict(library=cstr(r[2:11]), name=cstr(r[11:20]), number=number + 1,
                       members=decodeall(recs[first:first + count]))
    return objs, syms

def library(path):
    """A symbol library (.2DL) -> {box number: definition}."""
    d = open(path, 'rb').read()
    magic, ver, nhdr, nobj, end, nrec, boxes = struct.unpack_from('<7H', d, 0)
    if magic != 0x0800 or ver != 52 or nhdr or nobj:
        raise ValueError('not a .2DL library of the kind known here')
    recs = [d[i * 128:(i + 1) * 128] for i in range(len(d) // 128)]
    out = {}
    for i in range(4, 4 + boxes):                            # record 3 + n is box n; empty boxes are zero
        r = recs[i]
        if r[1] != 0x58:
            continue
        number, first, count = struct.unpack_from('<3H', r, 0x14)
        w, h, hx, hy = struct.unpack_from('<4d', r, 0x1a)
        out[number + 1] = dict(library=cstr(r[2:11]), name=cstr(r[11:20]), width=w, height=h, handle=(hx, hy),
                               members=decodeall(recs[first:first + count]))
    return out

def decodeall(recs):
    """Object records -> objects. A text of 30 characters or more has bit 7 set in its length byte and its
    characters in the next record (from byte 2; byte 1 is 0x44 there, not 0x64)."""
    out, i = [], 0
    while i < len(recs):
        o = decode(recs[i])
        i += 1
        if o['type'] == 4 and recs[i - 1][0x61] & 0x80 and i < len(recs):
            o['text'] = recs[i][2:2 + (recs[i - 1][0x61] & 0x7f)].decode('cp437')
            i += 1
        out.append(o)
    return out

def cstr(b):
    return b.split(b'\0')[0].decode('cp437')

def decode(r):
    dbl = lambda o: struct.unpack_from('<d', r, o)[0]
    word = struct.unpack_from('<H', r, 0x4e)[0]
    o = dict(type=word & 15, color=word >> 4, template=bool(r[1] & 1), level=r[2], density=r[3] & 15,
             arrow=bool(r[3] & 0x10), marker=bool(r[3] & 0x40), width=r[4], pen=r[5], style=r[7],
             name=cstr(r[0x44:0x4c]), ztop=struct.unpack_from('<f', r, 0x14)[0],
             zbottom=struct.unpack_from('<f', r, 0x18)[0], x=dbl(0x1c), y=dbl(0x24), angle=dbl(0x3c),
             handle=(dbl(0x2c), dbl(0x34)))
    t = o['type']
    if t in (1, 2):
        o.update(kind='line' if t == 1 else 'rectangle', dx=dbl(0x50), dy=dbl(0x58))
        if t == 1 and struct.unpack_from('<H', r, 0x60)[0]:
            o['hatch'] = struct.unpack_from('<H', r, 0x60)[0]   # hatch line set number
    elif t == 3:
        flags = struct.unpack_from('<I', r, 0x70)[0]
        o.update(kind='ellipse', rx=dbl(0x50), ry=dbl(0x58), start=dbl(0x60), end=dbl(0x68))
        if flags & 0x80000000:
            o.update(kind='polygon', sides=flags & 0xffff)
        else:
            o['clockwise'] = bool(flags & 0x40000000)
    elif t == 4:
        o.update(kind='text', w=dbl(0x50), h=dbl(0x58), font=r[0x60],
                 text=r[0x62:0x62 + r[0x61]].decode('cp437'))
    elif t == 5:                                             # linear dimension; its number is a text object
        flags = struct.unpack_from('<H', r, 0x78)[0]
        o.update(kind='dimension', dx=dbl(0x50), dy=dbl(0x58), depth=dbl(0x60), gap=dbl(0x68), middle=dbl(0x70),
                 axis='x' if flags & 0x8000 else 'y' if flags & 0x4000 else 'true', ext1=bool(flags & 0x2000),
                 ext2=bool(flags & 0x1000), broken=bool(flags & 0x800), outside=bool(flags & 0x400),
                 markers=flags >> 6 & 7)
    elif t == 9:                                             # angular dimension
        flags = struct.unpack_from('<H', r, 0x7c)[0]
        o.update(kind='angle', dx=dbl(0x50), dy=dbl(0x58), offset=dbl(0x60), reach=dbl(0x68),
                 sweep=struct.unpack_from('<f', r, 0x70)[0], textangle=struct.unpack_from('<f', r, 0x78)[0],
                 ext1=bool(flags & 0x8000), ext2=bool(flags & 0x4000), broken=bool(flags & 0x2000),
                 reverse=bool(flags & 0x100), markers=flags >> 9 & 7)
    elif t == 6:
        o.update(kind='bezier', d=[(dbl(a), dbl(a + 8)) for a in (0x50, 0x60, 0x70)])
    elif t == 7:
        o['kind'] = 'point'
    elif t == 8:                                             # symbol placed in the drawing
        o.update(kind='symbol', library=cstr(r[0x50:0x59]),
                 definition=struct.unpack_from('<H', r, 0x7b)[0], sx=dbl(0x6b), sy=dbl(0x73))
    else:
        o['kind'] = 'unknown type %d' % t
    return o

def turn(o, u, v):
    c, s = math.cos(o['angle']), math.sin(o['angle'])
    return (o['x'] + c * u - s * v, o['y'] + s * u + c * v)

def marker(o):
    """The + that the Marker option puts at the middle of a line, rectangle or closed shape."""
    k, r = o['kind'], 0.125
    if not o['marker'] or k not in ('line', 'rectangle', 'ellipse', 'polygon'):
        return []
    x, y = (o['x'] + o['dx'] / 2, o['y'] + o['dy'] / 2) if k == 'line' else \
           turn(o, o['dx'] / 2, o['dy'] / 2) if k == 'rectangle' else (o['x'], o['y'])
    return [[(x - r, y), (x + r, y)], [(x, y - r), (x, y + r)]]

def paths(o, syms):
    """Polylines, in drawing units (y up), that trace one object."""
    k = o['kind']
    if k == 'line':
        return [[(o['x'], o['y']), (o['x'] + o['dx'], o['y'] + o['dy'])]]
    if k == 'rectangle':
        w, h = o['dx'], o['dy']
        return [[turn(o, *p) for p in ((0, 0), (w, 0), (w, h), (0, h), (0, 0))]]
    if k == 'polygon':
        n = o['sides']
        return [[turn(o, o['rx'] * math.cos(2 * math.pi * i / n), o['ry'] * math.sin(2 * math.pi * i / n))
                 for i in range(n + 1)]]
    if k == 'ellipse':
        a, b = o['start'], o['end']
        if o['clockwise']:
            a, b = b, a
        span = (b - a) % (2 * math.pi) or 2 * math.pi        # counterclockwise from a to b
        return [[turn(o, o['rx'] * math.cos(a + span * i / 64), o['ry'] * math.sin(a + span * i / 64))
                 for i in range(65)]]
    if k == 'bezier':
        p = [(o['x'], o['y'])] + [(o['x'] + u, o['y'] + v) for u, v in o['d']]
        f = lambda t, i: sum(c * p[j][i] for j, c in
                             enumerate(((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)))
        return [[(f(i / 32, 0), f(i / 32, 1)) for i in range(33)]]
    if k == 'dimension':
        p1, p2 = (o['x'], o['y']), (o['x'] + o['dx'], o['y'] + o['dy'])
        d = o['depth']
        if o['axis'] == 'x':
            q1, q2 = (p1[0], p1[1] + d), (p2[0], p1[1] + d)
        elif o['axis'] == 'y':
            q1, q2 = (p1[0] + d, p1[1]), (p1[0] + d, p2[1])
        else:
            n = math.hypot(o['dx'], o['dy']) or 1
            q1, q2 = [(x - d * o['dy'] / n, y + d * o['dx'] / n) for x, y in (p1, p2)]
        out = [[p, q] for p, q, on in ((p1, q1, o['ext1']), (p2, q2, o['ext2'])) if on]
        if o['outside']:
            return out
        length = math.hypot(q2[0] - q1[0], q2[1] - q1[1])
        if o['broken'] and length > 2 * o['gap']:
            at = lambda s: (q1[0] + (q2[0] - q1[0]) * s / length, q1[1] + (q2[1] - q1[1]) * s / length)
            return out + [[q1, at(o['middle'] - o['gap'])], [at(o['middle'] + o['gap']), q2]]
        return out + [[q1, q2]]
    if k == 'angle':
        a, radius = o['angle'], o['offset'] + o['reach']
        vx, vy = o['x'] - o['reach'] * math.cos(a), o['y'] - o['reach'] * math.sin(a)
        on = lambda t: (vx + radius * math.cos(t), vy + radius * math.sin(t))
        start, span = a, o['sweep']
        if o['reverse']:
            start, span = a + o['sweep'], 2 * math.pi - o['sweep']
        out = [[on(start + span * i / 64) for i in range(65)]]
        if o['ext1']:
            out.append([(o['x'], o['y']), on(a)])
        if o['ext2']:
            out.append([turn(o, o['dx'], o['dy']), on(a + o['sweep'])])
        return out
    if k == 'point':
        x, y, r = o['x'], o['y'], 0.08
        if o['marker'] or o['arrow']:
            return [[(x - r, y), (x + r, y)], [(x, y - r), (x, y + r)]]
        return [[(x, y), (x + 0.03, y)]]
    if k == 'symbol':
        out = []
        for m in syms[o['definition']]['members']:
            out += [[turn(o, u * o['sx'], v * o['sy']) for u, v in p] for p in paths(m, syms)]
        return out
    return []

def svg(objs, syms, out):
    # the view of a new workfile at 800x600: 24 dots an inch, origin at dot (80, 531)
    X = lambda p: '%.1f,%.1f' % (80 + 24 * p[0], 531 - 24 * p[1])
    body = []
    for o in objs:
        dash = ' stroke-dasharray="1,3"' if o['template'] else ''
        body += ['<polyline stroke="white" fill="none" points="%s"%s/>' % (' '.join(map(X, p)), dash)
                 for p in paths(o, syms) + marker(o)]
        if o['kind'] == 'text':
            body.append('<text transform="translate(%s) rotate(%.2f)" font-size="%.1f" textLength="%.1f" '
                        'fill="white" stroke="none">%s</text>' % (X((o['x'], o['y'])), -math.degrees(o['angle']),
                        24 * o['h'] * 1.3, 24 * o['w'] * (1.5 * len(o['text']) - 0.5), o['text'].replace('&', '&amp;').replace('<', '&lt;')))
    open(out, 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600">'
                         '<rect width="800" height="600" fill="black"/>%s</svg>'
                         % ''.join(body))

if __name__ == '__main__':
    if sys.argv[1].lower().endswith('.2dl'):
        for n, d in library(sys.argv[1]).items():
            print('symbol %d "%s" box %g x %g handle %s' % (n, d['name'], d['width'], d['height'], d['handle']))
            for m in d['members']:
                print('  ' + ' '.join('%s=%s' % (k, round(v, 4) if isinstance(v, float) else v) for k, v in m.items()))
        sys.exit()
    objs, syms = objects(sys.argv[1])
    for o in objs:
        print(' '.join('%s=%s' % (k, round(v, 4) if isinstance(v, float) else v) for k, v in o.items()))
    for i, d in syms.items():
        print('definition at record %d: library %s, symbol %d "%s", %d objects'
              % (i, d['library'], d['number'], d['name'], len(d['members'])))
    if '--svg' in sys.argv:
        svg(objs, syms, sys.argv[sys.argv.index('--svg') + 1])
