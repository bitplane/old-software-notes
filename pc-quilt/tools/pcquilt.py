#!/usr/bin/env python3
"""Reader for the files of PCQuilt for Windows (demo, version 1.0). See ../format.md.

    python3 -I pcquilt.py FILE...                  list what is in each file
    python3 -I pcquilt.py --svg DIR FILE...        also draw blocks, borders and quilts as SVG
    ... --pal BLUES.PAL | --pal PCQWDEMO.EXE       where to take the 64 colours from

The files store colour numbers. The colours themselves are in a .PAL file or, for the default
palette, inside the program; without --pal made-up colours are used. Pattern fills (65 to 82)
are drawn as hatching.
"""
import colorsys, os, re, struct, sys

SIZE = 82                                     # bytes of one shape


def shape(b):
    w = struct.unpack('<41h', b)
    n = w[26]
    if not 0 <= n <= 10:
        raise ValueError('point count %d' % n)
    s = dict(points=list(zip(w[0:n], w[10:10 + n])), box=w[20:24],   # left, right, top, bottom
             colour=w[40], kind=w[38], flag=w[39], rgb=struct.unpack('<I', b[48:52])[0])
    if s['kind'] in (10, 11) and 1 <= s['rgb'] <= 4:                 # drunkard's path
        s['corner'] = s['rgb']
    return s


def block(d, o):
    """A block: word, shape count, grid, shapes. Returns (block, offset after it)."""
    first, n, grid = struct.unpack_from('<3h', d, o)
    end = o + 6 + SIZE * n
    if n < 0 or end > len(d):
        raise ValueError('bad block at %d' % o)
    return dict(first=first, grid=grid,
                shapes=[shape(d[p:p + SIZE]) for p in range(o + 6, end, SIZE)]), end


def read(path):
    d = open(path, 'rb').read()
    ext = path.rsplit('.', 1)[-1].lower()
    r = dict(type=ext)
    if re.fullmatch(r'pc\d+', ext):
        r['type'] = 'block'
        b, end = block(d, 0)
        r['blocks'] = [b]
    elif ext == 'lbr':
        count, end, r['blocks'] = struct.unpack_from('<h', d)[0], 2, []
        for _ in range(count):
            b, end = block(d, end)
            b['name'] = d[end:end + 13].decode('cp1252').rstrip(' \0')
            end += 13
            r['blocks'].append(b)
    elif ext == 'bdr':                         # side unit, top unit, corner
        end, r['blocks'] = 0, []
        for _ in range(3):
            b, end = block(d, end)
            r['blocks'].append(b)
    elif ext == 'qlt':
        h = struct.unpack_from('<8h', d)
        r.update(count=h[1], across=h[2], down=h[3], unknown=h[4:7])
        end = 16 + 6 * h[7]
        r['areas'] = [struct.unpack_from('<3h', d, 16 + 6 * i) for i in range(h[7])]
        blocks = []
        for _ in range(38 + h[1]):
            b, end = block(d, end)
            blocks.append(b)
        r['border'], r['blocks'] = blocks[:38], blocks[38:]     # blocks: row by row
    elif ext == 'pal':
        r['colours'] = palette(path)
        return r
    elif ext == 'fbq':                         # a Windows bitmap
        if d[:2] != b'BM':
            raise ValueError('not a bitmap')
        r['width'], r['height'], _, r['bits'] = struct.unpack_from('<iiHH', d, 18)
        return r
    else:
        raise ValueError('unknown file type')
    r['left_over'] = len(d) - end              # bytes after the last block: not used
    return r


def palette(path):
    """64 colours as #rrggbb, from a .PAL file or from the default rows inside the program."""
    d = open(path, 'rb').read()
    if d[:8] == b'[ARTAPI]':
        rows = [l.split(b'=', 1)[1] for l in d.splitlines() if l.startswith(b'Colors Row')]
    else:
        rows = re.findall(rb'(?:\d{8} ){15}\d{8}', d)[:4]
    v = [int(x) for row in rows for x in row.split()]
    if len(v) < 64:
        raise ValueError('no palette in ' + path)
    return ['#%02x%02x%02x' % (c & 255, c >> 8 & 255, c >> 16 & 255) for c in v[:64]]


def made_up():
    return ['#ffffff'] + ['#%02x%02x%02x' % tuple(int(255 * c) for c in
            colorsys.hsv_to_rgb(i * .137 % 1, .6, .95 - .3 * (i % 3) / 2)) for i in range(1, 64)]


def fill(c, pal):
    if 0 <= c < len(pal):
        return pal[c]
    return 'url(#p%d)' % c if 65 <= c <= 82 else 'none'


def draw(shapes, pal):
    out = []
    # the rest of a drunkard's path square (11) goes under its quarter circle (10)
    for s in sorted(shapes, key=lambda s: 0 if s['kind'] == 11 and 'corner' in s else 1):
        l, r, t, b = s['box']
        style = 'fill="%s" stroke="black" stroke-width="1" vector-effect="non-scaling-stroke"' % fill(s['colour'], pal)
        if 'corner' in s and s['kind'] == 10:
            # 1 bottom right, 2 bottom left, 3 top right, 4 top left
            cx = r if s['corner'] in (1, 3) else l
            cy = b if s['corner'] in (1, 2) else t
            dx = -1 if cx == r else 1
            dy = -1 if cy == b else 1
            a = (r - l) * .75
            out.append('<path d="M%g %g L%g %g A%g %g 0 0 %d %g %g Z" %s/>' %
                       (cx, cy, cx + dx * a, cy, a, a, 1 if dx * dy > 0 else 0, cx, cy + dy * a, style))
        elif 'corner' in s:
            out.append('<rect x="%d" y="%d" width="%d" height="%d" %s/>' % (l, t, r - l, b - t, style))
        elif len(s['points']) > 1:            # everything else is drawn from its points
            out.append('<polygon points="%s" %s/>' % (' '.join('%d,%d' % p for p in s['points']), style))
    return ''.join(out)


def svg(r, pal):
    if r['type'] == 'qlt':
        w, h = 96 + 48 * r['across'], 96 + 48 * r['down']       # no lattice: none of the samples has it
        band = [c for flag, c, _ in r['areas'] if flag == -1]
        body = '<rect width="%d" height="%d" fill="%s"/>' % (w, h, fill(band[-1], pal) if band else 'white')
        body += '<rect x="48" y="48" width="%d" height="%d" fill="#e0e0e0"/>' % (w - 96, h - 96)
        for i, b in enumerate(r['blocks']):
            x, y = 48 + 48 * (i % r['across']), 48 + 48 * (i // r['across'])
            body += '<g transform="translate(%d %d) scale(.25) translate(-14 -14)">%s</g>' % (x, y, draw(b['shapes'], pal))
        body += ''.join(draw(b['shapes'], pal) for b in r['border'])
        view = '0 0 %d %d' % (w, h)
    else:
        shapes = [s for b in r['blocks'][:3 if r['type'] == 'bdr' else 1] for s in b['shapes']]
        body = draw(shapes, pal)
        view = '0 0 220 220'
    hatch = ''.join('<pattern id="p%d" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(%d)">'
                    '<rect width="4" height="4" fill="%s"/><rect width="2" height="4" fill="white"/></pattern>'
                    % (i, i * 20, made_up()[i - 40]) for i in range(65, 83))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" width="672" height="672">'
            '<defs>%s</defs>%s</svg>\n' % (view, hatch, body))


def main(args):
    out, pal = None, None
    while args and args[0] in ('--svg', '--pal'):
        opt, val, args = args[0], args[1], args[2:]
        if opt == '--svg':
            out = val
        else:
            pal = palette(val)
    bad = 0
    for path in args:
        name = os.path.basename(path)
        try:
            r = read(path)
        except (ValueError, struct.error, OSError) as e:
            print('%s: %s' % (name, e))
            bad = 1
            continue
        if r['type'] == 'pal':
            print('%s: palette, %d colours' % (name, len(r['colours'])))
            continue
        if r['type'] == 'fbq':
            print('%s: fabric pattern, %d x %d bitmap, %d bits' % (name, r['width'], r['height'], r['bits']))
            continue
        shapes = [s for b in r.get('border', []) + r['blocks'] for s in b['shapes']]
        what = {'block': 'block, grid %d' % r['blocks'][0]['grid'], 'lbr': 'library of %d blocks' % len(r['blocks']),
                'bdr': 'border, grid %d' % r['blocks'][0]['grid'],
                'qlt': 'quilt %d x %d' % (r.get('across', 0), r.get('down', 0))}[r['type']]
        print('%s: %s, %d shapes, %d bytes left over' % (name, what, len(shapes), r['left_over']))
        if r['type'] == 'lbr':
            print('   ' + ', '.join('%s (%d)' % (b['name'], b['grid']) for b in r['blocks']))
        if out and r['type'] != 'lbr':
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, name.replace('.', '_') + '.svg'), 'w') as f:
                f.write(svg(r, pal or made_up()))
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
