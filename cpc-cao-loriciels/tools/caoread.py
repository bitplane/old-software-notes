#!/usr/bin/env python3
"""caoread.py FILE [-s]  - read a C.A.O. (Loriciels, Amstrad CPC) drawing: an AMSDOS binary of 19050 bytes (5 cells).
FILE may have the 128-byte AMSDOS header or not. -s also prints the cached screen coordinates."""
import sys, struct
def number(b):
    """3-byte float: sign bit and 7-bit two's-complement exponent, then a 16-bit mantissa 0.mmmm (big-endian)"""
    m = b[1] << 8 | b[2]
    if not m: return 0.0
    e = b[0] & 0x7f
    if e >= 64: e -= 128
    return (-1 if b[0] & 0x80 else 1) * m / 65536 * 2.0 ** e
def read(path):
    d = open(path, 'rb').read()
    if len(d) >= 19050 + 128: d = d[128:]
    d = d[:19050]
    if len(d) != 19050: raise ValueError('not a C.A.O. drawing')
    cells = []
    for c in range(5):
        b = d[c * 3810:(c + 1) * 3810]; n = min(b[0], 200)
        col = [[number(b[9 + 600 * k + 3 * i:12 + 600 * k + 3 * i]) for i in range(n)] for k in range(5)]
        links = [(i, j) for i in range(n) for j in b[3009 + 4 * i:3013 + 4 * i] if j < n]
        cells.append({'window': struct.unpack('<4H', b[1:9]), 'pen': b[3809],
                      'screen': list(zip(col[0], col[1])), 'nodes': list(zip(col[2], col[3], col[4])), 'links': links})
    return cells
if __name__ == '__main__':
    for c, cell in enumerate(read(sys.argv[1])):
        print('cell %d: %d nodes, %d links, window %s, pen byte %d' % (c, len(cell['nodes']), len(cell['links']), cell['window'], cell['pen']))
        for i, p in enumerate(cell['nodes']):
            print('  node %3d  X %.6g  Y %.6g  Z %.6g' % ((i + 1,) + p), '  screen %.6g %.6g' % cell['screen'][i] if '-s' in sys.argv else '')
        if cell['links']: print('  links', ' '.join('%d-%d' % (i + 1, j + 1) for i, j in cell['links']))
