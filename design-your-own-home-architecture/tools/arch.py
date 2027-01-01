#!/usr/bin/env python3
"""Reader for the files of Design Your Own Home: Architecture 2.5 (Abracadata, Apple IIGS), all little-endian.
usage: arch.py [-v] FILE...
The kind is taken from the ProDOS type in the file name (NAME#C5C000): $C000 drawing, $C002 custom objects,
$C003 clipboard, $C005 pattern set.  (Save Paint Files writes $C1 screens: see shr.py.)
Records, front-most object first.  -v also prints the fill and pen patterns of every record."""
import sys, struct
TYPES = {1: 'line', 2: 'wall', 3: 'rectangle', 4: 'rounded rectangle', 5: 'oval', 6: 'arc', 7: 'polygon',
         8: 'freehand', 9: 'stud run', 10: 'dimension', 11: 'text'}
GRIDSCALE = {0: '1/32"', 1: '1/16"', 2: '1/8"', 3: '1/4"', 4: '1/2"', 5: '1"'}     # codes 2, 3, 5 seen
word = lambda d, a: struct.unpack('<H', d[a:a+2])[0]

def extended(b):
    """Apple SANE 80-bit number"""
    m = struct.unpack('<Q', b[:8])[0]; e = word(b, 8)
    return (-1 if e >> 15 else 1) * m / 2**63 * 2**((e & 0x7fff) - 16383) if m else 0.0

def header(d):
    return {'metric': word(d, 0), 'show_grid': d[2], 'grid_choice': word(d, 4), 'scale_code': word(d, 8),
            'per_inch': extended(d[0x0A:0x14]), 'grid': extended(d[0x14:0x1E]),
            'palette': [word(d, i) for i in range(0x1E, 0x3E, 2)], 'page': (word(d, 0x4C), word(d, 0x4A)),
            'pages': (word(d, 0xA8), word(d, 0xAA)), 'picture': struct.unpack('<I', d[0xC8:0xCC])[0]}

def records(d, p):
    out = []
    while p + 196 <= len(d):
        r = d[p:p+196]; o = {'at': p, 'type': word(r, 8), 'box': struct.unpack('<4h', r[18:26]), 'fill': r[26:58],
             'pen': r[58:90], 'pw': word(r, 94), 'ph': word(r, 96), 'group': word(r, 98), 'count': word(r, 100),
             'start': struct.unpack('<h', r[102:104])[0], 'sweep': struct.unpack('<h', r[104:106])[0],
             'filled': r[106], 'lock': r[108]}
        p += 196
        if o['type'] in (7, 8):                   # followed by its QuickDraw polygon: size word, bounds, points
            n = word(d, p)
            o['points'] = [struct.unpack('<2h', d[i:i+4]) for i in range(p+10, p+n, 4)]    # v, h
            p += n
        if o['type'] == 9:
            o['spacing'], o['top'], o['side'], o['orient'] = word(r, 141), word(r, 143), word(r, 145), word(r, 147)
            o['length'] = extended(r[149:159])
        if o['type'] == 10:
            o['label'] = r[142:142+r[141]].decode('mac_roman')
        if o['type'] == 11:
            o['font'], o['style'], o['size'] = word(r, 141), r[143], r[144]
            o['text'] = r[146:146+r[145]].decode('mac_roman')
        out.append(o)
    return out, p == len(d)

def load(path):
    """-> (kind, header or None, records, ends exactly on a record)"""
    d = open(path, 'rb').read(); kind = path[-4:].upper()
    if kind == 'C005':
        return kind, None, [d[i:i+32] for i in range(0, len(d), 32)], len(d) % 32 == 0
    if kind in ('C002', 'C003'):
        return (kind, None) + records(d, 0)
    h = header(d)
    return (kind, h) + records(d, 0xCC + h['picture'])

def pat(b):
    return 'colour %X' % (b[0] & 15) if len(set(b)) == 1 and b[0] >> 4 == b[0] & 15 else b[:8].hex()

def line(o, verbose=False):
    s = '%-17s v1,h1,v2,h2 %s  fill %s  pen %s %dx%d' % (TYPES.get(o['type'], 'type %d' % o['type']), o['box'],
                                                         pat(o['fill']), pat(o['pen']), o['pw'], o['ph'])
    if o['filled']: s += ' filled'
    if o['lock']: s += ' locked'
    if o['group']: s += ' group %d' % o['group']
    if o['type'] == 6: s += ' start %d sweep %d' % (o['start'], o['sweep'])
    if 'points' in o: s += ' %d points(v,h) %s' % (len(o['points']), o['points'] if len(o['points']) < 9 else o['points'][:4] + ['...'])
    if 'spacing' in o: s += ' %d" on centre, board %d x %d inch x %g ft, orientation %d' % (o['spacing'], o['side'], o['top'], o['length'], o['orient'])
    if 'label' in o: s += ' label %r' % o['label']
    if 'text' in o: s += ' font $%04X style %d size %d %r' % (o['font'], o['style'], o['size'], o['text'])
    if verbose: s += '\n      fill ' + o['fill'].hex() + '\n      pen  ' + o['pen'].hex()
    return s

def main():
    verbose = '-v' in sys.argv
    for path in [a for a in sys.argv[1:] if a != '-v']:
        kind, h, rs, ok = load(path)
        print('==', path.split('/')[-1], '' if ok else '(DOES NOT END ON A RECORD)')
        if kind == 'C005':
            print('  %d patterns of 32 bytes' % len(rs))
            for i, p in enumerate(rs): print('  %2d %s' % (i, p.hex()))
            continue
        if h:
            print('  %s, scale code %d, %g %s per inch, grid %g (choice %d)%s, page %d x %d, %d x %d pages' % (
                'metric' if h['metric'] else 'feet-inches', h['scale_code'], h['per_inch'], 'cm' if h['metric'] else 'ft',
                h['grid'], h['grid_choice'], ' shown' if h['show_grid'] else '', *h['page'], *h['pages']))
            print('  palette $0RGB:', ' '.join('%03X' % c for c in h['palette']))
        print('  %d records' % len(rs))
        for o in rs: print('  ' + line(o, verbose))

if __name__ == '__main__':
    main()
