#!/usr/bin/env python3
"""readpix.py FILE.PIX... : list the elements of a DR Draw 1.0.1 (CP/M) picture. See ../format.md."""
import math
import sys

REC = 188
LINE = {1: 'solid', 2: 'long dash', 3: 'dots', 4: 'dash-dot', 5: 'dashes'}
MARKER = {1: '.', 2: '+', 3: '*', 4: 'o', 5: 'x'}
LETTERING = {1: 'machine', 2: 'simplex', 3: 'complex', 4: 'italic'}
HATCH = {1: 'vertical', 2: 'horizontal', 3: 'diagonal /', 4: 'diagonal \\', 5: 'square grid', 6: 'diagonal grid'}
NAMES = {1: 'line', 2: 'polygon', 3: 'arc', 4: 'text', 5: 'bar', 6: 'markers', 7: 'circle'}

def num(b):
    """4-byte float: bit 7 of byte 0 = sign, bits 0-6 = exponent (two's complement), then 24-bit mantissa 0.1xxx."""
    m = int.from_bytes(b[1:4], 'big')
    if not m:
        return 0.0
    e = b[0] & 0x7f
    if e >= 64:
        e -= 128
    return round((-1 if b[0] & 0x80 else 1) * m / 2**24 * 2.0**e, 4)

def word(b, o):
    return int.from_bytes(b[o:o+2], 'little')

def circle(a, b, c):
    """centre and radius through three points, or None"""
    (ax, ay), (bx, by), (cx, cy) = a, b, c
    d = 2 * (ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
    if abs(d) < 1e-9:
        return None
    s = [x*x + y*y for x, y in (a, b, c)]
    x = (s[0]*(by-cy) + s[1]*(cy-ay) + s[2]*(ay-by)) / d
    y = (s[0]*(cx-bx) + s[1]*(ax-cx) + s[2]*(bx-ax)) / d
    return x, y, math.hypot(ax-x, ay-y)

def arc_shape(el):
    """Only outline points are stored. Derive centre, radius and angles (degrees, anticlockwise from +x).
    A filled arc ends with two extra points: the centre, then the start point again."""
    p = el['points']
    el['shape'] = 'filled' if el['chunk'] == 2 else 'open'
    if el['chunk'] == 2 and len(p) > 4:
        p = p[:-2]
    el['curve_points'] = len(p)
    if len(p) < 3:
        return
    f = circle(p[0], p[len(p)//2], p[-1])
    if f:
        x, y, r = f
        ang = lambda q: round(math.degrees(math.atan2(q[1]-y, q[0]-x)) % 360, 1)
        el['derived'] = dict(centre=(round(x, 3), round(y, 3)), radius=round(r, 3), start=ang(p[0]), end=ang(p[-1]))

def header(data):
    """record 0: page layout, view windows (top, bottom, right, left), grid. See ../format.md."""
    h = data[:REC]
    four = lambda o: tuple(num(h[o+4*k:o+4+4*k]) for k in range(4))
    return dict(layout={'s': 'full', 'p': 'portrait', 'l': 'landscape'}.get(chr(h[26]), h[26]), view=four(43), page=four(59),
                grid=(num(h[75:79]), num(h[79:83])), grid_shown=h[91] == 1, snap=h[92] == 1)

def meaning(el):
    """what the style word (and, for fills, the index word) means"""
    s, i, t = el['style'], el['index'], el['type']
    if t == 'markers':
        return MARKER.get(s, '?')
    if t == 'text':
        return LETTERING.get(s, '?')
    if t == 'line' or (t in ('arc', 'circle') and el['chunk'] == 1):
        return LINE.get(s, '?')
    return {0: 'hollow', 1: 'solid', 2: 'dot pattern %d' % i, 3: HATCH.get(i, 'hatch %d' % i)}.get(s, '?')

def elements(data):
    n = len(data) // REC
    recs = [data[i*REC:(i+1)*REC] for i in range(n)]
    used = set()
    for i in range(1, n):
        r = recs[i]
        if i in used or r[0] not in NAMES:
            continue
        el = {'record': i, 'type': NAMES[r[0]], 'code': r[0],
              'box': dict(zip(('top', 'bottom', 'right', 'left'), (num(r[1+4*k:5+4*k]) for k in range(4)))),
              'index': word(r, 17), 'style': word(r, 19), 'colour': word(r, 21), 'points': []}
        j = i
        while True:
            r = recs[j]
            used.add(j)
            nxt, kind = word(r, 23), r[25]
            el.setdefault('chunk', kind)             # kind of the first record
            if kind in (1, 2, 3, 6, 7, 31):          # counted list of x,y
                if word(r, 26) > 20:                  # the program counted a 21st point but did not store it
                    el['lost_points'] = el.get('lost_points', 0) + word(r, 26) - 20
                for k in range(min(word(r, 26), 20)):
                    o = 28 + 8*k
                    el['points'].append((num(r[o:o+4]), num(r[o+4:o+8])))
            elif kind == 4:                          # text
                el['at'] = (num(r[30:34]), num(r[26:30]))
                el['direction'] = (num(r[34:38]), num(r[38:42]))
                el['height'] = num(r[42:46])
                el['text'] = r[47:47+r[46]].decode('latin1')
            elif kind == 5:                          # bar: top, bottom, right, left again
                pass
            else:
                el['unknown_chunk'] = kind
            if nxt == 0xffff or nxt >= n or nxt in used:
                break
            j = nxt
        el['means'] = meaning(el)
        if el['code'] == 3:
            arc_shape(el)
        yield el

if __name__ == '__main__':
    for f in sys.argv[1:]:
        data = open(f, 'rb').read()
        print('%s: %d bytes' % (f, len(data)))
        print('   header', ' '.join('%s=%s' % kv for kv in header(data).items()))
        for el in elements(data):
            p = el.pop('points')
            if len(p) > 6:
                el['points'] = '%d points, first %s' % (len(p), p[:2])
            elif p:
                el['points'] = p
            print('  ', ' '.join('%s=%s' % kv for kv in el.items()))
