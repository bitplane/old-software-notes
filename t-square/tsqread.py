#!/usr/bin/env python3
"""tsqread.py FILE... - reads T-Square 2.3 SS drawings (.DRW) and symbols (.SEG). See format.md.
parse(path) gives {'head': [45 numbers], 'objects': [...]}. Run with python3 -I."""
import sys, math

def mbf(b):
    """a Microsoft Binary Format single"""
    if b[3] == 0: return 0.0
    v = ((b[2] & 127 | 128) << 16 | b[1] << 8 | b[0]) / 2**24 * 2.0**(b[3] - 128)
    return -v if b[2] & 128 else v

KIND = {1: 'line', 2: 'circle', 3: 'arc', 4: 'part circle', 5: 'hatch', 6: 'symbol', 7: 'arrowhead', 8: 'text', 9: 'dimension', 10: 'node'}
R = lambda x: round(x, 4)

def floats(rec, n=4): return [R(mbf(rec[4 + 4*i:8 + 4*i])) for i in range(n)]

def text_of(b, p, o):
    """a text, whose first record is at byte p: fills o from it"""
    n = b[p + 2]; c = b[p + 3]
    o['font'] = (b[p + 1] - 1)//15; o['pen'] = (b[p + 1] - 1) % 15 + 1
    o['base'] = floats(b[p:p + 20]); o['top'] = floats(b[p + 20:p + 40])
    o['width'] = abs(R(mbf(b[p + 20:p + 24]))); o['height'] = abs(R(mbf(b[p + 40:p + 44])))
    o['text'] = b[p + 44:p + 44 + n].decode('cp437')
    x0, y0, x1, y1 = o['base']; tx, ty = o['top'][:2]
    a = math.atan2(y1 - y0, x1 - x0) if (x1, y1) != (x0, y0) else 0.0
    o['angle'] = R(math.degrees(a) % 360)
    u = (tx - x0)*math.cos(a) + (ty - y0)*math.sin(a); v = -(tx - x0)*math.sin(a) + (ty - y0)*math.cos(a)
    o['slant'] = R(math.degrees(math.atan2(u, v))) if v else 0.0

def parse(path):
    b = open(path, 'rb').read()
    head = [R(mbf(b[i:i + 4])) for i in range(0, 180, 4)]
    seg = path.lower().endswith('.seg')
    end = int(head[4]) + 1 if seg else int(head[0])      # first record that isn't used
    r = 10; objs = []
    while r < end and 20*r <= len(b):
        p = 20*(r - 1); q = b[p:p + 20]
        k = (q[0] - 1)//15; c = max(1, q[3])
        o = {'record': r, 'kind': KIND.get(k, k), 'level': (q[0] - 1) % 15 + 1}
        if q[1] and k != 6: o['pen'] = (q[1] - 1) % 15 + 1; o['linetype'] = (q[1] - 1)//15
        recs = [b[p + 20*j:p + 20*j + 20] for j in range(c)]
        if k == 1: o['from'], o['to'] = floats(q)[:2], floats(q)[2:]; o['mark'] = q[2]
        elif k == 2:
            o['centre'] = floats(recs[1])[:2]; o['radius'] = R(math.dist(o['centre'], floats(q)[:2]))
        elif k in (3, 4):
            o['centre'] = floats(recs[1])[:2]; o['start'], o['end'] = floats(q)[:2], floats(q)[2:]; o['second'] = floats(recs[1])[2:]
            o['radius'] = R(math.dist(o['centre'], o['start']))
            ang = lambda pt: R(math.degrees(math.atan2(pt[1] - o['centre'][1], pt[0] - o['centre'][0])) % 360)
            o['from_deg'], o['to_deg'] = ang(o['start']), ang(o['end'])
        elif k == 5:
            o['box'] = floats(q); o['outline'] = [floats(x) for x in recs[1:-1]]
            v = floats(recs[-1]); o['seed'] = v[:2]; o['spacing'], o['angle'] = v[2], v[3]
        elif k == 6:
            o['at'] = floats(q)[:2]; o['scale'] = floats(q)[2:]; o['turn'] = (q[1]*100 + q[2])/10
            o['name'] = recs[1][:4].decode('cp437').strip(); o['box'] = floats(recs[1]); o['snap'] = [floats(x) for x in recs[2:]]
        elif k == 7:
            o['at'] = floats(q)[:2]; o['scale'] = floats(q)[2:]; o['angle'] = R(mbf(recs[1][:4]))
        elif k == 8: text_of(b, p, o)
        elif k == 9:
            o['arrow'] = q[2]; o['line'] = floats(q)
            if c > 1:
                t = {}; text_of(b, p + 20, t); o['figure'] = t
        elif k == 10: o['at'] = floats(q)[:2]
        objs.append(o); r += c
    return {'head': head, 'objects': objs, 'size': len(b), 'end': end}

if __name__ == '__main__':
    for f in sys.argv[1:]:
        d = parse(f); H = d['head']
        print('==', f, d['size'], 'bytes' if f.lower().endswith('.seg') else 'bytes; sheet %d, scale 1:%g, origin %g,%g' % (H[1], H[32], H[35], H[36]))
        for o in d['objects']: print('  ', o)
