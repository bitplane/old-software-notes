#!/usr/bin/env python3
"""read_skd.py FILE... - first reader for AutoSketch 2.0 (Acorn) .SKD drawings. See ../format.md."""
import sys, struct
def read(path):
    d = open(path, 'rb').read()
    if not d.startswith(b'AutoSketch drawing database\r\n\x1a'): raise ValueError('not an SKD')
    u16 = lambda o: struct.unpack_from('<H', d, o)[0]
    u32 = lambda o: struct.unpack_from('<I', d, o)[0]
    fl = lambda o, n=1: [round(v, 4) for v in struct.unpack_from('<%df' % n, d, o)]
    out = {'limits': fl(0x40, 2) + fl(0x48, 2), 'ltscale': fl(0x50)[0], 'layer': u16(0x54), 'colour': u16(0x58), 'linetype': u16(0x5c), 'units': 'architectural' if u32(0x18c) else 'decimal', 'dec_digits': u32(0x190), 'arch_index': u32(0x194),
           'suffix': d[0x198:0x1a8].split(b'\0')[0].decode('latin-1'), 'entities': []}
    o = 0x2aa
    while o + 42 <= len(d):
        t = u16(o)
        e = {'type': t, 'at': hex(o), 'bbox': fl(o+4, 4), 'layer': u16(o+20), 'colour': u16(o+24), 'linetype': u16(o+28)}
        g = o + 38
        if t == 1: e['name'], e['pt'], n = 'point', fl(g, 2), 50
        elif t == 2: e['name'], e['pts'], n = 'line', fl(g, 4), 58
        elif t == 8: e['name'], e['centre_r'], n = 'circle', fl(g, 3), 54
        elif t == 9: e['name'], e['centre_r_a0_a1_rad'], n = 'arc', fl(g, 5), 62
        elif t == 4:
            c = u32(o+46); e['name'] = {1: 'polygon', 2: 'curve'}.get(u16(o+36), 'polyline')
            e['length'], e['pts'], n = fl(o+42)[0], fl(o+54, 2*c), 58 + 8*c
        elif t == 17:
            c = d[o+51]; e['name'], e['pts'], n = 'fill', fl(o+74, 2*c), 78 + 8*c
        elif t == 7:
            c = u32(o+154); e['name'], e['text'], n = 'text', d[o+158:o+158+c].decode('latin-1'), 162 + c
            e['insert'], e['end'] = fl(g, 2), fl(o+46, 2)
            e['height'], e['angle_rad'], e['width_factor'], e['oblique_rad'] = fl(o+54, 4)
            e['font'] = d[o+86:o+98].split(b'\0')[0].decode('latin-1')
        elif t == 6:
            j = d[o:o+354]; n = 354; e['name'] = 'dimension'
            raw = j[166:230].split(b'\0')[0]; e['text'] = raw.decode('latin-1') or None   # as shown, with suffix or inch mark
            e['text_angle_rad'], e['text_height'] = fl(o+154)[0], fl(o+158)[0]
            if e['text'] and not e['text'].endswith('%%d'):    # linear: horizontal, vertical or aligned
                e['p1'], e['p2'], e['line_at'] = fl(o+38, 2), fl(o+46, 2), fl(o+54, 2)
                e['ext1'], e['ext2'], e['dimline'] = fl(o+66, 4), fl(o+82, 4), fl(o+98, 4)
                e['arrow_barbs'], e['text_at'] = fl(o+114, 8), fl(o+146, 2)
            else:                                             # angular
                e['text_at'], e['angle_rad'] = fl(o+146, 2), fl(o+258)[0]
        elif t == 10: e['name'], n = 'group-begin', 50
        elif t == 5: e['name'], n = 'group-end', 42
        else: e['name'] = 'unknown'; out['entities'].append(e); break
        e['check'] = d[o+n-4:o+n].hex(); out['entities'].append(e); o += n
    out['left_over'] = len(d) - o
    return out
if __name__ == '__main__':
    for p in sys.argv[1:]:
        r = read(p)
        print(p.split('/')[-1], 'limits', r['limits'], 'left over', r['left_over'])
        for e in r['entities']:
            print('   ', e['name'], {k: v for k, v in e.items() if k not in ('name', 'type', 'at', 'bbox', 'check', 'length')})
