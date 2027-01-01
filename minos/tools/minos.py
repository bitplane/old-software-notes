#!/usr/bin/env python3
"""minos.py - read the drawings (.IDS) and libraries (.CLB) of MINOS 2.2, and say what is in them.

    python3 -I minos.py FILE...            a line for each object; ends with 1 if anything isn't understood
    python3 -I minos.py -p DIR FILE...     also a picture of each in DIR (needs Pillow)
    python3 -I minos.py -m FILE...         also volume and area of each solid

A library that a drawing points to is looked for beside the drawing, as NICKNAME.clb.
Written from our own drawings only. See format.md for how sure each point is."""
import math
import os
import struct
import sys

UNIT = 24                       # every place in a cell is counted in steps of 24 bytes, the size of one point

# number of kind: (short name, what its parts are). Leaves have no parts.
KINDS = {
    0x00: 'nothing', 0x01: 'point', 0x05: 'vector', 0x06: 'plane', 0x0a: 'patch', 0x0c: 'set', 0x0e: 'surface',
    0x10: 'flat drawing', 0x11: 'view', 0x12: 'views', 0x14: 'polyhedron', 0x15: 'link', 0x16: 'text',
    0x20: 'settings', 0x21: 'list', 0x31: 'numbers', 0x35: 'extruded', 0x36: 'turned', 0x37: 'pipe', 0x38: 'ruled',
    0x39: 'swept volume', 0x3c: 'cut', 0x3d: 'common', 0x3e: 'joined', 0x40: 'hatch', 0x41: 'ambient light',
    0x42: 'bulb', 0x44: 'direct light', 0x82: 'polyline', 0x83: 'row of points', 0x84: 'curve', 0x87: 'segment',
    0x88: 'circle', 0x8c: 'shape', 0x8d: 'line string', 0x93: 'face with holes', 0x97: 'flat line'}
CHARS = 0x12                    # as a leaf made of bytes, kind 12 is a word and not a set of views
SOLIDS = (0x35, 0x36, 0x37, 0x38, 0x39, 0x3c, 0x3d, 0x3e)
VIEWS = {1: 'top', 2: 'front', 3: 'left', 11: 'bottom', 12: 'back', 13: 'right', 20: 'axonometric', 21: 'perspective',
         30: '2D'}
# colours as on the screen
COLOURS = {0: (128, 128, 128), 1: (0, 0, 255), 2: (0, 128, 0), 3: (254, 0, 0), 4: (255, 255, 0), 5: (0, 255, 255),
           7: (255, 0, 255), 8: (0, 0, 0), 9: (255, 255, 255), 10: (255, 128, 0), 11: (128, 0, 128), 12: (124, 60, 0),
           13: (228, 216, 140), 14: (0, 128, 128)}
STYLES = {0: 'solid', 1: 'dashed', 2: 'dash and dot'}
BLUE, GREEN, RED, BLACK = (0, 0, 255), (0, 128, 0), (255, 0, 0), (0, 0, 0)
OWN = {0x84: GREEN, 0x88: BLUE, 0x87: BLUE, 0x05: BLUE, 0x06: BLUE, 0x16: BLUE, 0x40: GREEN,
       0x41: RED, 0x42: RED, 0x44: RED}


class Trouble(Exception):
    pass


class Element:
    """One entry: kind, name, colour, and either .data (points, numbers, bytes) or .parts (more elements)."""

    def __init__(self, kind, flags):
        self.kind, self.closed, self.name = kind, flags & 3, ''
        self.colour = self.width = self.style = None
        self.data, self.parts = None, None

    def __str__(self):
        if self.kind == 1 and self.data and len(self.data) == 4:
            return 'matrix'
        return KINDS.get(self.kind, 'kind %02x' % self.kind)


class Cell:
    def __init__(self, name, date, root):
        self.name, self.date, self.root = name, date, root

    def tops(self):
        return self.root.parts if self.root.kind == 0x21 else [self.root]


class File:
    def __init__(self, path):
        self.path, self.complaints, self.cells = path, [], []
        d = self.d = open(path, 'rb').read()
        if d[:4] not in (b'\x02\x01\x44\x13', b'\x02\x01\x94\x12'):
            raise Trouble('not a drawing or library of MINOS 2')
        self.library = d[2] == 0x94
        slots, at, first, room, last, self.version, size, self.locked = struct.unpack_from('<8I', d, 4)
        if (at, size) != (72, 112) or any(d[36:72]):
            self.complain('header', d[:72].hex(' ', 4))
        if self.version != 0x66:
            raise Trouble('version %x of the layout, only 66 is known' % self.version)
        if first != 72 + slots * 112 and slots:
            self.complain('data starts at', first)
        end = last + 1
        covered = [(0, first)]
        for i in range(slots):
            e = d[72 + 112 * i:184 + 112 * i]
            w = struct.unpack_from('<28I', e)
            if not w[9]:
                if w[8] or w[11] or e[:16].strip(b'\0'):
                    self.complain('slot', i, 'has no data but', w[:12])
                continue
            unit, far, version, some = struct.unpack_from('<2d2I', e, 48)
            if far != 1e20 or version != 0x66 or some != 0x18 or any(e[72:]):
                self.complain('slot', i, 'has unknown values', e[48:].hex(' ', 4))
            self.cells.append(self.cell(e, w, unit))
            covered.append((w[8], w[8] + w[9]))
        covered.sort()
        for (a, b), (c, e) in zip(covered, covered[1:]):
            if b != c:
                self.complain('bytes', b, 'to', c, 'belong to nothing')
        if covered[-1][1] != end:
            self.complain('the last cell ends at', covered[-1][1], 'and the header says', end)
        if room < end or room > len(d):
            self.complain('room up to', room, 'of', len(d))
        if any(d[end:]):
            self.complain(sum(1 for x in d[end:] if x), 'bytes that are not zero after the end')

    def complain(self, *what):
        self.complaints.append(' '.join(str(x) for x in what))

    def cell(self, e, w, unit):
        name = e[:12].split(b'\0')[0].decode('latin1')
        self.base, self.size, self.used, self.made = w[8], w[9], set(), {}
        if self.base + self.size > len(self.d):
            raise Trouble('cell %r goes past the end of the file' % name)
        root = self.element(b'\0' * 12 + e[40:48], 0)
        n = math.ceil(self.size / UNIT)
        lost = [i for i in range(n) if i not in self.used]
        if lost:
            self.complain('cell %r: nothing points to units' % name, lost[:20])
        c = Cell(name, '%d-%02d-%02d' % (1900 + w[5], w[6], w[7]), root)
        c.unit = unit
        return c

    def take(self, at, bytes_):
        if at * UNIT + bytes_ > self.size:
            raise Trouble('an element points past the end of its cell')
        self.used.update(range(at, at + (bytes_ + UNIT - 1) // UNIT))
        return self.d[self.base + at * UNIT:self.base + at * UNIT + bytes_]

    def element(self, entry, depth, step=False):
        at, look, n, kind, cls, flags = struct.unpack_from('<2H4B', entry, 12)
        if step and flags & 16:                       # what a solid was made from: the place of the look is out of date
            look, flags = 0, flags & ~16
        key = (at, n, kind, cls, flags, look, entry[:12] if flags & 8 else b'')
        if key in self.made:
            return self.made[key]
        if depth > 60:
            raise Trouble('elements inside each other without end')
        el = Element(kind, flags)
        if kind not in KINDS or not flags & 0x80 or flags & 0x64:
            self.complain('unknown entry', entry.hex(' ', 4))
        if flags & 8:
            el.name = entry[:12].decode('latin1').rstrip()
        if flags & 16:
            a = self.take(look >> 2, UNIT)
            el.colour, el.width, el.style = a[0], a[1] & 15, a[1] >> 4
            if look & 3 or any(a[2:]) or el.colour not in COLOURS or el.style not in STYLES:
                self.complain('unknown look', look & 3, a.hex(' ', 4))
        elif look:
            self.complain('a look without its flag', look)
        form = cls >> 4
        if form == 0:                                                               # points
            el.data = list(struct.iter_unpack('<3d', self.take(at, n * 24)))
        elif form == 1:                                                             # more elements
            raw = self.take(at, n * 20)
            el.parts = [self.element(raw[20 * i:20 * i + 20], depth + 1, kind in SOLIDS and i < n - 1 or step and kind == 0x21)
                        for i in range(n)]
        elif form == 2:                                                             # bytes; class 24 is 8-byte numbers
            raw = self.take(at, n)
            el.data = struct.unpack('<%dd' % (n // 8), raw) if cls == 0x24 and n % 8 == 0 else raw
        elif form == 3:                                                             # flat points, two 4-byte numbers
            el.data = list(struct.iter_unpack('<2f', self.take(at, n * 8)))
        else:
            self.complain('unknown class', '%02x' % cls)
        self.made[key] = el
        try:
            self.check(el, cls)
        except (AssertionError, IndexError, struct.error, TypeError, ValueError):
            self.complain('the', el, 'is not built as expected:', n, 'class %02x' % cls,
                          [str(p) for p in el.parts] if el.parts else el.data)
        return el

    def check(self, el, cls):
        """Give names to the parts, and stop at anything that hasn't been seen before."""
        k, p, d = el.kind, el.parts, el.data
        kinds = [x.kind for x in p] if p is not None else None
        plain = all(x < 0x80 for x in kinds) if kinds else False
        if k == 0:
            assert not d and not p
        elif k == 0x20:
            what, size = struct.unpack_from('<2H', d)
            assert what in (2, 3, 4) and size == len(d) - 4
            el.what = what
            if what == 3:
                el.frame, el.view = struct.unpack_from('<3d', d, 4), d[28]
                assert len(d) == 30 and el.view in VIEWS and not d[29]
            elif what == 2:
                assert len(d) == 10
                el.font, el.flat, el.up, el.across = d[4], d[6], d[8], d[9]
                assert el.font and not d[5] and not d[7] and el.flat in (0, 1) and el.up in (1, 2, 3) and el.across in (1, 2, 3)
            else:
                el.angle, el.step, el.pattern = struct.unpack_from('<2dH', d, 4)
                assert len(d) == 22
        elif k == CHARS and cls == 0x22:
            assert d[-1] == 0
            el.word = d[:-1].decode('latin1')
        elif k == 0x31:
            assert cls == 0x24
        elif k == 0x01:
            assert len(d) == (4 if cls == 2 else 1)                                 # class 2: a matrix
        elif k == 0x11:
            assert kinds == [1, 0x20] and p[1].what == 3
        elif k == 0x12:
            assert all(x == 0x11 for x in kinds)
        elif k == 0x05:
            assert len(d) == 2
        elif k == 0x06:
            assert kinds == [0x83, 0x82] and len(p[1].data) == 3
        elif k == 0x0a:
            assert kinds[0] in (0, 0x14) and kinds[1] == 0x82 and all(x == 0x83 for x in kinds[2:]) and len(p) > 3
            assert len({len(x.data) for x in p[2:]}) == 1
            el.rows = [x.data for x in p[2:]]
        elif k == 0x0e:
            assert all(x in (0x0a, 0x0e) for x in kinds)
        elif k == 0x14:
            assert all(x in (0x8c, 0x93, 0x14) for x in kinds)
        elif k == 0x93:
            assert all(x == 0x8c for x in kinds)
        elif k == 0x15:
            assert kinds[0] == 1 and kinds[1] in (0, CHARS) and kinds[2] == CHARS and kinds[3] == 0
            el.matrix, el.library, el.cell = p[0].data, getattr(p[1], 'word', None), p[2].word
        elif k == 0x16:
            assert kinds == [0x20, CHARS, 5, 5, 1] and p[0].what == 2
            el.word, el.along, el.height, el.place = p[1].word, p[2].data[1], p[3].data[1], p[4].data[0]
        elif k == 0x10:
            assert kinds[0] == 0x97 and all(x in (0x0c, 0x97) for x in kinds[1:])
        elif k == 0x40:
            assert kinds[1] == 0x20 and p[1].what == 4 and kinds[2] == 0
        elif k in (0x41, 0x42, 0x44):
            assert kinds == [0x31] + {0x41: [], 0x42: [1], 0x44: [0x82]}[k] and len(p[0].data) == 4
        elif k == 0x36:
            assert kinds[1] == 0x82 and kinds[2] == 0x31 and len(p) == 4
            el.angle, = p[2].data
        elif k in (0x35, 0x37, 0x39):
            assert len(p) == 3
        elif k == 0x38:
            assert len(p) == 2 and kinds[0] == 0x21
        elif k in (0x3c, 0x3d, 0x3e):
            assert len(p) >= 3
        elif k == 0x88:
            assert len(d) == 4 and d[3][2] == 0
            el.start, el.sweep = d[3][:2]
        elif k == 0x87:
            assert len(d) == 2
        if k in SOLIDS:
            assert kinds[-1] in (0, 0x14, 0x0e, 0x0a)
            el.finished = None if kinds[-1] == 0 else p[-1]


# ---- shapes -----------------------------------------------------------------------------------------------------

def add(a, b, s=1.0): return tuple(x + s * y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def bezier(points, t):
    points = list(points)
    while len(points) > 1:
        points = [add(a, sub(b, a), t) for a, b in zip(points, points[1:])]
    return points[0]


def line(el, steps=32):
    """The points of a line, curve, circle or shape."""
    if el.kind == 0x84:
        return [bezier(el.data, i / steps) for i in range(steps + 1)]
    if el.kind == 0x88:
        c, a, b = el.data[0], sub(el.data[1], el.data[0]), sub(el.data[2], el.data[0])
        out = []
        for i in range(steps + 1):
            t = math.radians(el.start + el.sweep * i / steps)
            out.append(add(add(c, a, math.cos(t)), b, math.sin(t)))
        return out
    if el.kind == 0x8c:
        return el.data + el.data[:1]
    if el.kind == 0x8d:
        return [q for x in el.parts for q in line(x, steps)]
    return list(el.data)


def faces(el, out=None):
    """All flat faces as lists of rings, the outer one first."""
    out = [] if out is None else out
    if el.kind == 0x8c:
        out.append([el.data])
    elif el.kind == 0x93:
        out.append([x.data for x in el.parts])
    elif el.kind == 0x14:
        for x in el.parts:
            faces(x, out)
    elif el.kind in SOLIDS and el.finished is not None:
        faces(el.finished, out)
    elif el.kind in (0x0a, 0x0e):
        for q in patches(el):
            a, b = 8 if len(q.rows[0]) > 2 else 1, 8 if len(q.rows) > 2 else 1        # as the program does for VRML
            g = [[bezier([bezier(r, i / a) for r in q.rows], j / b) for i in range(a + 1)] for j in range(b + 1)]
            out += [[[g[j][i], g[j][i + 1], g[j + 1][i + 1]]] for j in range(b) for i in range(a)]
            out += [[[g[j][i], g[j + 1][i + 1], g[j + 1][i]]] for j in range(b) for i in range(a)]
    return out


def patches(el):
    if el.kind == 0x0a:
        return [el]
    if el.kind == 0x0e:
        return [q for x in el.parts for q in patches(x)]
    return patches(el.finished) if el.kind in SOLIDS and el.finished is not None else []


def normal(ring):
    n = (0, 0, 0)
    for a, b in zip(ring, ring[1:] + ring[:1]):
        n = add(n, cross(a, b), .5)
    return n


def measure(el):
    """Volume and area from the faces. The volume is above zero when the faces look outwards."""
    v = s = 0
    for f in faces(el):
        n = (0, 0, 0)
        for ring in f:
            n = add(n, normal(ring))
        v += dot(f[0][0], n) / 3
        s += math.sqrt(dot(n, n))
    return v, s


def tops(f, cell, seen=()):
    """(element, matrix) for everything at the top, links followed into their library."""
    for el in cell.tops():
        if el.kind != 0x15:
            yield el, None
            continue
        path = os.path.join(os.path.dirname(f.path) or '.', (el.library or '?').lower() + '.clb')
        found = None
        if os.path.exists(path) and path not in seen:
            lib = File(path)
            found = next((c for c in lib.cells if c.name == el.cell), None)
        if found is None:
            print('   warning: %s of library %s is missing' % (el.cell, el.library or '(the current one)'))
            continue
        for x, m in tops(lib, found, seen + (path,)):
            yield x, el.matrix if m is None else None


# ---- picture ----------------------------------------------------------------------------------------------------

CREASE = math.cos(math.radians(28))     # flatter edges are left out: 26.5 degrees isn't shown on the screen, 30 is


def edges(el, m):
    """Pairs of points with the normals of the faces on both sides, for hiding and for outlines."""
    seen = {}
    for f in faces(el):
        n = normal(f[0])
        s = math.sqrt(dot(n, n)) or 1
        n = tuple(x / s for x in n)
        for ring in f:
            for a, b in zip(ring, ring[1:] + ring[:1]):
                a, b = tuple(round(x, 4) + 0.0 for x in a), tuple(round(x, 4) + 0.0 for x in b)
                if a != b:
                    seen.setdefault((min(a, b), max(a, b)), []).append(n)
    return seen


def picture(f, cell, path):
    from PIL import Image, ImageDraw
    things = [(e, m) for e, m in tops(f, cell) if e.kind not in (0x11, 0x12)]
    shown = [e for e in cell.tops() if e.kind in (0x11, 0x12)]
    views = shown[-1].parts if shown and shown[-1].kind == 0x12 else shown[-1:]
    four = len(views) == 4
    W, H = 1037, 791                                                                # the drawing area of our screen
    img = Image.new('RGB', (W, H), 'white')
    if not views:
        iso = [(-.7071, .7071, 0), (-.4082, -.4082, .8165), (.5774, .5774, .5774), (0, 0, 0)]
        views = [None]
    # where the program puts the four views: top is below left, front above left, left above right
    where = {1: (0, 1), 2: (0, 0), 3: (1, 0), 20: (1, 1)}
    for v in views:
        rows = v.parts[0].data if v else iso
        w, h = (W // 2, H // 2) if four else (W, H)
        x0, y0 = [a * b for a, b in zip(where.get(v.parts[1].view, (0, 0)), (w, h))] if four else (0, 0)
        img.paste(one(things, rows, w, h, Image, ImageDraw), (x0, y0))
    if four:
        g = ImageDraw.Draw(img)
        g.line([(W // 2, 0), (W // 2, H)], 'black')
        g.line([(0, H // 2), (W, H // 2)], 'black')
    img.convert('P', palette=Image.ADAPTIVE, colors=32).save(path)


def one(things, rows, w, h, Image, ImageDraw):
    sx, sy = 7.55 * w / 1037, 7.9 * h / 791                                         # as measured on the screen
    img = Image.new('RGB', (w, h), 'white')
    g = ImageDraw.Draw(img)
    deep = {}

    def move(p, m):
        return p if m is None else tuple(dot(m[i], p) + m[3][i] for i in range(3))

    def flat(p, m=None):
        p = move(p, m)
        return w / 2 + sx * dot(rows[0], p), h / 2 - sy * dot(rows[1], p), dot(rows[2], p)

    def paint(ring3):                                                               # fill the depth of one flat face
        n = normal(ring3[0])
        if abs(n[2]) < 1e-9:
            return
        c = -dot(n, ring3[0][0])
        ys = [p[1] for p in ring3[0]]
        for y in range(max(0, math.ceil(min(ys))), min(h - 1, math.floor(max(ys))) + 1):
            xs = []
            for ring in ring3:
                for a, b in zip(ring, ring[1:] + ring[:1]):
                    if (a[1] <= y) != (b[1] <= y):
                        xs.append(a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                for x in range(max(0, math.ceil(a)), min(w - 1, math.floor(b)) + 1):
                    z = -(n[0] * x + n[1] * y + c) / n[2]
                    if z > deep.get((x, y), -1e9):
                        deep[x, y] = z

    def stroke(points, colour, hide, dash=0, width=0):
        run = 0
        for a, b in zip(points, points[1:]):
            n = max(1, int(max(abs(a[0] - b[0]), abs(a[1] - b[1]))))
            if n > 9000:
                continue
            for i in range(n + 1):
                x, y, z = (p + (q - p) * i / n for p, q in zip(a, b))
                x, y, run = round(x), round(y), run + 1
                if (dash == 1 and run % 14 > 9 or dash == 2 and run % 16 in (10, 11, 14, 15)) and width < 2:
                    continue
                if not (0 <= x < w and 0 <= y < h):
                    continue
                if hide:                                                            # look at the neighbours: an edge is as deep as its face
                    near = min(deep.get((x + i, y + j), -1e9) for i in (-1, 0, 1) for j in (-1, 0, 1))
                    if z < near - .15:
                        continue
                if width > 1:
                    g.rectangle([x - (width - 1) // 2, y - (width - 1) // 2, x + width // 2, y + width // 2], fill=colour)
                else:
                    img.putpixel((x, y), colour)

    for top, m in things:                                                           # each object hides only its own lines
        if top.kind not in (0x14, 0x0c) + SOLIDS:
            continue
        parts = [x for x in (top.parts if top.kind == 0x0c else [top]) if not patches(x)]
        deep.clear()
        for e in parts:
            for f in faces(e):
                paint([[flat(p, m) for p in ring] for ring in f])
        joined = {}                                                                 # loose faces in a set count as neighbours
        for e in parts:
            for ab, ns in edges(e, m).items():
                joined.setdefault(ab, (e, []))[1].extend(ns)
        for (a, b), (e, ns) in joined.items():
            turn = [dot(rows[2], n if m is None else [dot(m[i], n) for i in range(3)]) for n in ns]
            sharp = len(ns) != 2 or dot(ns[0], ns[1]) < CREASE
            if sharp or turn[0] * turn[1] < -1e-9:
                stroke([flat(a, m), flat(b, m)], COLOURS.get(e.colour, BLACK), True)
    for e, m in things:
        c = COLOURS.get(e.colour, OWN.get(e.kind, BLACK)) if e.colour is not None else OWN.get(e.kind, BLACK)
        for q in patches(e):
            for t, middle, col in ((0, 0, GREEN), (1, 0, GREEN), (.5, 1, BLUE)):         # a straight middle line is dashed
                rows_ = q.rows
                stroke([flat(bezier([bezier(r, i / 32) for r in rows_], t), m) for i in range(33)], col, False,
                       middle and len(rows_[0]) == 2)
                stroke([flat(bezier([bezier(r, t) for r in rows_], i / 32), m) for i in range(33)], col, False,
                       middle and len(rows_) == 2)
        if e.kind in (0x82, 0x84, 0x88, 0x8c, 0x8d):
            stroke([flat(p, m) for p in line(e)], c, False, e.style or 0, e.width or 0)
        elif e.kind == 0x93:
            for x in e.parts:
                stroke([flat(p, m) for p in line(x)], c, False)
        elif e.kind == 0x87:
            stroke([flat(add(e.data[0], e.data[1], s), m) for s in (-300, 300)], c, False)
        elif e.kind == 0x01 and len(e.data) == 1:                                   # the four rows of a matrix aren't shown
            x, y, _ = flat(e.data[0], m)
            g.rectangle([x - 1, y - 1, x + 1, y + 1], fill=c)
        elif e.kind == 0x06:
            stroke([flat(p, m) for p in e.parts[1].data], c, False)
        elif e.kind == 0x44:
            stroke([flat(p, m) for p in e.parts[1].data], c, False)
        elif e.kind == 0x42:
            x, y, _ = flat(e.parts[1].data[0], m)
            g.rectangle([x - 1, y - 1, x + 1, y + 1], fill=c)
        elif e.kind == 0x16:                                                        # only the box of each letter: the letters are in the program
            for i in range(len(e.word)):
                a = add(e.place, e.along, i)
                stroke([flat(p, m) for p in (a, add(a, e.height), add(add(a, e.height), e.along, .7),
                                             add(a, e.along, .7), a)], c, False)
        elif e.kind == 0x40:
            for a, b in hatch(e):
                stroke([flat(a, m), flat(b, m)], c, False)
        elif e.kind == 0x10:
            for x in e.parts[1:]:
                for l in x.parts or [x]:
                    stroke([flat((p[0], p[1], 0), m) for p in l.data], BLACK, False)
    return img


def hatch(e):
    """Lines of a hatch, in the plane of the shape (only looked at for shapes that lie flat)."""
    rings = [x.data for x in e.parts[0].parts] if e.parts[0].kind == 0x93 else [line(e.parts[0])[:-1]]
    s = e.parts[1]
    t = math.radians(s.angle + 90)                                                  # the angle counts from the y axis of the drawing
    u, v = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
    rot = [[(p[0] * u[0] + p[1] * u[1], p[0] * v[0] + p[1] * v[1]) for p in r] for r in rings]
    ys = [p[1] for r in rot for p in r]
    z, out, y = rings[0][0][2], [], math.ceil(min(ys) / s.step) * s.step
    while y < max(ys):
        xs = sorted(a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
                    for r in rot for a, b in zip(r, r[1:] + r[:1]) if (a[1] <= y) != (b[1] <= y))
        for a, b in zip(xs[::2], xs[1::2]):
            out.append(tuple((q * u[0] + y * v[0], q * u[1] + y * v[1], z) for q in (a, b)))
        y += s.step
    return out


# ---- a line for each object ---------------------------------------------------------------------------------------

def seen(view):
    v = getattr(view.parts[1], 'view', None)
    return VIEWS.get(v, 'kind %s' % v)


def say(el):
    def pts(d): return ' '.join('(%s)' % ', '.join('%g' % round(x, 4) for x in p) for p in d)
    k, out = el.kind, str(el)
    if el.name:
        out += ' "%s"' % el.name
    if el.colour is not None:
        out += ', colour %d, width %d, %s' % (el.colour, el.width, STYLES.get(el.style, el.style))
    if k == 0x88:
        out += ' round (%s), from %g over %g degrees, radius %g' % (
            pts(el.data[:1])[1:-1], el.start, el.sweep, math.dist(el.data[0], el.data[1]))
    elif k == 0x84:
        out += ' of degree %d: %s' % (len(el.data) - 1, pts(el.data))
    elif k in (0x01, 0x05, 0x82, 0x83, 0x87, 0x8c, 0x97):
        out += ' ' + pts(el.data)
    elif k == 0x0a:
        out += ' of degree %d by %d' % (len(el.rows) - 1, len(el.rows[0]) - 1)
    elif k in (0x0e, 0x14, 0x0c, 0x8d, 0x93):
        out += ' of %d: %s' % (len(el.parts), ', '.join(sorted({str(x) for x in el.parts})))
    elif k == 0x15:
        out += ' to %s in library %s, matrix %s' % (el.cell, el.library or '(the current one)', pts(el.matrix))
    elif k == 0x16:
        out += ' "%s" at %s, height %g, step %g, font %d' % (
            el.word, pts([el.place]), math.hypot(*el.height), math.hypot(*el.along), el.parts[0].font)
        st = el.parts[0]
        out += ', point at %s %s%s' % ({1: 'bottom', 2: 'middle', 3: 'top'}[st.up], {1: 'left', 2: 'centre', 3: 'right'}[st.across],
                                       ', 2D element' if st.flat else '')
    elif k == 0x11:
        out += ' ' + seen(el)
    elif k == 0x12:
        out += ': ' + ', '.join(seen(x) for x in el.parts)
    elif k == 0x40:
        s = el.parts[1]
        out += ' of a %s, angle %g, step %g, pattern %d' % (el.parts[0], s.angle, s.step, s.pattern)
    elif k in (0x41, 0x42, 0x44):
        out += ' strength and colours %s %s' % (pts([el.parts[0].data]), pts(el.parts[1].data) if len(el.parts) > 1 else '')
    elif k in SOLIDS:
        made = ', '.join(str(x) for x in el.parts[:-1] if x.kind not in (0x31, 0x21))
        if el.parts[0].kind == 0x21:
            made = ', '.join(str(x) for x in el.parts[0].parts)
        if k in (0x3c, 0x3d, 0x3e) and el.parts[1].kind == 0x21:
            made = '%s by %s' % (el.parts[0], ', '.join(str(x) for x in el.parts[1].parts))
        out += ' from %s' % made
        if k == 0x36:
            out += ', %g degrees' % el.angle
        out += ', finished: %s' % ('no' if el.finished is None else '%s with %d faces' % (el.finished, len(faces(el)))
                                   if el.finished.kind == 0x14 else '%d patches' % len(patches(el)))
    return out


def main(args):
    want, solid, bad = None, False, 0
    if args[:1] == ['-p']:
        want, args = args[1], args[2:]
    if args[:1] == ['-m']:
        solid, args = True, args[1:]
    for path in args:
        try:
            f = File(path)
        except (Trouble, struct.error, OSError) as e:
            print('%s: %s' % (path, e))
            bad = 1
            continue
        print('%s: %s, %d cell%s%s' % (path, 'library' if f.library else 'drawing', len(f.cells),
                                       's' * (len(f.cells) != 1), ', locked' if f.locked else ''))
        for c in f.cells:
            print(' %s %s, %s' % (c.name or '-', c.date, {1: 'mm', 10: 'cm', 1000: 'm', 25.4: 'inches'}.get(c.unit, '%g mm' % c.unit)))
            for el in c.tops():
                print('   ' + say(el))
                if solid and (el.kind == 0x14 or el.kind in SOLIDS):
                    print('      volume %.4f, area %.4f' % measure(el))
            if want:
                name = os.path.splitext(os.path.basename(path))[0] + ('-' + c.name.lower() if c.name else '')
                picture(f, c, os.path.join(want, name + '.png'))
        for x in f.complaints:
            print('   NOT UNDERSTOOD: ' + x)
            bad = 1
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
