#!/usr/bin/env python3
"""read_fcadd.py FILE...  - list the records of a First CADD .DWG / .CMP: Atari ST or converted-to-PC form."""
import struct, sys
NAMES = {1: 'point', 2: 'line', 3: 'rectangle', 4: 'polygon', 10: 'circle', 11: 'arc', 12: 'ellipse', 13: 'curve',
         20: 'glyph-def', 21: 'glyph-end', 22: 'char', 30: 'component-def', 31: 'component-end', 32: 'component-place'}

def ffp(b):
    """Motorola Fast Floating Point: 24-bit mantissa, then sign bit and excess-64 exponent."""
    m, e = int.from_bytes(b[:3], 'big'), b[3]
    if not m:
        return 0.0
    return (-1 if e & 0x80 else 1) * m / 2**24 * 2.0**((e & 0x7f) - 64)

def records(data):
    # PC form: counts and indices little-endian, floats IEEE. The first entity's count tells them apart.
    pc = len(data) >= 10 and data[8] != 0 and data[9] == 0
    word = lambda b: int.from_bytes(b, 'little' if pc else 'big')
    num = (lambda b: struct.unpack('<f', b)[0]) if pc else ffp
    at = 0
    while at + 10 <= len(data):
        head = data[at:at + 10]
        at += 10
        if head[:2] == b'\xff\xff':
            return
        kind, n = head[2], word(head[8:10])
        body = [data[at + 10 * i:at + 10 * i + 10] for i in range(n)]
        if head[:2] != b'\0\0' or at + 10 * n > len(data):
            raise ValueError('bad record at %d' % (at - 10))
        at += 10 * n
        attr = dict(layer=head[3], member=head[4], colour=head[5], linetype=head[6], t=head[7])
        points, raw = [], []
        for r in body:
            if 1 <= word(r[:2]) <= n and kind not in (20, 22, 24, 30, 32):
                points.append((round(num(r[2:6]), 6), round(num(r[6:10]), 6)))
            else:
                raw.append(r.hex())
        if kind in (22, 24, 32) and n >= 3:   # insertion point, scale, (rotation, 0), name
            for r in body[:3]:
                points.append((round(num(r[2:6]), 6), round(num(r[6:10]), 6)))
            raw = [r.hex() for r in body[3:]]
        yield NAMES.get(kind, 'type %d' % kind), attr, points, raw

for path in sys.argv[1:]:
    data = open(path, 'rb').read()
    print('==', path.rsplit('/', 1)[-1], len(data), 'bytes')
    for name, attr, points, raw in records(data):
        print(name, ' '.join('%s=%d' % kv for kv in attr.items() if kv[1]), points or '', ' '.join(raw))
