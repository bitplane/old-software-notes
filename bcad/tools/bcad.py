#!/usr/bin/env python3
"""bcad.py FILE... [-v] [--svg DIR]  -  reads bCAD 1.00 drawings (.BDF) and macros (.MCR) to the last byte.

Prints what is in each file, in file order. Anything not seen before is an error, not a guess.
-v shows every point. --svg writes a picture of each file, drawn from what is stored.
See format.md beside this folder. Needs nothing but Python 3."""
import math
import os
import struct
import sys

COLORS = {1: '#aa0000', 2: '#d0b000', 3: '#00aa00', 4: '#00aaaa', 5: '#0055aa', 6: '#aa00aa', 7: '#303030', 9: '#ffaa00',
          10: '#aa5500', 11: '#555500', 12: '#005555', 13: '#550055', 14: '#ff9999', 15: '#000000'}
LINES = {0: 'continuous', 1: 'dashed', 2: 'center', 3: 'phantom', 4: 'thick'}
KINDS = {0: 'polyline', 1: 'spline', 2: 'solid'}


class Bad(Exception):
    pass


def backwards(o):
    """Each time that a drawing is opened and saved, bCAD turns around the letters of its texts, and the strokes too.
    Strokes begin with the last letter while the text is right. So if the first stroke is the one nearer to the corner, the letters are turned."""
    if len(o['text']) < 2 or len(o['pieces']) < 2:
        return False
    a, b = (min(math.dist(p, o['at']) for p in q) for q in (o['pieces'][0], o['pieces'][-1]))
    return a < b


class Reader:
    def __init__(self, data):
        self.d, self.p = data, 0

    def int(self):
        if self.p + 4 > len(self.d):
            raise Bad(f'file ends too early, at {self.p:#x}')
        v, = struct.unpack_from('<i', self.d, self.p)
        self.p += 4
        return v

    def count(self, size, what):
        n = self.int()
        if n < 0 or n * size > len(self.d) - self.p:
            raise Bad(f'{what}: count {n} at {self.p - 4:#x} can not be right')
        return n

    def float(self):
        if self.p + 4 > len(self.d):
            raise Bad(f'file ends too early, at {self.p:#x}')
        v, = struct.unpack_from('<f', self.d, self.p)
        self.p += 4
        if v != v or abs(v) > 1e9:
            raise Bad(f'strange number {v} at {self.p - 4:#x}')
        return v

    def point(self):
        return self.float(), self.float(), self.float()

    def points(self):
        return [self.point() for _ in range(self.count(12, 'points'))]

    def pieces(self):
        """What the program drew instead of the shape itself: a curve cut into straight steps, or the dashes of a line."""
        return [self.points() for _ in range(self.count(4, 'pieces'))]

    def zero(self, what):
        if self.int():
            raise Bad(f'{what} at {self.p - 4:#x} is not 0; never seen')

    def known(self, table, what):
        v = self.int()
        if v not in table:
            raise Bad(f'{what} {v} at {self.p - 4:#x} never seen')
        return v

    def contents(self, group=False):
        """The lists of a layer or a group, always all of them and always in this order."""
        out = []
        self.zero('list 1')
        for _ in range(self.count(32, 'circles')):
            o = dict(type='circle', center=self.point(), radius=self.float(), pieces=self.pieces())
            o.update(line=self.known(LINES, 'line type'), color=self.known(COLORS, 'color'))
            out.append(o)
        for _ in range(self.count(48, 'arcs')):
            o = dict(type='arc', points=[self.point() for _ in range(3)], pieces=self.pieces())
            o.update(line=self.known(LINES, 'line type'), color=self.known(COLORS, 'color'))
            out.append(o)
        self.zero('list 4')
        for _ in range(self.count(20, 'polylines')):
            o = dict(points=self.points(), pieces=self.pieces())
            o['type'] = KINDS[self.known(KINDS, 'kind of polyline')]
            o.update(line=self.known(LINES, 'line type'), color=self.known(COLORS, 'color'))
            out.append(o)
        for _ in range(self.count(40, 'texts')):
            n = self.count(1, 'letters')
            o = dict(type='text', text=self.d[self.p:self.p + n])
            self.p += n
            o['pieces'] = self.pieces()
            o.update(at=self.point(), width=self.float(), height=self.float(), angle=self.float(), slant=self.float(),
                     color=self.known(COLORS, 'color'))
            o['backwards'] = backwards(o)
            out.append(o)
        self.zero('list 7')
        if not group:
            for _ in range(self.count(28, 'groups')):
                out.append(dict(type='group', objects=self.contents(True)))
        return out


def read(data):
    r = Reader(data)
    if len(data) < 12 or r.int() != 1:
        raise Bad('does not start with 1: not a bCAD drawing')
    v = r.int()
    if v != 100:
        raise Bad(f'version {v}: only 100 (bCAD 1.00) is known; later versions are laid out in another way')
    layers = []
    n = r.count(48, 'layers')
    if not n:   # a macro: no layers and no names, but a base point
        if any(r.point()):
            raise Bad('three numbers before the base point are not 0; never seen')
        base = r.point()
        layers.append(dict(name=b'', behind=b'', base=base, objects=r.contents()))
    for _ in range(n):
        name = data[r.p:r.p + 16]
        r.p += 16
        layers.append(dict(name=name.split(b'\0')[0], behind=name.split(b'\0', 1)[1] if b'\0' in name else b'', objects=r.contents()))
    if r.p != len(data):
        raise Bad(f'{len(data) - r.p} bytes left over at {r.p:#x}')
    return layers


def fmt(p):
    return ','.join('%.7g' % c for c in (p if p[2] else p[:2]))


def words(o):
    return (o['text'][::-1] if o['backwards'] else o['text']).decode('cp866')


def line(o, all_points):
    def pts(ps):
        return ' '.join(map(fmt, ps)) if all_points or len(ps) < 9 else ' '.join(map(fmt, ps[:2])) + f' ... {fmt(ps[-1])} ({len(ps)} points)'
    t = o['type']
    s = {'circle': lambda: f"circle center {fmt(o['center'])} radius {o['radius']:.7g}", 'arc': lambda: 'arc ' + pts(o['points']),
         'text': lambda: f"text {words(o)!r}{' (stored backwards)' if o['backwards'] else ''} at {fmt(o['at'])} size {o['width']:.6g} x {o['height']:.6g} angle {math.degrees(o['angle']):.5g} slant {math.degrees(o['slant']):.5g}",
         'group': lambda: f"group of {len(o['objects'])}"}.get(t, lambda: f"{t} {pts(o['points'])}")()
    if t == 'group':
        return s
    if t != 'text':
        s += f" {LINES[o['line']]}"
    s += f" color {o['color']}"
    if o['pieces']:
        s += f"  drawn as {len(o['pieces'])} pieces, {sum(map(len, o['pieces']))} points"
        if all_points:
            s += ''.join('\n        ' + pts(q) for q in o['pieces'])
    return s


def show(objects, all_points, indent='    '):
    for o in objects:
        print(indent + line(o, all_points))
        if o['type'] == 'group':
            show(o['objects'], all_points, indent + '  ')


def strokes(objects):
    """(points, color, filled, thick) in the order of the file"""
    for o in objects:
        if o['type'] == 'group':
            yield from strokes(o['objects'])
            continue
        for q in o['pieces'] or ([] if o['type'] == 'text' else [o['points']]):
            yield q, o['color'], o['type'] == 'solid', o.get('line') == 4


def svg(layers, path):
    s = [k for lay in layers for k in strokes(lay['objects'])]
    xs = [p[0] for q, *_ in s for p in q] or [0, 100]
    ys = [p[1] for q, *_ in s for p in q] or [0, 100]
    m = 0.03 * max(max(xs) - min(xs), max(ys) - min(ys)) or 1
    x0, y1, w, h = min(xs) - m, max(ys) + m, max(xs) - min(xs) + 2 * m, max(ys) - min(ys) + 2 * m
    k = max(w, h) / 900
    with open(path, 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.6g} {h:.6g}" width="{w / k:.0f}" height="{h / k:.0f}"><rect width="100%" height="100%" fill="#fff"/>\n')
        for q, c, solid, thick in s:
            f.write(f'<path d="M{" L".join(f"{p[0] - x0:.6g} {y1 - p[1]:.6g}" for p in q)}{"Z" if solid else ""}" fill="{COLORS[c] if solid else "none"}" stroke="{COLORS[c]}" stroke-width="{k * (3 if thick else 1.2):.4g}"/>\n')
        f.write('</svg>\n')


def main(args):
    out = None
    if '--svg' in args:
        i = args.index('--svg')
        out = args[i + 1]
        del args[i:i + 2]
    v = '-v' in args
    bad = 0
    for a in args:
        if a == '-v':
            continue
        try:
            with open(a, 'rb') as f:
                data = f.read()
            layers = read(data)
        except Bad as e:
            print(f'{a}: ERROR {e}')
            bad += 1
            continue
        macro = 'base' in layers[0]
        print(f'{a}: {len(data)} bytes, all read, ' + (f"macro with base point {fmt(layers[0]['base'])}" if macro else f'{len(layers)} layers'))
        for lay in layers:
            macro or print(f"  layer {lay['name'].decode('cp866')!r}" + (f"  (behind the name: {lay['behind']!r})" if lay['behind'].strip(b'\0') else ''))
            show(lay['objects'], v)
        if out:
            svg(layers, os.path.join(out, os.path.splitext(os.path.basename(a))[0].lower() + '.svg'))
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
