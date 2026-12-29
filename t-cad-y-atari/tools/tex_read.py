#!/usr/bin/env python3
"""tex_read.py FILE... : reads T-CAD-Y .TEX / .PEX (picture) and .POL (polygon) files. With -o DIR writes a PNG of each picture."""
import os, struct, sys, zlib, collections

def picture(data):
    """GFA BASIC GET block: words width-1, height-1, planes; then ST screen words, the planes interleaved per 16 pixels.
    Returns width, height, rows of colour numbers, unused trailing byte count."""
    w, h, planes = struct.unpack('>3H', data[:6]); w += 1; h += 1
    words = (w + 15) // 16
    size = words * planes * 2 * h
    if len(data) < 6 + size: raise ValueError('file is too short for %dx%d, %d planes' % (w, h, planes))
    rows, p = [], 6
    for _ in range(h):
        row = []
        for _ in range(words):
            pl = struct.unpack('>%dH' % planes, data[p:p + 2 * planes]); p += 2 * planes
            row += [sum((pl[k] >> (15 - b) & 1) << k for k in range(planes)) for b in range(16)]
        rows.append(row[:w])
    return w, h, rows, len(data) - 6 - size

def polygon(data):
    """.POL: one byte N, then 6 digits (XXXYYY, Atari screen pixels) per point, then CR LF. N + 2 points are stored:
    the first one twice, the rest, and a final 000000 (seen in one file)."""
    s = data[1:].rstrip(b'\r\n').decode('ascii')
    return data[0], [(int(s[i:i + 3]), int(s[i + 3:i + 6])) for i in range(0, len(s), 6)]

def png(path, w, rows, bg):
    raw = b''.join((b'\0' + bytes(255 if v == bg else 0 for v in r)) * 2 for r in rows)   # rows doubled: medium res
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>2I5B', w, 2 * len(rows), 8, 0, 0, 0, 0))
                           + chunk(b'IDAT', zlib.compress(raw)) + chunk(b'IEND', b''))

if __name__ == '__main__':
    args = sys.argv[1:]; out = None
    if args[:1] == ['-o']: out, args = args[1], args[2:]
    for f in args:
        data = open(f, 'rb').read(); name = os.path.basename(f)
        if name.upper().endswith('.POL'):
            print(name, 'polygon N=%d points=%s' % polygon(data)); continue
        w, h, rows, tail = picture(data)
        count = collections.Counter(v for r in rows for v in r)
        print(name, '%dx%d' % (w, h), 'colours', dict(count), 'trailing bytes', tail)
        if out: os.makedirs(out, exist_ok=True); png(os.path.join(out, name + '.png'), w, rows, count.most_common(1)[0][0])
