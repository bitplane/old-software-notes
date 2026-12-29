#!/usr/bin/env python3
"""readtcd.py FILE...: list the drawing elements of a Technobox CAD4 .TCD file (see ../format.md)."""
import struct, sys

NAMES = {2: 'line', 3: 'circle/arc', 4: 'ellipse/arc', 12: 'text'}

def records(d):
    """Element records are [type][2][u16 length][pen*8+style][0]...; take the run that ends exactly at EOF or longest."""
    i = 0
    while i + 10 <= len(d):
        n = struct.unpack_from('<H', d, i + 2)[0]
        if d[i + 1] in (1, 2) and d[i + 5] == 0 and 0 <= d[i + 4] >> 3 <= 8 and 1 <= d[i + 4] & 7 <= 6 and d[i + 6:i + 9] in (b'\x00\x01\x00', b'\x01\x00\x00') and 46 <= n <= len(d) - i:
            yield i, d[i], d[i:i + n]
            i += n
        else:
            i += 1

def main():
    for f in sys.argv[1:]:
        d = open(f, 'rb').read()
        print(f, len(d), 'bytes')
        for off, t, r in records(d):
            bbox = struct.unpack_from('<4d', r, 10)
            index = struct.unpack_from('<I', r, 42)[0]
            body = r[46:]
            if t == 12:
                v = struct.unpack_from('<5d', body)
                geo = 'x=%g y=%g angle=%g spacing=%g width=%g' % v + ' height=%g tail=%s' % (
                    struct.unpack_from('<d', body, 40)[0], body[48:].hex()) if len(body) >= 48 else body.hex()
            elif len(body) % 8 == 0:
                geo = ' '.join('%g' % round(v, 4) for v in struct.unpack('<%dd' % (len(body) // 8), body))
            else:
                geo = body.hex()
            print('  @%d %-11s len=%d pen=%d style=%d head=%s n=%d box=%s | %s' % (off, NAMES.get(t, 'type %d' % t), len(r), r[4] >> 3, r[4] & 7,
                  r[4:10].hex(), index, ','.join('%g' % round(v, 2) for v in bbox), geo))

main()
