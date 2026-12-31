#!/usr/bin/env python3
"""dbdread.py FILE... - lists what is in MiniDraft .DBD drawings (header + records) and .BLK blocks (records only)."""
import struct, sys

def records(d, o):
    w = lambda n: struct.unpack_from('>%dh' % n, d, o)
    while o + 2 <= len(d):
        guide, t = d[o], d[o + 1]; o += 2
        g = ' guide' if guide else ''
        if t in (0,):                       # line
            v = w(4); o += 8; yield 'line%s %s,%s - %s,%s' % ((g,) + v) + ' attr ' + d[o:o+6].hex(); o += 6
        elif t in (1, 6):                   # circle, ellipse
            n = 3 if t == 1 else 4; v = w(n); o += 2*n; yield ('circle' if t == 1 else 'ellipse') + g + ' %s fill ' % (v,) + d[o:o+6].hex(); o += 6
        elif t in (2, 7):                   # arc, elliptical arc
            n = 5 if t == 2 else 6; v = w(n); o += 2*n; yield ('arc' if t == 2 else 'ellarc') + g + ' %s line ' % (v,) + d[o:o+6].hex(); o += 6
        elif t == 4:                        # box: x, y (lower left), width, height
            v = w(4); o += 8; yield 'box%s %s fill ' % (g, v) + d[o:o+6].hex(); o += 6
        elif t == 5:                        # polygon: 5 bytes fill, count byte, points
            a = d[o:o+5]; n = d[o+5]; o += 6; v = w(2*n); o += 4*n
            yield 'polygon%s %d points %s fill %s' % (g, n, list(zip(v[::2], v[1::2])), a.hex())
        elif t == 8:                        # polyline: 6 bytes line, count word, points
            a = d[o:o+6]; o += 6; n = w(1)[0]; o += 2; v = w(2*n); o += 4*n
            yield 'polyline%s %d points %s line %s' % (g, n, list(zip(v[::2], v[1::2])), a.hex())
        elif t == 3:                        # system text
            x, y = w(2); o += 4; a = d[o:o+6]; o += 6; n = d[o]; o += 1
            s = d[o:o+n].decode('cp437'); o += n; o += o & 1
            yield 'text%s %d,%d attr %s %r' % (g, x, y, a.hex(), s)
        elif t == 9:                        # vector text
            x, y, ang, size = w(4); o += 8; a = d[o:o+6]; o += 6; n = d[o]; o += 1
            s = d[o:o+n].decode('cp437'); o += n; o += o & 1
            yield 'vtext%s %d,%d angle %.1f size %d%% attr %s %r' % (g, x, y, ang/10, size, a.hex(), s)
        else:
            raise ValueError('unknown record type %d at %d' % (t, o - 2))

def read(path):
    d = open(path, 'rb').read(); out = []
    if d[:5].upper() == b'MINID':
        h = struct.unpack_from('>4hBB7H4B', d, 36)
        # word at 50: 1 landscape, 0 portrait; word at 58: printer pins per screen pixel (1:3=1, 1:2=2, 1:1=3; 9 pin 1:1=1)
        out.append('origin %d,%d screen %d,%d printer %d byte45 %d cols %d dots %d %s grid %d sheet %dx%dmm pins/pixel %d size-code %d bytes61-63 %d,%d,%d'
                   % (h[0], h[1], h[2], h[3], h[4], h[5], h[6], h[7], 'landscape' if h[8] else 'portrait', h[9], h[10], h[11], h[12], h[13], h[14], h[15], h[16]))
        o = 64
    else:
        o = 0
    return out + list(records(d, o))

if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        print('==', p.rsplit('/', 1)[-1])
        try:
            for line in read(p): print('  ' + line)
        except Exception as e:
            bad += 1; print('  ERROR', e)
    print('%d files, %d failed' % (len(sys.argv) - 1, bad))
