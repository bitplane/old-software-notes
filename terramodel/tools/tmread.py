#!/usr/bin/env python3
"""tmread.py FILE.pro ... : objects, layers and linetypes of a Terramodel project (DBVersion 9.00).
Usage: python3 -B -I tmread.py FILE.pro.  See ../format.md for the offsets. read(path) returns a dict."""
import re, struct, sys
UNDEF = -9.99e29
def u16(d, o): return struct.unpack_from('<H', d, o)[0]
def u32(d, o): return struct.unpack_from('<I', d, o)[0]
def f64(d, o): return struct.unpack_from('<d', d, o)[0]
def z(v): return None if v < -1e29 else v
def s(b): return b.split(b'\0')[0].decode('latin1')
TYPES = {0x02: 'point', 0x06: 'pline', 0x08: 'text', 0x0a: 'set', 0x14: 'blockref'}
SUB = {b'\x43\x01\x00\x10': 0x06, b'\x43\x01\x00\x30': 0x06, b'\x01\x08\x00\x00': 0x02, b'\x81\x10\x00\x00': 0x02,
       b'\x04\x02\x00\x00': 0x08, b'\x0a\x02\x00\x10': 0x14}

def header(d, o):
    """18 bytes: u32 record no, u8 flags, u8 type, u16 count, u16 group, u16 layer, u8 linetype (0 = SOLID), u8 colour, u32 0"""
    if o < 0 or o + 22 > len(d): return None
    rn, fl, ty, cnt, grp, lay = struct.unpack_from('<IBBHHH', d, o)
    if not (0 < rn < 5000 and fl & 0x40 and ty in TYPES and lay < 256 and d[o+12] < 64 and d[o+14:o+18] == b'\0\0\0\0'): return None
    return dict(rec=rn, flags=fl, kind=TYPES[ty], type=ty, count=cnt, group=grp, layer=lay, colour=d[o+13], linetype=d[o+12])

def body(d, o, h):
    b = o + 18; r = dict(h, at=o)
    if h['type'] == 0x06:
        r['splined'] = d[b+3] == 0x30; n = u16(d, b+8); r['name'] = d[b+10:b+10+n].decode('latin1')
        e = b + 10 + n + 8
        r['elev'] = z(f64(d, e)); v = e + 8; r['vertices'] = []
        for i in range(h['count']):
            x, y, rad, t = struct.unpack_from('<2dfH', d, v + 22*i)
            r['vertices'].append((y, x, rad, t))                    # north, east, radius, type: 1 plain, 5 curve, 4 B-spline, 6 Overhauser
    elif h['type'] == 0x02:
        r.update(e=f64(d, b+4), n=f64(d, b+12), z=z(f64(d, b+20)), pn=u32(d, b+28) & 0x00ffffff)
        r['name'] = d[b+34:b+34+u16(d, b+32)].decode('latin1') if d[b] == 0x81 else ''
    elif h['type'] == 0x08:
        r.update(e=f64(d, b+4), n=f64(d, b+12), z=z(f64(d, b+20)), height=struct.unpack_from('<f', d, b+28)[0],
                 text=d[b+60:b+60+h['count']].decode('latin1'))
    elif h['type'] == 0x0a:
        m = re.compile(rb'(?:[\s\S]{3}\x08){%d}' % h['count']).search(d, b+4, b+64)
        r['points'] = [u32(d, m.start()+4*i) & 0x00ffffff for i in range(h['count'])] if m and h['count'] else []
    elif h['type'] == 0x14:
        r.update(e=f64(d, b+4), n=f64(d, b+12), z=z(f64(d, b+20)), angle=f64(d, b+28),
                 sx=f64(d, b+52), sy=f64(d, b+60), sz=f64(d, b+68), block=s(d[b+80:b+112]))
    return r

def objects(d):
    seen = {}
    for m in re.finditer(b'|'.join(re.escape(k) for k in SUB) + rb'|\x05[\s\S]\x06\x00|\x05\x00\x02\x00', d):
        h = header(d, m.start() - 18)
        if not h: continue
        want = SUB.get(m[0], 0x0a)
        if h['type'] != want: continue
        seen[m.start() - 18] = body(d, m.start() - 18, h)
    return [seen[k] for k in sorted(seen)]

def layers(d):
    """entries of 50 bytes: name[16], u16 colour, u16 status (0x04 visible, 0x08 locked), u16 point colour"""
    m = re.search(rb'0\0{15}..(?:[\x20-\x2f]\0)..\0\0\0\0\xff{8}', d, re.S)
    out = []; o = m.start() if m else None
    while o is not None and d[o] and d[o+26:o+34] == b'\xff' * 8:
        st = u16(d, o+18)
        out.append(dict(name=s(d[o:o+16]), colour=u16(d, o+16), pcolour=u16(d, o+20), visible=bool(st & 4), locked=bool(st & 8)))
        o += 50
    return out

def linetypes(d):
    """table entries: ff ff, u16 number, f64 pattern length, u32 segments, name NUL; object byte = number - 1"""
    return {m[1][0] - 1: m[2].decode('latin1') for m in re.finditer(rb'\xff\xff([\x01-\x40])\0[\s\S]{8}[\s\S]\0\0\0([A-Z][A-Za-z0-9 _\'\.-]{2,}?)\0', d)}

def read(path):
    d = open(path, 'rb').read()
    if not d.startswith(b'TERRAMODEL Project File'): raise SystemExit(path + ': not a Terramodel project')
    return dict(version=s(d.split(b'\r\n')[0]), layers=layers(d), linetypes=linetypes(d), objects=objects(d))

def show(o):
    base = '  #%-4d %-8s layer %d colour %d%s' % (o['rec'], o['kind'], o['layer'], o['colour'],
           (' linetype #%d' % o['linetype'] if o['linetype'] else '') + (' group %d' % o['group'] if o['group'] else ''))
    zz = lambda v: '-' if v is None else '%.10g' % v
    if o['kind'] == 'point': return base + ' pn %d %s N%.10g E%.10g Z%s' % (o['pn'], o['name'], o['n'], o['e'], zz(o['z']))
    if o['kind'] == 'pline':
        return base + ' %s elev %s ' % (o['name'], zz(o['elev'])) + ' '.join('(%.10g,%.10g%s)' % (v[0], v[1], ' r%.6g' % v[2] if v[3] == 5 else ' t%d' % v[3] if v[3] != 1 else '') for v in o['vertices'])
    if o['kind'] == 'text': return base + ' "%s" N%.10g E%.10g height %g' % (o['text'], o['n'], o['e'], o['height'])
    if o['kind'] == 'set': return base + ' points %s' % o['points']
    return base + ' %s N%.10g E%.10g angle %g scale x%g y%g z%g' % (o['block'], o['n'], o['e'], o['angle'], o['sx'], o['sy'], o['sz'])

if __name__ == '__main__':
    for f in sys.argv[1:]:
        r = read(f)
        print(f.split('/')[-1], r['version'])
        print('  layers:', ', '.join('%s c%d%s%s' % (l['name'], l['colour'], '' if l['visible'] else ' hidden', ' locked' if l['locked'] else '') for l in r['layers']))
        print('  linetypes:', r['linetypes'])
        for o in r['objects']: print(show(o))
