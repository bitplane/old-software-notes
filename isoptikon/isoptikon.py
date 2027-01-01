#!/usr/bin/python3 -I
"""Read a drawing of Isoptikon 2.0 (.iso, not a CD image) to its last byte.

  isoptikon.py FILE...              one line a file: number of objects, or what is wrong
  isoptikon.py -l FILE              list every object
  isoptikon.py -s OUT.svg FILE      draw the sheet as SVG, one unit of the drawing's dots each
  isoptikon.py -m FILE              which formula makes each curve, and how far its stored points are from it

Anything the notes in format.md do not know is an error, never skipped.
"""
import math, struct, sys
from xml.sax.saxutils import escape

SHAPES = 'CSegmentObj CLine CCircleObj CArcObj CPointObj CAngle CRectObj CPolyObj CTriangle'.split()
CURVES = 'CCurve CGraphObj'.split()
CUBICS = 'CIsopticOne CIsopticTwo CIsopticConic CIsopticSingular'.split()
RECTS = {0: 'frame made by Logo and Frame', 10000: 'parallelogram', 10030: 'rectangle', 10010: 'upright rectangle', 10050: 'rhombus', 301: 'trapezium'}


class Bad(Exception):
    pass


CODEPAGE = 'cp1252'   # the file doesn't say; it's that of the machine that wrote it. The maker's samples are Greek: -cp1253


class Archive:
    def __init__(self, data):
        self.d, self.p, self.next, self.classes, self.schema = data, 0, 1, {}, {}

    def get(self, form):
        form = '<' + form
        n = struct.calcsize(form)
        if self.p + n > len(self.d):
            raise Bad('file ends early')
        v = struct.unpack_from(form, self.d, self.p)
        self.p += n
        return v if len(v) > 1 else v[0]

    def raw(self, n):
        if self.p + n > len(self.d):
            raise Bad('file ends early')
        self.p += n
        return self.d[self.p - n:self.p]

    def string(self):
        n = self.get('B')
        if n == 255:
            n = self.get('H')
            if n >= 0xfffe:
                raise Bad('string length %04x' % n)
        return self.raw(n).decode(CODEPAGE, 'replace')

    def points(self, n):
        if not 0 <= n <= 100000:
            raise Bad('%d points' % n)
        return [self.get('2d') for _ in range(n)]

    def object(self):
        t = self.get('H')
        if t == 0xffff:
            schema, n = self.get('2H')
            if n > 40:
                raise Bad('class name of %d letters' % n)
            c = self.raw(n).decode('ascii', 'replace')
            expect(schema, (1, 2) if c == 'CGraphObj' else (1,), 'version of ' + c)
            self.classes[self.next] = c
            self.schema[c] = schema
            self.next += 1
        else:
            c = self.classes.get(t & 0x7fff) if t & 0x8000 else None
            if c is None:
                raise Bad('object tag %04x' % t)
        self.next += 1
        return c


def expect(v, allowed, what):
    if v not in allowed:
        raise Bad('%s is %r' % (what, v))
    return v


def rgb(v):
    expect(v >> 24, (0,), 'top byte of a colour')
    return '#%02x%02x%02x' % (v & 255, v >> 8 & 255, v >> 16 & 255)


def look(a, o):
    o['frame'] = expect(a.get('H'), (0, 1), 'frame on')
    style, o['width'], h, c = a.get('4I')
    o['dash'] = expect(style, range(5), 'pen style')
    expect(h, (0, 1, 2), 'pen height')
    o['colour'] = rgb(c)
    o['fill'] = expect(a.get('H'), (0, 1), 'fill on')
    style, c, hatch = a.get('3I')
    expect((style, hatch), ((0, 0),), 'brush')
    o['fillcolour'] = rgb(c)


def read_object(a, first):
    at = a.p
    c = a.object()
    if (c == 'CAxes') != first:
        raise Bad(c + (' is first' if first else ' is not first'))
    o = {'class': c, 'at': at, 'box': a.get('4d'), 'active': expect(a.get('H'), (0, 1), 'active')}
    if c == 'CAxes':
        expect(a.get('d'), (1.0,), 'first number of the axes')
        o['origin'], o['unit'], o['size'] = a.get('2i'), a.get('2i'), a.get('2i')
        o['marks'], o['show'] = a.get('2d'), expect(a.get('i'), (0, 1, 2), 'axes shown')
        o['colour'] = rgb(a.get('I'))
    elif c in SHAPES:
        look(a, o)
        o['points'] = a.points(a.get('i'))
        want = {'CSegmentObj': 2, 'CLine': 2, 'CCircleObj': 2, 'CArcObj': 4, 'CPointObj': 2, 'CAngle': 3, 'CRectObj': 4, 'CTriangle': 3}
        if len(o['points']) != want.get(c, len(o['points'])):
            raise Bad('%s with %d points' % (c, len(o['points'])))
        if c in ('CCircleObj', 'CArcObj', 'CPointObj'):
            o['radius'] = a.get('d')
        if c == 'CArcObj':
            o['sweep'] = a.get('d')
        if c == 'CPointObj':
            o['mark'] = expect(a.get('i'), (0, 1, 2), 'point mark')
        if c == 'CRectObj':
            o['kind'] = RECTS[expect(a.get('i'), RECTS, 'kind of parallelogram')]
        if c == 'CPolyObj':
            o['centre'] = a.get('2d')
    elif c in CURVES + CUBICS:
        look(a, o)
        expect(a.get('i'), (0,), 'points before the pieces')
        o['pieces'] = []
        for _ in range(a.get('H')):
            expect(a.object(), ('Compo',), 'piece')
            expect(a.get('H'), (0,), 'first word of a piece')
            o['pieces'].append(a.points(a.get('i')))
        if c in CUBICS:
            o['abcd'], o['six'], o['turn'], o['centre'], o['seven'] = a.points(4), a.get('6d'), a.get('4d'), a.get('2d'), a.get('7d')
            expect(a.get('i'), (-1,), 'last number of the cubic')
        elif c == 'CGraphObj' and a.schema[c] == 1:
            o['old'] = a.string()      # written by a version before 2.0
        else:
            expect(a.get('i'), ((1,) if c == 'CCurve' else (0,)), 'curve or graph')
            o['which'], o['steps'], o['from'], o['to'], o['angle'], o['scale'] = a.get('2i4d')
            o['matrices'] = []
            for _ in range(2):
                expect(a.get('2i'), ((3, 3),), 'size of a matrix')
                o['matrices'].append([a.get('3d') for _ in range(3)])
            o['parameters'] = [(a.string(), a.get('i'), a.get('d')) for _ in range(a.get('i'))]
            o['formula'] = a.string()
    elif c == 'CTextObj':
        expect(a.get('H'), (0,), 'word before the text size')
        o['size'], o['align'] = a.get('i'), expect(a.get('i'), (0, 1, 2), 'text alignment')
        o['bold'], o['italic'], o['underline'], o['strike'] = (expect(b, (0, 1), 'text style') for b in a.raw(4))
        o['colour'], o['font'], o['text'] = rgb(a.get('I')), a.string(), a.string()
    elif c == 'CMetaObj':
        o['emf'] = a.raw(a.get('I'))
        if o['emf'][40:44] != b' EMF':
            raise Bad('not an EMF picture')
    elif c == 'CPict':
        head = a.raw(a.get('I'))
        size, o['wide'], o['high'], _, o['bits'], packed, n = struct.unpack_from('<IiiHHII', head)
        expect((size, packed), ((40, 0),), 'head of the bitmap')
        o['dib'] = head, a.raw(n or (o['wide'] * o['bits'] + 31) // 32 * 4 * abs(o['high']))
    else:
        raise Bad('class ' + c)
    return o


def read(data):
    a = Archive(data)
    out = []
    n = a.get('H')
    try:
        for i in range(n):
            out.append(read_object(a, i == 0))
    except Bad as e:
        raise Bad('object %d of %d, near byte %d: %s' % (len(out) + 1, n, a.p, e))
    if a.p != len(data):
        raise Bad('%d bytes left over' % (len(data) - a.p))
    return out


# --- formulas, only sin, cos and the like, worked out here and never run as a program

def formula(o):
    """(names, functions of t) of the formula a curve uses; None when it needs more than this small reader knows."""
    import ast, re
    text = re.sub(r'/\*.*?\*/|//[^\r\n]*', ' ', o['formula'], flags=re.S)
    found = re.findall(r'\b(Point|Real)\s+(\w+)\s*\(\s*Real\s+(\w+)\s*\)\s*=\s*([^;]*)', text)
    if o['which'] >= len(found):
        return None
    kind, _, var, body = found[o['which']]
    tree = ast.parse(' '.join(body.replace('^', '**').split()), mode='eval').body
    env = dict((n, v) for n, _, v in o['parameters'])
    funcs = {n: getattr(math, n) for n in 'sin cos tan asin acos atan sqrt exp log sinh cosh tanh'.split()}

    def val(e, t):
        if isinstance(e, ast.Constant) and isinstance(e.value, (int, float)):
            return e.value
        if isinstance(e, ast.Name):
            return t if e.id == var else math.pi if e.id == 'pi' else env[e.id]
        if isinstance(e, ast.UnaryOp):
            return -val(e.operand, t) if isinstance(e.op, ast.USub) else val(e.operand, t)
        if isinstance(e, ast.BinOp):
            x, y = val(e.left, t), val(e.right, t)
            return {'Add': lambda: x + y, 'Sub': lambda: x - y, 'Mult': lambda: x * y, 'Div': lambda: x / y, 'Pow': lambda: x ** y}[type(e.op).__name__]()
        if isinstance(e, ast.Call) and isinstance(e.func, ast.Name) and e.func.id in funcs:
            return funcs[e.func.id](*[val(q, t) for q in e.args])
        raise KeyError(ast.dump(e)[:40])
    if kind == 'Point':
        return lambda t: (val(tree.elts[0], t), val(tree.elts[1], t))
    return lambda t: (t, val(tree, t))


def place(o, p):
    m1, m2 = o['matrices']
    x, y = (sum(m2[r][c] * v for c, v in enumerate((p[0], p[1], 1))) * o['scale'] for r in (0, 1))
    return tuple(m1[r][0] * x + m1[r][1] * y + m1[r][2] for r in (0, 1))


def misfit(o):
    """Largest distance from a stored point to the nearest point worked out from the formula at the same steps."""
    f = formula(o)
    if f is None:
        return None
    made = []
    for i in range(o['steps'] + 1):
        try:
            made.append(place(o, f(o['from'] + (o['to'] - o['from']) * i / o['steps'])))
        except (ZeroDivisionError, ValueError, OverflowError):
            pass
    return max(min(math.dist(p, q) for q in made) for piece in o['pieces'] for p in piece)


# --- picture

def svg(objects):
    ax = objects[0]
    (ox, oy), (ux, uy), (w, h) = ax['origin'], ax['unit'], ax['size']
    X = lambda p: '%.2f,%.2f' % (ox + ux * p[0], oy - uy * p[1])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d"><rect width="100%%" height="100%%" fill="white"/>' % (w, h)]
    if ax['show']:
        c = ax['colour']
        out.append('<path d="M0 %d H%dM%d 0V%d" stroke="%s" fill="none"/>' % (oy, w, ox, h, c))
        if ax['show'] == 2:
            for k, (o0, u, end) in enumerate(((ox, ux, w), (oy, uy, h))):
                for i in range(-o0 // u, (end - o0) // u + 1):
                    if i:
                        out.append('<text x="%.1f" y="%.1f" font-size="12" fill="%s">%d</text>' % ((ox + ux * i - 4, oy + 18, c, i) if k == 0 else (ox + 7, oy - uy * -i + 4, c, -i)))
    dash = ['', '18 6', '3 3', '9 6 3 6', '9 3 3 3 3 3']
    for o in objects[1:]:
        c = o['class']
        if 'frame' in o:
            st = 'stroke="%s" stroke-width="%d" fill="%s"' % (o['colour'] if o['frame'] else 'none', max(1, o['width']), o['fillcolour'] if o['fill'] else 'none')
            if o['dash'] and o['width'] <= 1:
                st += ' stroke-dasharray="%s"' % dash[o['dash']]
            open_ = st.replace('fill="%s"' % (o['fillcolour'] if o['fill'] else 'none'), 'fill="none"')
        p = o.get('points')
        if any(not math.isfinite(v) for q in p or [] for v in q):
            continue
        if c in ('CSegmentObj', 'CLine'):
            out.append('<path d="M%s L%s" %s/>' % (X(p[0]), X(p[1]), st))
        elif c == 'CAngle':
            out.append('<path d="M%s L%s L%s" %s/>' % (*map(X, p), open_))   # the program never fills an angle or an arc
        elif c in ('CTriangle', 'CRectObj', 'CPolyObj'):
            out.append('<path d="M%s Z" %s/>' % (' L'.join(map(X, p)), st))
        elif c == 'CCircleObj':
            out.append('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" %s/>' % (ox + ux * p[0][0], oy - uy * p[0][1], ux * o['radius'], uy * o['radius'], st))
        elif c == 'CArcObj':
            r = o['radius']
            out.append('<path d="M%s A%.2f %.2f 0 %d %d %s" %s/>' % (X(p[1]), ux * r, uy * r, abs(o['sweep']) > math.pi, o['sweep'] < 0, X(p[2]), open_))
        elif c == 'CPointObj':
            x, y, r = ox + ux * p[0][0], oy - uy * p[0][1], ux * o['radius']
            if o['mark'] != 1:
                out.append('<circle cx="%.2f" cy="%.2f" r="%.2f" %s/>' % (x, y, r, st))
            if o['mark'] != 2:
                out.append('<path d="M%.2f %.2f h%.2f M%.2f %.2f v%.2f" %s/>' % (x - r, y, 2 * r, x, y - r, 2 * r, open_))
        elif 'pieces' in o:
            for q in o['pieces']:
                out.append('<path d="M%s" %s/>' % (' L'.join(map(X, q)), open_))
        elif c == 'CTextObj':
            l, t, r, b = o['box']
            if ux:
                pos = [(l, 'start'), ((l + r) / 2, 'middle'), (r, 'end')][o['align']]
                size = o['size'] * 96 / 72
                deco = ' '.join(n for n, k in (('underline', 'underline'), ('line-through', 'strike')) if o[k])
                for i, line in enumerate(o['text'].split('\r\n')):
                    out.append('<text x="%.1f" y="%.1f" text-anchor="%s" font-family="%s" font-size="%.1f" fill="%s"%s%s%s>%s</text>' % (
                        ox + ux * pos[0], oy - uy * t + size * (i * 1.13 + .85), pos[1], escape(o['font'], {'"': ''}), size, o['colour'],
                        ' font-weight="bold"' if o['bold'] else '', ' font-style="italic"' if o['italic'] else '',
                        ' text-decoration="%s"' % deco if deco else '', escape(line)))
        else:
            l, t, r, b = o['box']
            out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="grey"/>' % (ox + ux * l, oy - uy * t, ux * (r - l), uy * (t - b)))
    return '\n'.join(out + ['</svg>'])


def main(args):
    global CODEPAGE
    if args and args[0].startswith('-cp'):
        CODEPAGE = args.pop(0)[1:]
    mode = args.pop(0) if args and args[0][:1] == '-' else ''
    target = args.pop(0) if mode == '-s' else None
    bad = 0
    for f in args:
        with open(f, 'rb') as h:
            data = h.read()
        name = f.split('/')[-1]
        try:
            objects = read(data)
        except Bad as e:
            print('%s: WRONG %s' % (name, e))
            bad = 1
            continue
        if mode == '-s':
            with open(target, 'w') as h:
                h.write(svg(objects))
        elif mode == '-m':
            for o in objects:
                if 'formula' in o:
                    try:
                        m = misfit(o)
                        print(name, o['class'], 'formula', o['which'], 'steps', o['steps'], 'worst distance %.2g' % m if m is not None else 'not worked out')
                    except (KeyError, SyntaxError, AttributeError) as e:
                        print(name, o['class'], 'not worked out:', e)
        else:
            print('%s: %d objects, read to the end' % (name, len(objects)))
            if mode == '-l':
                for o in objects:
                    print(' ', ', '.join('%s %s' % (k, '%d bytes' % len(v) if isinstance(v, bytes) else [len(q) for q in v] if k == 'pieces' else v) for k, v in o.items() if k != 'dib'))
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
