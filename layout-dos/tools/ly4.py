#!/usr/bin/env python3
"""Reader for LayOut .LY4 (4.0) and .LY3 (3.0) plan files.  ly4.py FILE...  (--json for all of it)"""
import struct, sys, json
HDR, REC = 128, 2448
RATIO = {0: 'Full', 1: 'Double', 2: 'Quad', 3: 'Half', 4: 'Quarter'}
INDEX = {0: 'Tick marks', 1: 'Tick marks', 2: 'Grid lines', 3: 'not drawn'}
BORDER = {0: 'Walls', 1: 'Walls', 2: 'Edges', 3: 'none'}
ANGLE = {0: 0, 32: 0, 1: 30, 2: 45, 3: 60}

def text(b):
    return b.replace(b'\0', b' ').decode('cp437').rstrip()

def rect(b):
    w, h, x, y = struct.unpack('<4h', b)
    return None if y == -256 and not (w or h or x) else (w, h, x, y)

def read(data):
    if len(data) < HDR or (len(data) - HDR) % REC:
        raise ValueError('not 128 + n * 2448 bytes')
    count = struct.unpack_from('<H', data, 30)[0]
    cols, p = [], 32
    for i in range(6):
        size, kind = data[98 + 2 * i], chr(data[99 + 2 * i] or ord('C'))  # 0 in a plan never reopened
        cols.append({'size': size, 'type': kind, 'title': text(data[p:p + size])})
        p += size
    plan = {'title': text(data[:30]), 'sheet_count': count, 'columns': cols,
            'printer': data[110], 'video': data[111], 'sheets': []}
    for n in range((len(data) - HDR) // REC):
        s = data[HDR + n * REC:HDR + (n + 1) * REC]
        length, width = struct.unpack_from('<2h', s, 28)
        sh = {'name': text(s[:20]), 'units': text(s[20:28]), 'length': length, 'width': width,
              'interval': s[32], 'index': INDEX.get(s[33], s[33]), 'ratio': RATIO.get(s[34], s[34]),
              'border': BORDER.get(s[35], s[35]), 'doors': [], 'windows': [], 'blocks': []}
        for i in range(12):
            r = rect(s[36 + 8 * i:44 + 8 * i])
            if r is None or not (r[0] or r[1]):
                continue
            w, h, x, y = r
            if w == 2 and x in (-2, length):  # 2 thick, on or just outside a side wall
                wall, pos, size = ('Left' if x < 0 else 'Right'), y, h
            else:
                wall, pos, size = ('Top' if y < 0 else 'Bottom'), x, w
            sh['doors' if i < 6 else 'windows'].append({'number': i % 6 + 1, 'wall': wall, 'position': pos, 'size': size})
        for i in range(26):
            r = rect(s[132 + 8 * i:140 + 8 * i])
            name = s[340 + 15 * i:354 + 15 * i]
            inv = s[730 + 66 * i:796 + 66 * i]
            items, p = [], 0
            for c in cols:
                items.append(text(inv[p:p + c['size']]).strip()); p += c['size']
            if r is None and not text(name) and not any(items):
                continue
            w, h, x, y = r or (0, 0, None, None)
            if y == -256:  # size typed, position never set
                x = y = None
            sh['blocks'].append({'letter': chr(65 + i), 'name': text(name), 'length': w, 'width': h,
                                 'right': x, 'down': y, 'angle': ANGLE.get(s[354 + 15 * i], s[354 + 15 * i]),
                                 'inventory': items})
        plan['sheets'].append(sh)
    return plan

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--json']
    for f in args:
        p = read(open(f, 'rb').read())
        if '--json' in sys.argv:
            print(json.dumps(p, indent=1)); continue
        print(f"{f.split('/')[-1]}: {p['title']!r}, {p['sheet_count']} sheets ({len(p['sheets'])} records), printer {p['printer']}, video {p['video']}")
        print('  columns:', ', '.join(f"{c['title']}:{c['size']}{c['type']}" for c in p['columns']))
        for n, s in enumerate(p['sheets'], 1):
            print(f"  {n}. {s['name']!r} {s['length']}x{s['width']} {s['units']}, {s['ratio']}, {s['index']} {s['interval']}, {s['border']}")
            for k in ('doors', 'windows'):
                if s[k]:
                    print('     ' + k + ': ' + '; '.join(f"{d['number']} {d['wall']} {d['position']} {d['size']}" for d in s[k]))
            for b in s['blocks']:
                at = 'not placed' if b['right'] is None else 'at {right},{down}'.format(**b)
                print('     {letter} {name!r} {length}x{width} '.format(**b) + at + ' {angle} deg'.format(**b),
                      '|'.join(b['inventory']).rstrip('|'))
