#!/usr/bin/env python3
"""Reader for TigerCad 1.004 .tgc drawings.  usage: tgcread.py FILE.tgc ...   (see ../format.md)"""
import math, struct, sys

def read(path):
    d = open(path, 'rb').read()
    version, arrow, bullet, stamp = struct.unpack_from('<IddI', d, 0)
    if version != 1:
        raise ValueError(f'unknown version {version}')
    pos = 24

    def num(n=1):
        nonlocal pos
        v = struct.unpack_from(f'<{n}d', d, pos); pos += 8 * n
        return [round(x, 6) for x in v]

    def string():
        nonlocal pos
        n, = struct.unpack_from('<I', d, pos)
        if n > len(d) - pos - 4:
            raise ValueError('bad string length')
        s = d[pos + 4:pos + 4 + n].decode('cp1252'); pos += 4 + n
        return s

    def element(in_boundary=False):
        nonlocal pos
        start = pos
        kind, colour = struct.unpack_from('<II', d, start)
        if in_boundary:          # boundary elements count types from 1: 1 line, 2 arc
            kind -= 1
        dash, cap0, cap1, width = struct.unpack_from('<IIII', d, start + 11)
        flag = d[start + 27]
        hatch, nbound = struct.unpack_from('<II', d, start + 28)
        e = {'type': kind, 'colour': f'{colour:#010x}', 'dash': dash, 'start': cap0, 'end': cap1, 'width': width}
        pos = start + 36
        # an element that owns a region carries its boundary here, before its own geometry
        boundary = [element(True) for _ in range(nbound)] if flag == 1 else []
        if kind == 0:
            e['type'], e['line'] = 'line', num(4)
        elif kind == 1:
            cx, cy, r, a0, sweep = num(5)
            e.update(type='arc', centre=(cx, cy), radius=r, from_deg=round(math.degrees(a0), 4),
                     sweep_deg=round(math.degrees(sweep), 4))
        elif kind == 2:
            x, y, angle, height = num(4)
            e.update(type='text', at=(x, y), angle_deg=round(math.degrees(angle), 4), height=height, text=string())
        elif kind == 3:
            e['type'] = 'dimension'
            what = struct.unpack_from('<I', d, pos)[0]
            e['kind'] = {0: 'linear', 1: 'radius', 2: 'diameter', 3: 'angle'}.get(what, what)
            pos += 4
            e['label_at'] = tuple(num(2))
            e['added_text'] = string()
            # what it measures: a direction, a line and an arc, each with an element start that lacks the type word
            direction, = num(1)
            pos += 32
            x1, y1, x2, y2 = num(4)
            pos += 32
            cx, cy, r, a0, sweep = num(5)
            if what == 0:
                e.update(points=((x1, y1), (x2, y2)), direction_deg=round(math.degrees(direction), 4),
                         value=round(abs((x2 - x1) * math.cos(direction) + (y2 - y1) * math.sin(direction)), 6))
            elif what in (1, 2):
                e.update(centre=(cx, cy), value=r * what, from_deg=round(math.degrees(a0), 4),
                         sweep_deg=round(math.degrees(sweep), 4))
            else:
                e.update(centre=(cx, cy), radius=r, from_deg=round(math.degrees(a0), 4),
                         value=round(math.degrees(sweep), 4))
        else:
            raise ValueError(f'unknown element type {kind} at {start:#x}')
        if pos > len(d):
            raise ValueError('file ends inside an element')
        if boundary:
            e['region'] = {'hatch': {0: 'none', 1: 'left', 2: 'right'}.get(hatch, hatch), 'boundary': boundary}
        return e

    items = []
    while pos < len(d):
        items.append(element())
    return {'arrow_length': arrow, 'bullet_diameter': bullet, 'stamp': stamp, 'elements': items}

if __name__ == '__main__':
    for p in sys.argv[1:]:
        r = read(p)
        print(f"== {p.split('/')[-1]}: arrow {r['arrow_length']} bullet {r['bullet_diameter']} stamp {r['stamp']}, "
              f"{len(r['elements'])} elements")
        for e in r['elements'][:8]:
            if 'region' in e:
                e = dict(e, region=(e['region']['hatch'], len(e['region']['boundary'])))
            style = ''.join(f' {k}={e[k]}' for k in ('dash', 'start', 'end') if e[k]) + (f" width={e['width']}" if e['width'] != 1 else '')
            if e['colour'] != '0x00000000':
                style += ' colour=' + e['colour']
            print('  ', e['type'], {k: v for k, v in e.items() if k not in ('type', 'colour', 'dash', 'start', 'end', 'width')}, style)
