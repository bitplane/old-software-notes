#!/usr/bin/env python3
"""read_skd.py FILE... - reader for AutoSketch 2.0 (Acorn Archimedes) .SKD drawings. See ../format.md.
read(path) gives a dict: the settings kept in the file, and 'entities' in the file's order."""
import sys, struct
LINETYPES = 'solid dashed hidden center phantom dot dashdot border divide dots'.split()
START = 0x2aa
class Bad(ValueError): pass
def check(b):
    """the 32-bit value after the header's last part (0x24c-0x2a5) and after every record"""
    c = 0xbead
    for x in b: c = (((c << 1) & 0xffffffff) | ((c >> 15) & 1)) ^ x
    return c
def read(path):
    d = open(path, 'rb').read()
    if not d.startswith(b'AutoSketch drawing database\r\n\x1a'): raise Bad('not an SKD')
    if len(d) < START: raise Bad('too short')
    u16 = lambda o: struct.unpack_from('<H', d, o)[0]
    u32 = lambda o: struct.unpack_from('<I', d, o)[0]
    fl = lambda o, n=1: [round(v, 4) for v in struct.unpack_from('<%df' % n, d, o)]
    # doubles are in the ARM FPA order: each half little-endian, the high half first
    db = lambda o: round(struct.unpack('<d', d[o+4:o+8] + d[o:o+4])[0], 6)
    s = lambda o, n: d[o:o+n].split(b'\0')[0].decode('latin-1')
    out = {'count': u32(0x28), 'extents': fl(0x30, 4), 'limits': fl(0x40, 4), 'ltscale': fl(0x50)[0],
           'layer': u16(0x54), 'colour': u16(0x58), 'linetype': u16(0x5c),
           'text': {'angle_rad': db(0x64), 'height': db(0x6c), 'width_factor': db(0x74), 'oblique_rad': db(0x7c), 'font': s(0x204, 12)},
           'snap': [u16(0x90)] + fl(0x94, 2), 'grid': [u16(0x28e)] + fl(0x292, 2), 'ortho': u16(0x29a), 'coords': u16(0x2a2),
           'curve_segments': u16(0xa0), 'frame': u16(0xa4), 'attach': u16(0xa8), 'part_base': fl(0xb0, 2),
           'fillet': db(0x174), 'chamfer': [db(0x17c), db(0x184)],
           'units': 'architectural' if u32(0x18c) else 'decimal', 'dec_digits': u32(0x190), 'arch_index': u32(0x194), 'suffix': s(0x198, 4),
           'ring_array': {'items': u16(0x1a4), 'angle': db(0x1a8), 'rotate': u16(0x1b0), 'clockwise': u16(0x1b4), 'centre': [db(0x1b8), db(0x1c0)]},
           'box_array': {'rows': u16(0x1d0), 'columns': u16(0x1d4), 'row_distance': db(0x1d8), 'column_distance': db(0x1e0), 'baseline': db(0x1f0)},
           'hidden_layers': [n for n in range(1, 11) if not u16(0x29e) >> n & 1], 'check_ok': check(d[0x24c:0x2a6]) == u32(0x2a6), 'entities': []}
    o = START; depth = 0
    while o + 42 <= len(d):
        t = u16(o); g = o + 38
        e = {'type': t, 'at': hex(o), 'bbox': fl(o+4, 4), 'layer': u16(o+20), 'colour': u16(o+24), 'linetype': u16(o+28)}
        try:
            if t == 1: e['name'], e['pt'], n = 'point', fl(g, 2), 50
            elif t == 2: e['name'], e['pts'], n = 'line', fl(g, 4), 58
            elif t == 8: e['name'], e['centre_r'], n = 'circle', fl(g, 3), 54
            elif t == 9: e['name'], e['centre_r_a0_a1_rad'], n = 'arc', fl(g, 5), 62
            elif t == 4:
                c = u32(o+46); k = u16(o+36); e['name'] = {0: 'polyline', 1: 'polygon', 2: 'curve', 3: 'closed-curve'}.get(k, 'polyline?')
                e['length'], e['pts'], n = fl(o+42)[0], fl(o+54, 2*c), 58 + 8*c
            elif t == 17:
                c = d[o+51]; e['name'], e['pts'], n = 'fill', fl(o+74, 2*c), 78 + 8*c
            elif t == 7:
                c = u32(o+154); e['name'], e['text'], n = 'text', d[o+158:o+158+c].decode('latin-1'), 162 + c
                e['insert'], e['end'] = fl(g, 2), fl(o+46, 2)
                e['height'], e['angle_rad'], e['width_factor'], e['oblique_rad'] = fl(o+54, 4)
                e['font'] = s(o+86, 12)
            elif t == 6:
                n = 354; e['name'] = 'dimension'
                e['text'] = s(o+166, 20)                                   # as shown, with suffix or inch mark
                e['text_at'], e['text_angle_rad'], e['text_height'], e['font'] = fl(o+146, 2), fl(o+154)[0], fl(o+158)[0], s(o+274, 12)
                e['units'], e['digits'], e['angular'] = u16(o+266), u16(o+270), e['text'].endswith('%%d')   # +262 is 1 for angles but can hold anything in the others
                e['line_at'], e['dimline'], e['arrow_barbs'] = fl(o+54, 2), fl(o+98, 4), fl(o+114, 8)   # dimline = the two arrow tips
                if not e['angular']:                                       # horizontal, vertical or aligned
                    e['p1'], e['p2'], e['ext1'], e['ext2'] = fl(o+38, 2), fl(o+46, 2), fl(o+66, 4), fl(o+82, 4)
                else:
                    e['angle_rad'], e['line1'], e['line2'] = fl(o+258)[0], fl(o+186, 4), fl(o+202, 4)
                    e['arc1'], e['arc2'] = fl(o+222, 5), fl(o+242, 5)      # centre, radius, start, end: the two pieces beside the text
            elif t == 16:                                                  # a plot or clip box from Plot area
                e['name'], n = 'clip-box' if d[o+37] else 'plot-box', 90
                e['paper'], e['corners'] = [db(o+46), db(o+54)], fl(o+62, 4)
            elif t == 10: e['name'], e['members'], n = 'group-begin', u16(o+36), 50; depth += 1
            elif t == 5: e['name'], n = 'group-end', 42; depth -= 1
            else: e['name'] = 'unknown'; out['entities'].append(e); break
        except struct.error: raise Bad('record at %#x runs past the end' % o)
        if o + n > len(d): raise Bad('record at %#x runs past the end' % o)
        e['check_ok'] = check(d[o:o+n-4]) == u32(o+n-4); out['entities'].append(e); o += n
    out['left_over'] = len(d) - o
    return out
if __name__ == '__main__':
    for p in sys.argv[1:]:
        r = read(p)
        print(p.split('/')[-1], {k: v for k, v in r.items() if k != 'entities'})
        for e in r['entities']:
            print('   ', e['name'], {k: v for k, v in e.items() if k not in ('name', 'type', 'at', 'bbox', 'length')})
