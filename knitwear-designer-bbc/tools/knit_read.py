#!/usr/bin/env python3
"""Read a Knitwear Designer (BBC Micro, 1987) pattern file (BBC BASIC PRINT# data).

knit_read.py FILE [--svg OUT.svg]
Prints units, tension and the pieces BACK, FRONT, SLEEVE with their points in screen units and in cm/inches."""
import sys


class NotAPattern(ValueError):
    pass


def values(data):
    """BBC BASIC II PRINT# items: &40 + 4 bytes integer (high first), &FF + 4 mantissa bytes (low first) + exponent."""
    i = 0
    while i < len(data):
        t = data[i]
        if t == 0x40:
            yield int.from_bytes(data[i+1:i+5], 'big', signed=True)
            i += 5
        elif t == 0xFF:
            m = int.from_bytes(data[i+1:i+5], 'little')
            e = data[i+5]
            v = 0.0 if e == 0 and m == 0 else (m | 0x80000000) / 2**32 * 2.0**(e - 128)
            yield -v if m & 0x80000000 else v
            i += 6
        else:
            raise NotAPattern('unknown item type &%02X at byte %d' % (t, i))


def read(path):
    data = open(path, 'rb').read()
    if not any(data):
        raise NotAPattern('empty or all zero bytes: the program was left before it closed the file')
    it = iter(values(data))
    step, sts, rows = next(it), next(it), next(it)
    pat = {'grid_step': step, 'units': 'inch' if step == 1 else 'cm', 'stitches_per_unit': sts,
           'rows_per_unit': rows, 'pieces': []}
    for name in ('BACK', 'FRONT', 'SLEEVE'):
        try:
            last = next(it)
        except StopIteration:
            break
        mirror, top = next(it), next(it)
        pts = [(next(it), next(it)) for _ in range(int(last) + 1)]
        pat['pieces'].append({'name': name, 'mirror': mirror != 0, 'top_index': top, 'points': pts})
    return pat


def real(pat, piece):
    """Points in cm/inches: x from the first point (the centre line when mirrored), y from the cast-on edge."""
    ke, vd = int(pat['stitches_per_unit'] * 4), int(pat['rows_per_unit'] * 4)
    x0, y0 = piece['points'][0]
    return [((x - x0) / ke, (y - y0) / vd) for x, y in piece['points']]


def svg(pat, out):
    parts, left = [], 20.0
    for p in pat['pieces']:
        pts = real(pat, p)
        outline = list(pts)
        if p['mirror']:
            outline += [(-x, y) for x, y in reversed(pts)]
        lo, hi = min(x for x, y in outline), max(x for x, y in outline)
        k = 5 if pat['units'] == 'cm' else 12.7
        s = ' '.join('%.1f,%.1f' % (left + (x - lo) * k, 520 - y * k) for x, y in outline)
        parts.append('<polyline points="%s" fill="none" stroke="black"/><text x="%.0f" y="545">%s</text>' % (s, left, p['name']))
        left += (hi - lo) * k + 30
    open(out, 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="560">%s</svg>\n' % (left, ''.join(parts)))


if __name__ == '__main__':
    try:
        pat = read(sys.argv[1])
    except NotAPattern as e:
        sys.exit('%s: %s' % (sys.argv[1], e))
    print('units %s, grid every %s, %g stitches and %g rows per %s' % (pat['units'], pat['grid_step'],
          pat['stitches_per_unit'], pat['rows_per_unit'], pat['units']))
    for p in pat['pieces']:
        print('%s: %d points, mirrored %s, top index %s' % (p['name'], len(p['points']), p['mirror'], p['top_index']))
        for (x, y), (rx, ry) in zip(p['points'], real(pat, p)):
            print('   (%g, %g)  = %.2f, %.2f' % (x, y, rx, ry))
    if '--svg' in sys.argv:
        svg(pat, sys.argv[sys.argv.index('--svg') + 1])
