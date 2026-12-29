#!/usr/bin/env python3
"""radcad.py FILE... - reads Rad CAD 1.01 drawings (.CAD) and lists what is in them; -p also lists every point.
read(bytes) -> (width, height, objects, extra). Layout: notes/format.md"""
import struct, sys
KINDS = ('points', 'line', 'outline', '3D shape')

def one(b, o):
    if o + 74 > len(b): raise ValueError(f'object cut off at {o}')
    kind, change, n, per = struct.unpack_from('<4H', b, o)
    if o + 74 + 16 * n > len(b): raise ValueError(f'points cut off at {o}')
    return dict(off=o, size=74 + 16 * n, kind=kind, change=change, n=n, per=per,
                box=struct.unpack_from('<4h', b, o + 8), centre=struct.unpack_from('<4f', b, o + 16),
                axis_screen=struct.unpack_from('<4h', b, o + 32), axis=struct.unpack_from('<8f', b, o + 40),
                pair=struct.unpack_from('<H', b, o + 72)[0],
                points=[struct.unpack_from('<4f', b, o + 74 + 16 * i) for i in range(n)])

def read(b):
    """objects: the drawing as counted by the head, each with 'other' (its second state) or None.
    extra: whole records and bytes after them, which the program does not read"""
    width, height, count = struct.unpack_from('<3H', b, 0)
    o, objs = 6, []
    for _ in range(count):
        a = one(b, o); o += a['size']; a['other'] = None
        if a['pair']:
            a['other'] = one(b, o); o += a['other']['size']
        objs.append(a)
    return width, height, objs, b[o:]

def num(v): return f'{v:.3f}'.rstrip('0').rstrip('.')

def show(o, label, every):
    print(f"  {label} @{o['off']}: {KINDS[o['kind']] if o['kind'] < 4 else o['kind']}, change {o['change']}, "
          f"{o['n']} points" + (f" ({o['per']} a copy)" if o['kind'] == 3 else '') +
          f", box {o['box']}, centre {','.join(map(num, o['centre'][:3]))}" +
          (f", axis {o['axis_screen']} / {','.join(map(num, o['axis'][:3]))} to {','.join(map(num, o['axis'][4:7]))}" if o['kind'] == 3 else ''))
    p = o['points'] if every else o['points'][:8]
    print('      ' + ' '.join('(%s)' % ','.join(map(num, q[:3])) for q in p) + (' ...' if len(p) < o['n'] else ''))

if __name__ == '__main__':
    every = '-p' in sys.argv
    for f in [a for a in sys.argv[1:] if a != '-p']:
        b = open(f, 'rb').read()
        w, h, objs, extra = read(b)
        print(f"{f.rsplit('/', 1)[-1]}: {len(b)} bytes, screen {w}x{h}, {len(objs)} objects" + (f', {len(extra)} bytes after them' if extra else ''))
        for i, o in enumerate(objs):
            show(o, str(i), every)
            if o['other']: show(o['other'], f'{i} other state', every)
