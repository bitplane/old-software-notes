#!/usr/bin/env python3
"""Object records of a Design Your Own Home: Interiors drawing (ProDOS $C5 / aux $C004).
usage: interiors.py [-a] FILE...    ($C004 drawings; $C002 custom objects, name ending C002) header, then one line per object (a ready-made piece = one group of shapes);
-a lists every record instead. The stored QuickDraw II picture is read by dyoh.py. See format.md."""
import sys, struct
TYPES = {1: 'line', 2: 'double line', 3: 'rectangle', 4: 'rounded rectangle', 5: 'oval', 6: 'arc', 7: 'polygon', 8: 'freehand', 11: 'text'}
VIEWS = {0: 'plan', 1: 'back', 2: 'front', 3: 'right end', 4: 'left end', 5: 'finishing tools'}   # names as in the sister program
KEYS = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', [234, 66, 330, 354, 306, 246, 312, 18, 366, 216, 162, 252, 378, 198,
                                                258, 390, 462, 270, 276, 144, 90, 108, 438, 342, 0, 42]))
word = lambda d, a: struct.unpack('<H', d[a:a+2])[0]

def records(d, p=None):
    """records start right after the picture; 196 bytes each, a polygon or freehand shape is followed by its
    QuickDraw polygon (size word, bounds, points)"""
    if p is None:
        p = 0x10C + struct.unpack('<I', d[0x108:0x10C])[0]
    out = []
    while p + 196 <= len(d):
        at, r = p, d[p:p+196]; p += 196
        o = {'at': at, 'type': word(r, 8), 'box': struct.unpack('<4h', r[18:26]), 'fill': r[26:58], 'pen': r[58:90],
             'pw': word(r, 94), 'ph': word(r, 96), 'group': word(r, 98), 'count': word(r, 100),
             'start': struct.unpack('<h', r[102:104])[0], 'sweep': struct.unpack('<h', r[104:106])[0],
             'filled': r[106], 'lock': r[108], 'item': word(r, 133), 'height': word(r, 135)}
        if o['type'] in (7, 8):
            n = word(d, p)
            o['bounds'] = struct.unpack('<4h', d[p+2:p+10])
            o['points'] = [struct.unpack('<2h', d[i:i+4]) for i in range(p+10, p+n, 4)]    # v, h
            p += n
        if o['type'] == 11:
            o['font'], o['style'], o['size'] = word(r, 141), r[143], r[144]
            o['text'] = r[146:146+r[145]].decode('mac_roman')
        out.append(o)
    return out, p == len(d)

def pat(b):
    return 'colour %X' % (b[0] & 15) if len(set(b)) == 1 and b[0] >> 4 == b[0] & 15 else b[:8].hex()

def objects(d, p=None):
    rs, _ = records(d, p)
    i = 0
    while i < len(rs):
        n = max(rs[i]['count'], 1) if rs[i]['group'] else 1
        yield rs[i:i+n]; i += n

def union(m):
    b = [o['box'] for o in m]
    return (min(min(x[0], x[2]) for x in b), min(min(x[1], x[3]) for x in b),
            max(max(x[0], x[2]) for x in b), max(max(x[1], x[3]) for x in b))

def line(o):
    s = '%-17s v1,h1,v2,h2 %s  fill %s  pen %s %dx%d' % (TYPES.get(o['type'], 'type %d' % o['type']), o['box'],
                                                         pat(o['fill']), pat(o['pen']), o['pw'], o['ph'])
    if o['filled']: s += ' filled'
    if o['lock']: s += ' locked'
    if o['type'] == 6: s += ' start %d sweep %d' % (o['start'], o['sweep'])
    if 'points' in o: s += ' points(v,h) %s' % o['points']
    if 'text' in o: s += ' font $%04X style %d size %d %r' % (o['font'], o['style'], o['size'], o['text'])
    return s

def main():
    every = '-a' in sys.argv
    names = {v: k for k, v in KEYS.items()}
    for path in [a for a in sys.argv[1:] if a != '-a']:
        d = open(path, 'rb').read()
        custom = 0 if path.upper().endswith('C002') else None      # a custom-object file is records only
        rs, ok = records(d, custom)
        print('==', path.split('/')[-1], len(d), 'bytes,', len(rs), 'records', '' if ok else '(DOES NOT END ON A RECORD)')
        if custom is None:
            print('  palette $0RGB:', ' '.join('%03X' % word(d, i) for i in range(0x1E, 0x3E, 2)))
            print('  scale 1/%d" = 1\'  view %s  room height %d in' % ({3: 4, 2: 8}.get(word(d, 8), 0), VIEWS.get(word(d, 0xA8), word(d, 0xA8)), word(d, 0xAA)))
        for m in objects(d, custom):
            f = m[0]
            if every:
                for o in m: print('  $%04X group %d %s' % (o['at'], o['group'], line(o)))
            elif not f['group']:
                print('  ' + line(f))
            else:
                key = names.get(f['item'])
                print('  group %d of %d shapes  v1,h1,v2,h2 %s  item %d%s  height %d in%s' % (f['group'], len(m), union(m), f['item'],
                      ' (key %s)' % key if key else '', f['height'], '  locked' if f['lock'] else ''))

if __name__ == '__main__':
    main()
