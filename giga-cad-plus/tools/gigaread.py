#!/usr/bin/env python3
"""gigaread.py FILE... - read the files of GIGA-CAD Plus (C64, 1986), taken off a D64 disk image.
Kind by the name: ob. object, ma. macro (part), tm. matrix, va. variable axis, pi./hv./fi. picture.
gigaread.py --png OUT.png FILE... draws picture files (hv. parts side by side)."""
import sys, os, re, struct

def lines(d, n, p=0):
    out = []
    for _ in range(n):
        e = d.index(b'\r', p); out.append(d[p:e]); p = e + 1
    return out, p

def xyz(d, p): return tuple(v / 16 for v in struct.unpack_from('<3h', d, p))

def read_ob(d):
    h, p = lines(d, 3); entries, points, parts = map(int, h)
    ent = [struct.unpack_from('<HB', d, p + 3 * i) for i in range(entries)]; p += 3 * entries
    pts = [xyz(d, p + 6 * i) for i in range(points + 1)]; p += 6 * (points + 1)
    starts = [s for s, _ in ent] + [points + 1]
    surf = [dict(hole=bool(f & 0x80), edges=bool(f & 0x40), part=f & 0x3f, points=pts[starts[i]:starts[i + 1]])
            for i, (_, f) in enumerate(ent) if i]
    names, p = lines(d, parts, p) if parts else ([], p)
    return dict(surfaces=surf, parts=[n.decode('latin-1').rstrip() for n in names])

def read_ma(d):
    h, p = lines(d, 2); surf = []
    while d[p] != 0xFF:
        f, n = d[p], d[p + 1]; p += 2
        surf.append(dict(flag=f, points=[xyz(d, p + 6 * i) for i in range(n)])); p += 6 * n
    return dict(count=int(h[0]), name=h[1].decode('latin-1').rstrip(), surfaces=surf, rest=len(d) - p - 1)

def numbers(d): return [float(s) for s in d.split(b'\r') if s.strip()]

def read_tm(d):
    v = numbers(d); return dict(matrix=[v[0:4], v[4:8], v[8:12]])   # new = M * (x, y, z, 1), z down

def read_va(d):
    v = numbers(d); return dict(matrix=[v[0:4], v[4:8], v[8:12]], ends=[tuple(v[12:15]), tuple(v[15:18])])

def read_pic(d):
    """PRG: load address $2000, then a C64 hires bitmap. pi./hv.: 8192 bytes, 320x200 (the last 192 unused);
    fi.: 1920 bytes, 160x96."""
    addr = struct.unpack_from('<H', d)[0]; b = d[2:]
    w, h = (160, 96) if len(b) == 1920 else (320, 200)
    px = bytearray(w * h)
    for cy in range(h // 8):
        for cx in range(w // 8):
            for row in range(8):
                v = b[(cy * (w // 8) + cx) * 8 + row]
                for k in range(8):
                    px[(cy * 8 + row) * w + cx * 8 + k] = 0 if v & (0x80 >> k) else 255
    return dict(address=addr, size=(w, h), pixels=bytes(px), black=px.count(0))

def read(path):
    d = open(path, 'rb').read(); kind = os.path.basename(path)[:2]
    return kind, {'ob': read_ob, 'ma': read_ma, 'tm': read_tm, 'va': read_va, 'pi': read_pic, 'hv': read_pic,
                  'hz': read_pic, 'fi': read_pic}[kind](d)

if __name__ == '__main__':
    args = sys.argv[1:]; png = None
    if args[:1] == ['--png']: png, args = args[1], args[2:]
    ims = []
    for f in args:
        kind, o = read(f); name = os.path.basename(f)
        if kind == 'ob':
            print(name, '%d surfaces, parts %s' % (len(o['surfaces']), o['parts']))
            for i, s in enumerate(o['surfaces'], 1):
                print('  %d%s%s part %d' % (i, ' hole' if s['hole'] else '', ' edges' if s['edges'] else '', s['part']), s['points'])
        elif kind == 'ma': print(name, o['name'], len(o['surfaces']), 'surfaces,', o['count'], 'points', o['surfaces'][:2])
        elif kind in ('tm', 'va'): print(name, o)
        else:
            print(name, 'picture %dx%d at $%04X,' % (*o['size'], o['address']), o['black'], 'dots set')
            if png:
                from PIL import Image
                ims.append(Image.frombytes('L', o['size'], o['pixels']))
    if png and ims:
        from PIL import Image
        cols = 2 if len(ims) == 4 else len(ims); w, h = ims[0].size
        sheet = Image.new('L', (cols * w, (len(ims) + cols - 1) // cols * h), 128)
        for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * w, (i // cols) * h))
        sheet.convert('1').save(png)
