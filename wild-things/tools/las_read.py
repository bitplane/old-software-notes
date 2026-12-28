#!/usr/bin/env python3
"""Read a Wild Things! 1.0 .las drawing (CADEngine). Layout: see ../format.md.

usage: python3 -I las_read.py [--svg OUT.svg] [--images DIR] FILE.LAS ...
Prints each piece with its cut size in inches and its labels; --svg draws the (one) file.
"""
import math, os, struct, sys

COLOURS = {0: '#000000', 1: '#ff0000', 9: '#800000', 10: '#808000', 11: '#008000', 12: '#008080',
           13: '#000080', 14: '#800080'}
LINE, CIRCLE, TEXT, ARC, INSERT, IMAGE = 1, 3, 7, 8, 14, 125


class Data:
    def __init__(self, b):
        self.b, self.p = b, 0

    def take(self, n):
        if self.p + n > len(self.b):
            raise ValueError('file ends early at 0x%x' % self.p)
        self.p += n
        return self.b[self.p - n:self.p]

    def num(self, fmt):
        v = struct.unpack('<' + fmt, self.take(struct.calcsize('<' + fmt)))
        return v if len(v) > 1 else v[0]


def entity(d):
    kind, colour, layer = d.num('BHH')
    d.take(36)                                   # flags and padding
    pts = [d.num('2d') for _ in range(d.num('I'))]
    extra = d.take(d.num('I'))
    e = dict(kind=kind, colour=colour, layer=layer, pts=pts)
    if kind == TEXT:
        n = struct.unpack_from('<I', extra)[0]
        e['text'] = extra[4:4 + n].decode('cp1252', 'replace')
        font = extra[4 + n:]
        e['height'], e['angle'] = struct.unpack_from('<d', font, 88)[0], struct.unpack_from('<d', font, 104)[0]
    elif kind == INSERT:
        e['block'] = extra[8:40].split(b'\0')[0].decode('cp1252', 'replace')
        e['sx'], e['sy'], e['angle'] = struct.unpack_from('<3d', extra, 48)
    elif kind == IMAGE:
        n = struct.unpack_from('<I', extra)[0]
        e['path'] = extra[4:4 + n].decode('cp1252', 'replace')
        m = struct.unpack_from('<I', extra, 4 + n)[0]
        e['file'] = extra[8 + n:8 + n + m]
        e['angle'], e['width'], e['height'] = struct.unpack_from('<3d', extra, 8 + n + m)
    return e


def read(path):
    """-> (blocks {name: (base point, entities)}, top-level entities)"""
    with open(path, 'rb') as f:
        d = Data(f.read())
    version, _, nblocks = d.num('3I')
    if version != 4:
        raise ValueError('not a version 4 .las')
    blocks = {}
    for _ in range(nblocks):
        name = d.take(d.num('I')).decode('cp1252', 'replace')
        base = d.num('2d')
        blocks[name] = (base, [entity(d) for _ in range(d.num('I'))])
    top = [entity(d) for _ in range(d.num('I'))]
    if d.p != len(d.b):
        raise ValueError('%d bytes left over' % (len(d.b) - d.p))
    return blocks, top


def arc_points(a, m, b, steps=48):
    """points along the arc from a through m to b"""
    ax, ay, mx, my, bx, by = *a, *m, *b
    det = 2 * (ax * (my - by) + mx * (by - ay) + bx * (ay - my))
    if abs(det) < 1e-12:
        return [a, m, b]
    sq = lambda x, y: x * x + y * y
    cx = (sq(ax, ay) * (my - by) + sq(mx, my) * (by - ay) + sq(bx, by) * (ay - my)) / det
    cy = (sq(ax, ay) * (bx - mx) + sq(mx, my) * (ax - bx) + sq(bx, by) * (mx - ax)) / det
    r = math.dist((cx, cy), a)
    t0 = math.atan2(ay - cy, ax - cx)
    tm = (math.atan2(my - cy, mx - cx) - t0) % math.tau
    t1 = (math.atan2(by - cy, bx - cx) - t0) % math.tau
    sweep = t1 if tm <= t1 else t1 - math.tau
    return [(cx + r * math.cos(t0 + sweep * i / steps), cy + r * math.sin(t0 + sweep * i / steps))
            for i in range(steps + 1)]


def path_of(e):
    """an entity as a polyline (in its own coordinates)"""
    if e['kind'] == ARC:
        return arc_points(*e['pts'][:3])
    if e['kind'] == CIRCLE:
        c, r = e['pts'][0], math.dist(*e['pts'][:2])
        return [(c[0] + r * math.cos(math.tau * i / 72), c[1] + r * math.sin(math.tau * i / 72))
                for i in range(73)]
    if e['kind'] == IMAGE:
        (x, y), a, w, h = e['pts'][0], e['angle'], abs(e['width']), abs(e['height'])
        u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        return [(x + u[0] * i + v[0] * j, y + u[1] * i + v[1] * j)
                for i, j in ((0, 0), (w, 0), (w, h), (0, h), (0, 0))]
    return list(e['pts'])


def flatten(blocks, entities, move=lambda p: p, turn=0.0):
    """expand inserts (groups nest) -> list of (entity, world polyline, world angle)"""
    out = []
    for e in entities:
        if e['kind'] != INSERT:
            out.append((e, [move(p) for p in path_of(e)], turn + e.get('angle', 0.0)))
            continue
        base, inner = blocks[e['block']]

        def placed(p, ins=e['pts'][0], base=base, e=e, move=move):
            x, y = (p[0] - base[0]) * e['sx'], (p[1] - base[1]) * e['sy']
            c, s = math.cos(e['angle']), math.sin(e['angle'])
            return move((ins[0] + c * x - s * y, ins[1] + s * x + c * y))
        out += flatten(blocks, inner, placed, turn + e['angle'])
    return out


def pieces(path):
    """-> list of dicts: name, items, labels, box (x0, y0, x1, y1) of the drawn outline"""
    blocks, top = read(path)
    groups = [(e['block'], flatten(blocks, [e])) for e in top if e['kind'] == INSERT]
    loose = [e for e in top if e['kind'] != INSERT]
    if loose:                                    # pictures, and pieces that were ungrouped
        groups.append(('(loose)', flatten(blocks, loose)))
    out = []
    for name, items in groups:
        pts = [p for e, line, _ in items if e['kind'] in (LINE, ARC, CIRCLE, IMAGE) for p in line]
        box = (min(x for x, _ in pts), min(y for _, y in pts),
               max(x for x, _ in pts), max(y for _, y in pts)) if pts else None
        out.append(dict(name=name, items=items, box=box,
                        labels=[e['text'] for e, _, _ in items if e['kind'] == TEXT]))
    return out


def svg(found, out):
    boxes = [p['box'] for p in found if p['box']]
    x0, y0 = min(b[0] for b in boxes) - 1, min(b[1] for b in boxes) - 1
    x1, y1 = max(b[2] for b in boxes) + 1, max(b[3] for b in boxes) + 1
    k = 20                                       # pixels per inch
    q = lambda p: '%.2f,%.2f' % (k * (p[0] - x0), k * (y1 - p[1]))
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">' % (k * (x1 - x0), k * (y1 - y0)),
         '<rect width="100%" height="100%" fill="white"/>']
    for p in found:
        for e, line, angle in p['items']:
            colour = COLOURS.get(e['colour'], '#888888')
            if e['kind'] == TEXT:
                x, y = q(line[0]).split(',')
                t = e['text'].replace('&', '&amp;').replace('<', '&lt;')
                s.append('<text x="%s" y="%s" font-family="Arial" font-size="%.1f" '
                         'transform="rotate(%.1f %s %s)">%s</text>'
                         % (x, y, k * max(e['height'], 0.4), -math.degrees(angle), x, y, t))
            else:
                s.append('<polyline fill="%s" stroke="%s" stroke-width="1" points="%s"/>'
                         % ('#dddddd' if e['kind'] == IMAGE else 'none', colour, ' '.join(map(q, line))))
    with open(out, 'w') as f:
        f.write('\n'.join(s + ['</svg>', '']))


if __name__ == '__main__':
    args, opt = sys.argv[1:], {}
    while args and args[0] in ('--svg', '--images'):
        opt[args[0]], args = args[1], args[2:]
    for fn in args:
        found = pieces(fn)
        print(os.path.basename(fn))
        for p in found:
            b = p['box']
            size = '%.3f x %.3f in at (%.3f, %.3f)' % (b[2] - b[0], b[3] - b[1], b[0], b[1]) if b else 'empty'
            print('  piece %-6s %s  %s' % (p['name'], size, ' | '.join(p['labels'])))
            for e, _, _ in p['items']:
                if e['kind'] == IMAGE:
                    name = e['path'].replace('\\', '/').split('/')[-1]
                    print('    picture %s: %d bytes, %.3f x %.3f in, origin (%.3f, %.3f), turned %.1f deg%s%s' % (
                        name, len(e['file']), abs(e['width']), abs(e['height']), *e['pts'][0],
                        math.degrees(e['angle']), ', mirrored left-right' if e['width'] < 0 else '',
                        ', upside down' if e['height'] < 0 else ''))
                    if '--images' in opt:
                        os.makedirs(opt['--images'], exist_ok=True)
                        with open(os.path.join(opt['--images'], os.path.basename(name)), 'wb') as f:
                            f.write(e['file'])
        if '--svg' in opt:
            svg(found, opt['--svg'])
