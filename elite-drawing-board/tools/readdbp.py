#!/usr/bin/env python3
"""readdbp.py FILE.dbp|.mdp  -- list the objects in an Elite Drawing Board drawing (see ../format.md).
A compressed .dbp is an LHA archive; 7z on the PATH unpacks it. Run with python3 -I."""
import struct, subprocess, sys

TYPES = {0: 'container (group, imported picture)', 1: 'line', 2: 'rectangle', 3: 'rounded rectangle', 4: 'ellipse', 5: 'arc', 6: 'pie', 7: 'chord',
         8: 'polyline', 9: 'polygon', 10: 'text', 22: 'dimension line', 14: 'bezier'}
TWIP_PER_FOOT = 17280.0

def load(path):
    d = open(path, 'rb').read()
    if d[:4] != b'MDRP':
        d = subprocess.run(['7z', 'e', '-so', '--', path], capture_output=True, check=True).stdout
    if d[:4] != b'MDRP':
        raise ValueError('not a Drawing Board or MetaDraw file')
    return d

def props(d, i):
    """property list: u16 count, then u16 length, name, NUL, u16 VARIANT type, value"""
    n = struct.unpack_from('<H', d, i)[0]; i += 2; out = {}
    for _ in range(n):
        l = struct.unpack_from('<H', d, i)[0]; name = d[i+2:i+2+l].decode('latin1'); i += 3 + l
        vt = struct.unpack_from('<H', d, i)[0]; i += 2
        if vt in (2, 11): v = struct.unpack_from('<h', d, i)[0]; i += 2
        elif vt == 3: v = struct.unpack_from('<i', d, i)[0]; i += 4
        elif vt == 4: v = struct.unpack_from('<f', d, i)[0]; i += 4
        elif vt in (5, 7): v = struct.unpack_from('<d', d, i)[0]; i += 8
        elif vt == 17: v = d[i]; i += 1
        elif vt in (0, 1): v = None
        elif vt == 8:
            m = struct.unpack_from('<I', d, i)[0]; v = d[i+4:i+4+m].decode('utf-16le', 'replace'); i += 4 + m
        else: raise ValueError('VARIANT type %d' % vt)
        out[name] = v
    return out, i

def objects(d):
    """(type, offset, [x1,y1,x2,y2] in feet or None, properties, points) for records found by their LayerID list"""
    i = 0
    while True:
        i = d.find(b'\x07\x00LayerID\0', i + 1)
        if i < 0:
            return
        if not 0 < struct.unpack_from('<H', d, i - 2)[0] < 200:
            continue
        p = max(d.rfind(b'MD' + struct.pack('<H', t), max(0, i - 400), i) for t in TYPES)
        if p < 0:
            continue
        try:
            pr, end = props(d, i - 2)
        except (ValueError, struct.error):
            continue
        t = struct.unpack_from('<H', d, p + 2)[0]
        box = None
        if i - 2 - (p + 4) == 22:      # flags u32, x1, y1, x2, y2 (i32), u16
            box = [v / TWIP_PER_FOOT for v in struct.unpack_from('<4i', d, p + 8)]
        pts = []
        if t in (8, 9, 14) and box:    # 50 bytes of pen and brush, u16 8, u32 count, points from x1,y1
            q = end + 50
            if d[q:q+2] == b'\x08\x00':
                n = struct.unpack_from('<I', d, q + 2)[0]
                if n < 10000:
                    pts = [tuple(box[k] + struct.unpack_from('<i', d, q + 6 + 8*j + 4*k)[0] / TWIP_PER_FOOT for k in (0, 1))
                           for j in range(n)]
        if t == 10:                    # after the 50 bytes: x, y, u32, u16 length, the text
            m = d.find(b'\x05Arial', end)
            a = d[end + 40:m if m > 0 else end + 120]
            for k in range(len(a) - 2):
                n = struct.unpack_from('<H', a, k)[0]
                if 0 < n <= len(a) - k - 2 and all(32 <= c < 127 for c in a[k+2:k+2+n]) and n > 1:
                    pr = dict(pr, TEXT=a[k+2:k+2+n].decode()); break
        yield t, p, box, pr, pts

def main():
    for t, p, box, pr, pts in objects(load(sys.argv[1])):
        keep = {k: v for k, v in pr.items() if v not in (0, '', None)}
        print('%-18s at %#x' % (TYPES[t], p), 'box(ft)=' + ','.join('%.3f' % v for v in box) if box else '', keep,
              'points=' + str([(round(a, 3), round(b, 3)) for a, b in pts]) if pts else '')

if __name__ == '__main__':
    main()
