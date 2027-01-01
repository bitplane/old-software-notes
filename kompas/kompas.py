#!/usr/bin/env python3
"""Read KOMPAS-3D V8 files (.frw .cdw .m3d) to the last byte and draw them.

  kompas.py FILE...              list what is in each file, complain about anything unknown
  kompas.py -p OUT.png FILE      draw it (flat drawing, or the finished faces of a part)
  kompas.py -v OUT.png FILE      take out the preview picture the program stored
  kompas.py -t FILE              list the streams

Everything is little-endian. Every field below was seen in files we saved with
KOMPAS-3D LT V8 Plus; "raw" marks bytes that are read but not understood.
"""
import math, struct, sys

BIG = 1.0e300


class Bad(Exception):
    pass


# ---------------------------------------------------------------- container
class Container:
    def __init__(s, data):
        s.data = d = data
        if d[:2] != b'KF':
            raise Bad('not a KF file')
        s.fmt, s.version, s.block, table, n, nroot, zero = struct.unpack_from('<HHHIIII', d, 2)
        if s.fmt != 0x133 or s.version != 0x800 or s.block != 0x1000 or zero:
            raise Bad('header differs: %x %x %x %x' % (s.fmt, s.version, s.block, zero))
        e = [struct.unpack_from('<IH', d, table + 6 * i) for i in range(n)]
        root = struct.unpack_from('<%dI' % nroot, d, table + 6 * n)
        at = 24
        for o, l in e:                      # the blocks lie one after another
            if o != at:
                raise Bad('gap before the block at %x' % o)
            at += l
        if at != table or table + 6 * n + 4 * nroot != len(d):
            raise Bad('bytes left over in the file')
        used = set(root)
        get = lambda i: d[e[i][0]:e[i][0] + e[i][1]]
        r = R(b''.join(get(i) for i in root))
        r.want('804330' '33010008' '00' '0000')
        s.kind = {1: 'cdw', 2: 'frw', 4: 'm3d'}.get(r.u2(), '?')
        r.want('01')
        s.streams, s.order, dirs, left = {}, [], [''], [r.u4()]
        while any(left):
            r.want('02')
            tag = r.raw(3).hex()
            r.want('33010008' '01')
            parent = r.u2()
            r.want('00')
            name = r.text() if r.u1() else str(r.u2())
            path = dirs[parent] + '/' + name
            left[parent] -= 1
            if tag == '001f4f':
                ids = [r.u4() for _ in range(r.u4())]
                r.want('0000')
                used.update(ids)
                s.streams[path] = b''.join(get(i) for i in ids)
                s.order.append(path)
            elif tag == '807f57':
                r.want('01')
                dirs.append(path)
                left.append(r.u4())
            else:
                raise Bad('directory tag ' + tag)
        s.last = r.u4()
        r.end('directory')
        if used != set(range(n)):
            raise Bad('unused blocks %s' % (set(range(n)) - used))
        s.dirs = dirs


# ---------------------------------------------------------------- bytes
class R:
    """A stream of bytes with the program's own way of saving objects."""

    def __init__(s, b, first=1):
        s.b, s.p, s.reg = b, 0, [None] * first

    def u1(s): s.p += 1; return s.b[s.p - 1]
    def u2(s): return s._n('<H', 2)
    def i2(s): return s._n('<h', 2)
    def u4(s): return s._n('<I', 4)
    def i4(s): return s._n('<i', 4)
    def f(s): return s._n('<f', 4)
    def d(s): return s._n('<d', 8)
    def ds(s, n): return [s.d() for _ in range(n)]

    def _n(s, f, n):
        if s.p + n > len(s.b):
            raise Bad('stream too short at %x' % s.p)
        s.p += n
        return struct.unpack_from(f, s.b, s.p - n)[0]

    def raw(s, n):
        if s.p + n > len(s.b):
            raise Bad('stream too short at %x' % s.p)
        s.p += n
        return s.b[s.p - n:s.p]

    def want(s, hexes):
        """bytes that were the same in every file"""
        w = bytes.fromhex(hexes)
        at = s.p
        g = s.raw(len(w))
        if g != w:
            raise Bad('at %x: %s, expected %s' % (at, g.hex(' '), w.hex(' ')))

    def text(s): return s.raw(s.u2()).decode('cp1251')

    def end(s, what):
        if s.p != len(s.b):
            raise Bad('%s: %d bytes left at %x: %s' % (what, len(s.b) - s.p, s.p, s.b[s.p:s.p + 40].hex(' ')))

    # an object: 3 bytes class (0x80 in the first: it gets a number and can be pointed at)
    def obj(s, only=None):
        at = s.p
        flag = s.u1()
        tag = s.raw(2).hex()
        o = {'tag': tag, 'at': at}
        if flag not in (0, 0x80):
            raise Bad('at %x: no object here: %s' % (at, s.b[at:at + 30].hex(' ')))
        if flag:
            o['no'] = len(s.reg)
            s.reg.append(o)
        if only and tag not in only.split():
            raise Bad('at %x: class %s, expected %s' % (at, tag, only))
        if tag not in CLASS:
            raise Bad('at %x: unknown class %s: %s' % (at, tag, s.b[at:at + 60].hex(' ')))
        o['k'], fn = CLASS[tag]
        fn(s, o)
        return o

    # a pointer: 0 none, 1 and a number: an earlier one, 2: the object itself follows
    def ptr(s, only=None):
        k = s.u1()
        if k == 0:
            return None
        if k == 1:
            n = s.u2()
            if n >= len(s.reg) or s.reg[n] is None:
                raise Bad('at %x: points at object %d of %d' % (s.p, n, len(s.reg)))
            return s.reg[n]
        if k != 2:
            raise Bad('at %x: no pointer: %s' % (s.p - 1, s.b[s.p - 1:s.p + 30].hex(' ')))
        return s.obj(only)

    def list(s, only=None):
        s.want('01')
        return [s.ptr(only) for _ in range(s.u4())]


# ---------------------------------------------------------------- classes
CLASS = {}


def cls(tag, name):
    def deco(fn):
        CLASS[tag] = (name, fn)
        return fn
    return deco


def box2(r): return r.ds(4)
def box3(r): return r.ds(6)


def place2(r):
    """x, y, then the two axes, then whether it is a plain one"""
    return r.ds(6) + [r.u1()]


# ---- plain flat curves
@cls('520b', 'line')
def _(r, o): o['c'] = ('line', r.ds(4))


@cls('4708', 'segment')
def _(r, o): o['c'] = ('line', r.ds(4))


@cls('180d', 'circle')
def _(r, o): o['c'] = ('circle', r.ds(3))


@cls('6a10', 'arc')
def _(r, o): o['c'] = ('arc', r.ds(5))          # centre, radius, start, sweep


@cls('7814', 'ellipse')
def _(r, o):
    o['c'] = ('ellipse', r.ds(8))               # centre, axis directions, half axes


@cls('0f36', 'ellipse arc')
def _(r, o):
    e = r.ptr('7814')
    a, b = r.ds(2)
    o['dir'] = r.i2()
    o['len'] = r.d()
    o['box'] = box2(r)
    o['c'] = ('ellarc', e['c'][1] + [a, b, o['dir']])


@cls('696e', 'endless')
def _(r, o): o['c'] = ('endless', r.ds(4))


def poly(r, o, n): return [r.ds(2) for _ in range(n)]


@cls('7978', 'polyline')
def _(r, o):
    p = poly(r, o, r.u2() + 1)
    o['len'], o['box'], o['closed'] = r.d(), box2(r), r.u1()
    r.want('%02x00' % (len(p) if o['closed'] else len(p) - 1))
    o['c'] = ('poly', p + p[:1] * o['closed'])


@cls('181c', 'bezier')
def _(r, o):
    p = poly(r, o, r.u2() + 1)                  # handle, point, handle; ...
    o['len'], o['box'], o['closed'] = r.d(), box2(r), r.u1()
    o['last'] = r.u2()
    o['c'] = ('bezier', p, o['closed'])


@cls('0575', 'nurbs')
def _(r, o):
    p = poly(r, o, r.u2() + 1)
    o['len'], o['box'], o['closed'] = r.d(), box2(r), r.u1()
    o['order'] = k = r.u2()
    m = r.u4() + 1
    w = r.ds(len(p))
    t = r.ds(m)
    o['kind'] = r.u2()
    o['t'] = r.ds(2)
    o['c'] = ('nurbs', p, w, t, k)


@cls('161e', 'hermite')
def _(r, o):
    n = r.u2() + 1
    p = poly(r, o, n)
    o['len'], o['box'], o['closed'] = r.d(), box2(r), r.u1()
    t = r.ds(r.u4() + 1)
    o['c'] = ('hermite', p, t, poly(r, o, n))


@cls('740c', 'contour')
def _(r, o):
    o['box'] = box2(r)
    o['range'], o['len'] = r.ds(2)              # length: -1 if not yet worked out
    o['closed'] = r.u2()
    o['c'] = ('contour', [c['c'] for c in [r.ptr() for _ in range(r.u4())] if c])


@cls('5030', 'part of a curve')
def _(r, o):
    o['of'], o['v'], o['dir'], o['len'], o['box'] = r.ptr(), r.ds(2), r.i2(), r.d(), box2(r)
    o['c'] = o['of']['c']


@cls('051a', 'round curve on a surface')
def _(r, o): o['raw'] = r.ds(12); o['c'] = None


@cls('7d53', 'stretched')
def _(r, o): o['c'] = r.ptr()['c']; o['map'] = r.ds(2)


# ---- drawing objects: layer, style, curve
def simple(tag, name, curve, tail):
    @cls(tag, name)
    def _(r, o):
        o['layer'], o['style'] = r.u4(), r.u2()
        o['c'] = r.obj(curve)['c']
        o['held'] = [r.ptr() for _ in range(tail - 1)]  # points and numbers shared with others by the rules of a sketch
        q = r.u1()                              # 3: cut into pieces by the views of a part: seen, not seen
        o['pieces'] = [r.list() for b in (1, 2) if q & b]
        if q & ~3:
            raise Bad('at %x: pieces %x' % (r.p, q))


@cls('2b2c', 'point of a sketch')
def _(r, o): o['x'], o['y'] = r.ptr('3729'), r.ptr('3729')


@cls('3729', 'number of a sketch')
def _(r, o): o['v'] = r.d()


def rule(tag, name, n):
    @cls(tag, name)
    def _(r, o):
        r.want('00')
        o['on'] = [r.ptr() for _ in range(n)]


rule('001e', 'level', 1)
rule('6571', 'upright', 1)


def shaped(tag, name, curve, rest):
    @cls(tag, name)
    def _(r, o):
        o['layer'], o['style'] = r.u4(), r.u2()
        o['c'] = r.ptr(curve)['c']
        r.want('00')
        rest(r, o)


simple('0017', 'Line', '520b', 3)
simple('015c', 'Circle', '180d', 3)
simple('1f23', 'Arc', '6a10', 5)
simple('6836', 'Endless', '696e', 2)
simple('723f', 'Polyline', '7978', 1)
simple('1f3d', 'Ellipse', '7814', 9)
simple('205a', 'Ellipse arc', '0f36', 11)
shaped('0731', 'Contour', '740c', lambda r, o: None)
shaped('7e69', 'Spline', '181c 0575', lambda r, o: r.want('0000' if o['c'][0] == 'bezier' else '0000000000'))


@cls('7853', 'Rectangle')
def _(r, o):
    o['layer'], o['style'] = r.u4(), r.u2()
    o['c'] = r.ptr('740c')['c']
    r.want('00')
    o['size'] = r.ds(6)                         # height, width, corner, direction
    r.want('00000000')


@cls('3253', 'Polygon')
def _(r, o):
    o['layer'], o['style'] = r.u4(), r.u2()
    o['c'] = r.ptr('740c')['c']
    r.want('00')
    o['sides'], o['at'], o['x'] = r.u2(), r.ds(4), r.d()
    r.want('0000000000')


@cls('6e4c', 'Point')
def _(r, o):
    o['layer'] = r.u4()
    o['c'], o['turn'] = ('point', r.ds(2)), r.ds(2)
    o['style'] = r.u2()
    r.want('00')


@cls('1e7c', 'Offset curve')
def _(r, o):
    o['layer'], o['by'], o['sides'], o['of'] = r.u4(), (r.f(), r.f()), r.u1(), r.ptr()
    o['in'] = r.list() + r.list()               # one side, other side


def hatch_style(r, o):
    o['style'], o['step'], o['angle'], o['base'] = r.u2(), r.f(), r.f(), r.ds(2)
    r.want('00000000000000' 'ff' '01')              # width of a band, colour: not varied
    o['x'] = r.u1()


CLASS['7d68'] = 'hatch style', hatch_style


@cls('1278', 'fill')
def _(r, o): o['rgb'] = tuple(r.raw(3)); r.want('00')


@cls('1e66', 'Hatch')
def _(r, o):
    o['layer'], o['s'], o['clock'] = r.u4(), r.ptr('7d68 1278'), r.d()
    o['x'] = r.raw(8)
    o['edges'] = r.list()
    r.want('000000000001')
    o['l2'] = r.list()


@cls('6452', 'Macro')
def _(r, o):
    o['layer'], o['box'], o['box0'] = r.u4(), box2(r), box2(r)
    o['in'] = r.list() + r.list() + r.list() + r.list()
    r.want('000000000000')


# ---- letters
@cls('5472', 'font')
def _(r, o):
    o['at'], o['x'] = r.u2(), r.u2()
    if r.u1() not in (0, 255):
        raise Bad('font: first byte')
    r.want('ff' * 24)
    o['rgb'] = r.raw(5)
    r.want('00000000')
    o['h'], o['wide'], o['font'] = r.f(), r.f(), r.text()
    o['tail'] = r.raw(9)
    o['colour'] = tuple(o['tail'][:3])           # the letters' own colour, red first
    o['italic'], o['underline'], o['bold'] = bool(o['tail'][4] & 8), bool(o['tail'][4] & 16), bool(o['tail'][4] & 4)


def mark(tag, name, n):
    @cls(tag, name)
    def _(r, o): o['at'], o['x'] = r.u2(), r.raw(n)




@cls('393a', 'height')
def _(r, o):
    o['at'] = r.u2()
    r.want('0101')
    o['font'], o['h'], o['w'] = r.text(), r.f(), r.f()


mark('4d21', 'letter colour', 6)
mark('3f2a', 'bold', 2)
mark('5b28', 'underline', 2)
for t in '1c07 1c57 1c00 6753 541b 041b 531b 6703 6754 7c42 7c45 525a'.split():
    mark(t, 'mark ' + t, 2)


@cls('2058', 'text that follows something else')
def _(r, o):
    o['at'], o['of'], o['is'] = r.u2(), ident(r), None
    r.want('01')
    o['is'] = r.text()
    r.want('010000000000')
    o['next'] = r.u4()


def ident(r):
    """what a link points at: a code and a clock reading that serves as a number"""
    return r.u4(), r.d()


def item(r, o):
    o['w'] = r.u4(), r.f(), r.f(), r.f()
    o['text'] = r.text()
    r.want('01')
    o['marks'] = [r.ptr() for _ in range(r.u4())]
    o['size'] = [r.f() for _ in range(4)]
    r.want('00')


CLASS['5078'] = 'text part', item


@cls('037a', 'dimension text')
def _(r, o):
    item(r, o)                                  # its own text is what comes after the value
    f = o['flags'] = r.u2()
    o['brackets'] = r.u1()
    o['parts'] = {}
    for bit, what in (1, 'before'), (2, 'value'), (4, 'tolerance'), (8, 'unit'):
        if f & bit:
            r.want('01')
            t = r.text()
            r.want('01')
            o['parts'][what] = t, [r.ptr() for _ in range(r.u4())]
            r.want('00')
    o['signs'] = [r.ptr() for b in (16, 32) if f & b]
    if f & ~0x303f:
        raise Bad('dimension text flags %x' % f)


def textline(r, o):
    r.want('01')
    o['parts'] = [r.ptr('5078 037a') for _ in range(r.u4())]
    r.want('0101000000')
    o['size'] = [r.f() for _ in range(4)]
    r.want('0000ffff')
    o['no'], o['gap'] = r.u2(), r.f()
    o['bits'] = r.u1()                          # 32; 33 in some of the maker's drawings
    if o['tag'] == '4370':
        o['x'] = r.raw(8)
    else:
        r.want('ff00ffffff')


CLASS['7e74'] = 'text line', textline
CLASS['4370'] = 'dimension line of text', textline


def placed(r, o):
    o['layer'], o['x8'], o['at'] = r.u4(), r.raw(8), r.ds(6)


@cls('7e70', 'Text')
def _(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['line'] = r.ptr('7e74')
    o['linked'] = r.u4(), r.u1()                # 1, 1 when the text is taken from a cutting line


@cls('5a71', 'Text in a cell')
def _(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['line'] = r.ptr('7e74 4370')


@cls('1358', 'dimension text place')
def _(r, o):
    placed(r, o)
    r.want('00')
    o['line'] = r.ptr('4370')


def arrowed(tag, name, curve):
    @cls(tag, name)
    def _(r, o):
        o['layer'], o['style'] = r.u4(), r.u2()
        o['c'] = r.obj(curve)['c']
        r.want('00000000')
        o['ends'] = r.u2(), r.u2()              # 50 nothing, 51 arrow, ...


arrowed('071c', 'line with ends', '520b')
arrowed('1828', 'arc with ends', '6a10')
arrowed('0657', 'circle with ends', '180d')


def dim(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['box'], o['value'], o['x2'] = box2(r), r.d(), r.u2()


@cls('0e24', 'Linear dimension')
def _(r, o):
    dim(r, o)
    o['lines'] = [r.ptr() for _ in range(5)]    # dimension line, shelf, extension lines
    o['text'] = r.obj('1358')
    o['fit'] = r.text()                         # tolerance class, as H7
    o['to'] = r.ds(2)                           # second point, counted from the first
    o['x7'] = r.raw(7)


@cls('0a23', 'Angle dimension')
def _(r, o):
    dim(r, o)
    o['lines'] = [r.ptr() for _ in range(5)]
    o['text'] = r.obj('1358')
    o['to'] = r.ds(4)
    r.want('0000')
    o['x'] = r.u1()


def round_dim(r, o):
    dim(r, o)
    o['lines'] = [r.ptr() for _ in range(5)]
    o['text'] = r.obj('1358')
    o['fit'] = r.text()
    r.want('00')
    o['lines'].append(r.ptr('1828'))            # an arc drawn on when the edge itself is too short


CLASS['4809'] = 'Diameter dimension', round_dim
CLASS['2c76'] = 'Radius dimension', round_dim


@cls('5812', 'Height dimension')
def _(r, o):
    dim(r, o)
    o['lines'] = [r.ptr() for _ in range(4)]
    o['x3'] = r.u2()
    o['lines'] += [r.obj('071c'), r.obj('071c')]
    o['text'] = r.obj('1358')
    r.want('00' * 18)


# ---- marks
@cls('7211', 'Axis line')
def _(r, o):
    o['layer'], o['style'], o['c'] = r.u4(), r.u2(), r.obj('520b')['c']
    r.want('000000')
    o['dash'] = [(r.d(), r.u4()) for _ in range(4)]     # overshoot, gap, dot, dash
    o['x'] = r.raw(12)


@cls('4668', 'Centre mark')
def _(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['box'], o['lines'] = box2(r), [r.ptr('7211'), r.ptr('7211')]
    o['x'] = r.raw(4)
    o['cross'] = r.d()
    r.want('00000000')


@cls('7f33', 'Cutting line')
def _(r, o):
    o['layer'], o['x8'] = r.u4(), r.raw(8)
    o['points'] = poly(r, o, r.u4())
    o['text'] = r.obj('7e70')
    o['x'] = r.ds(4)
    o['x3'] = r.raw(3)


@cls('4c1e', 'View arrow')
def _(r, o):
    o['layer'], o['x8'], o['lines'], o['text'] = r.u4(), r.raw(8), [r.obj('071c')], r.obj('7e70')
    r.want('0000')


@cls('056c', 'Surface mark')
def _(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['box'] = box2(r)
    r.want('00')
    o['lines'], o['x'] = r.list(), r.u1()
    o['text'] = r.ptr('7e70')
    o['tail'] = r.raw(5)


@cls('7534', 'polyline with ends')
def _(r, o):
    o['layer'], o['style'], o['c'] = r.u4(), r.u2(), r.obj('7978')['c']
    r.want('00000000')
    o['ends'] = r.u2(), r.u2()


def leader(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['box'], o['ends'], o['lines'] = box2(r), (r.u2(), r.u2()), r.list()
    r.want('01')
    o['branches'] = []
    for _ in range(r.u4()):
        r.want('01')
        o['x'] = r.ds(2)
        o['branches'].append(r.obj('7534'))
    r.want('0000')
    o['text'] = r.ptr('7e70')
    r.want('0000000000' if o['tag'] == '0d17' else '000000000800000000')


@cls('7a60', 'Datum mark')
def _(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['box'], o['lines'] = box2(r), [r.obj('071c'), r.obj('7534')]
    o['text'] = r.obj('7e70')
    r.want('0000')


@cls('246d', 'cells')
def _(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['box'], o['lines'] = box2(r), r.list('071c')
    r.want('01')
    o['cells'] = [[r.f() for _ in range(4)] for _ in range(r.u4())]
    o['texts'] = r.list('5a71')


@cls('076c', 'Tolerance frame')
def _(r, o):
    placed(r, o)
    o['q'] = r.u1()
    o['box'] = box2(r)
    r.want('0001')
    o['branches'] = []
    for _ in range(r.u4()):
        r.want('01')
        o['x'] = r.u1(), r.ds(2)                # 2?; the point it stands on, on the sheet
        o['branches'].append(r.obj('7534'))
    o['table'] = r.ptr('246d')
    o['tail'] = r.u2()


CLASS['2d16'] = 'Position leader', leader
CLASS['0d17'] = 'Leader', leader


# ---- layers and views
@cls('0d60', 'layer')
def _(r, o): o['no'], o['state'], o['rgb'], o['name'], o['note'] = r.u4(), r.u1(), r.raw(4), r.text(), r.text()


def view(r, o):
    o['state'] = r.u1()
    r.want('01')                                # local axes: place, 1 the one in use, name
    o['axes'] = [(r.ds(6), r.u1(), r.text()) for _ in range(r.u4())]
    o['layers'] = r.list('0d60')
    m = r.ds(13)
    o['scale'], o['at'], o['matrix'] = m[0], m[7:9], m
    o['box'], o['box0'] = box2(r), box2(r)
    o['geometry'], o['helpers'], o['marks'], o['l4'] = r.list(), r.list(), r.list(), r.list()


CLASS['5471'] = 'fragment', view


@cls('453a', 'system view')
def _(r, o): view(r, o); r.want('00000000'); o['name'], o['note'] = r.text(), r.text()


@cls('2e5b', 'view')
def _(r, o):
    view(r, o)
    r.want('00000000')
    o['name'], o['note'], o['no'], o['part'] = r.text(), r.text(), r.u4(), r.ptr('1e27')
    o['x'] = r.f()
    r.want('00')


@cls('1e27', 'view of a part')
def _(r, o):
    o['in'] = []
    for _ in range(r.u4()):
        n = r.u4(), r.u4(), r.u4()              # part, operation, face or edge
        o['in'].append((n, r.ptr(), r.u1()))    # 1: hidden, 2: where smooth faces meet
    o['box'], o['box0'] = box2(r), box2(r)
    r.want('00')
    o['order'] = [r.ptr() for _ in range(r.u4())]
    r.want('000000000000')
    o['hatch'] = [r.ptr('1e66') for _ in range(r.u4())]     # the cut faces of a section, finished
    r.want('00000000000000' '0300')
    o['x'] = r.raw(7)                           # third number: 8, and 1 more if hidden lines are drawn
    o['how'] = r.ptr('082f 1924 267e')


def source(r, o): r.want('00000000'); o['id'] = r.raw(9)   # the same in all our files


@cls('082f', 'standard view')
def _(r, o):                                    # the first view: names the part
    source(r, o)
    o['file'], o['file2'], o['x2'], o['side'] = r.text(), r.text(), r.raw(2), r.text()
    o['m'] = r.ds(16)
    r.want('0001')


@cls('1924', 'projected view')
def _(r, o):                                    # points at the first view
    source(r, o)
    r.want('01')
    o['of'] = r.ptr('1e27')
    o['side'] = r.u4()
    r.want('01')


@cls('267e', 'section view')
def _(r, o):
    source(r, o)
    r.want('00')
    o['of'], o['line'] = r.ptr('1e27'), r.ptr('7f33')       # the view and the cutting line on it
    r.want('0000000001')
    o['path'] = r.ptr('740c')['c']
    o['face'] = r.u4(), r.u4(), r.u4()
    r.want('01')
    hatch_style(r, o)
    o['faces'] = [(r.u4(), r.ptr('1e66')) for _ in range(r.u4())]   # part, hatch
    r.want('000001')


# ---------------------------------------------------------------- solids
def name(r):
    """where a face, edge or corner comes from: operation number, code"""
    return [r.u4() for _ in range(r.u1())], r.u1()


def surface(tag, what, extra):
    @cls(tag, what)
    def _(r, o):
        o['box'], o['place'] = box3(r), r.ds(12)        # origin, x, y and z axis
        o['size'], o['uv'] = r.ds(extra), r.ds(4)


surface('1e60', 'plane', 0)
surface('5d14', 'cylinder', 2)                  # radius, height
surface('4818', 'cone', 3)                      # radius, half angle, height
surface('2e62', 'sphere', 1)
surface('665d', 'torus', 2)                     # big radius, small radius


@cls('1634', 'flat curve in space')
def _(r, o): o['place'], o['c'] = r.ds(12), r.ptr()['c']


@cls('6957', 'lofted')
def _(r, o): o['box'], o['v'], o['ends'] = box3(r), r.ds(2), [r.ptr('1634'), r.ptr('1634')]


@cls('3c7c', 'spring')
def _(r, o):
    o['box'], o['v'], o['of'], o['place'] = box3(r), r.ds(2), r.ptr('1634'), r.ds(12)
    o['size'] = r.ds(3)                         # radius, step, radius
    r.want('00' * 40 + '01')


@cls('2949', 'arc in space')
def _(r, o): o['place'], o['v'], o['dir'] = r.ds(12), r.ds(3), r.i4()       # radius, two angles


@cls('5908', 'part of a path')
def _(r, o): o['of'], o['raw'] = r.ptr('2949'), r.raw(99)


@cls('157c', 'path')
def _(r, o): o['of'], o['v'] = r.ptr('5908'), r.ds(2)


@cls('460e', 'swept')
def _(r, o): o['box'], o['v'], o['of'], o['along'] = box3(r), r.ds(2), r.ptr('1634'), r.ptr('157c')


@cls('6546', 'curve on a surface')
def _(r, o): o['on'], o['c'] = r.ptr(), r.ptr()['c']


@cls('6d77', 'where two surfaces meet')
def _(r, o):
    o['a'], o['b'] = r.obj('6546'), r.obj('6546')
    o['sort'], o['tol'] = r.u2(), r.d()


@cls('040b', 'corner')
def _(r, o): o['name'], o['p'], o['tol'] = name(r), r.ds(3), r.d()


@cls('1343', 'edge')
def _(r, o): o['name'], o['c'], o['same'], o['ends'] = name(r), r.ptr('6d77'), r.u1(), [r.ptr('040b'), r.ptr('040b')]


@cls('687d', 'loop')
def _(r, o): o['edges'] = [(r.ptr('1343'), r.u1()) for _ in range(r.u4())]; o['box'] = box2(r)


@cls('6e66', 'face')
def _(r, o):
    o['name'], o['same'], o['on'], o['x'] = name(r), r.u1(), r.ptr(), r.u1()
    o['loops'] = [r.ptr('687d') for _ in range(r.u4())]


@cls('3962', 'shell')
def _(r, o): o['x'] = r.u1(); o['faces'] = [r.ptr('6e66') for _ in range(r.u4())]


def colour(r): return r.raw(4), r.raw(6)        # rgb0; six per cent values


def named(r, o): o['name'], o['x'], o['is'] = name(r), r.u4(), r.ptr()


CLASS['697c'] = 'named corner', named
CLASS['0814'] = 'named edge', named


@cls('0f11', 'named face')
def _(r, o): named(r, o); o['colour'] = colour(r); r.want('000001')


@cls('7a0c', 'names of an operation')
def _(r, o): o['op'] = r.u4(); o['of'] = [r.ptr() for _ in range(r.u4())]


def body(r):
    r.reg = [None] * r.u4()
    o = {'k': 'body', 'count': r.u4(), 'shells': []}
    while r.p < len(r.b):
        n = r.b.find(bytes.fromhex('ffffffff02003962'), r.p)
        if n < 0:                               # nothing solid left
            o['end'] = r.raw(len(r.b) - r.p)
            break
        o['x%d' % len(o['shells'])] = r.raw(n - r.p)
        r.want('ffffffff')
        sh = r.ptr('3962')
        r.want('01')
        sh['names'] = [r.list('7a0c') for _ in range(r.u4())]
        r.want('01')
        o['shells'].append(sh)
    return o


# ---- the triangles kept for the screen
def triangles(r):
    """list of faces: name, corners, normals, triangles (three numbers each)"""
    faces = []
    r.want('01')
    for _ in 'curved', 'flat':
        for _ in range(r.u4()):
            r.want('01')
            col = colour(r)
            r.want('00')
            r.u4()
            r.want('01')
            for _ in range(r.u4()):
                r.want('0101')
                f = {'name': name(r), 'size': r.ds(3), 'normal': r.ds(3), 'flat': r.u1(), 'colour': col}
                r.want('01' '00000000')
                f['p'] = [(r.f(), r.f(), r.f()) for _ in range(r.u4())]
                f['n'] = [(r.f(), r.f(), r.f()) for _ in range(r.u4())]
                f['t'] = [(r.u4(), r.u4(), r.u4()) for _ in range(r.u4())]
                r.want('01')
                for _ in range(r.u4()):         # strips
                    r.want('01')
                    q = [r.u4() for _ in range(r.u4())]
                    f['t'] += [(q[i], q[i + 1], q[i + 2]) if i % 2 == 0 else (q[i + 1], q[i], q[i + 2])
                               for i in range(len(q) - 2)]
                r.want('00000000' '01' '00000000')
                f['t'] += [(r.u4(), r.u4(), r.u4()) for _ in range(r.u4())]
                faces.append(f)
    if r.u1():
        r.ds(9)                                 # box and size of the whole
    return faces


# ---- the list of operations
OPS = {'3c66': 'mirrored operation', '6f7e': 'sketch of a helix', '7a50': 'given plane', '7041': 'origin', '5377': 'sketch', '0135': 'plane at a distance',
       '7f12': 'extrusion, first', '7f0a': 'extrusion, added', '2d36': 'extrusion, cut', '1778': 'turning',
       '131f': 'loft', '6405': 'sweep', '0473': 'helix', '0c68': 'rounding', '3f2c': 'chamfer', '4d48': 'shell',
       '3418': 'pattern', '415f': 'mirrored body', '4658': 'draft', '2525': 'rib', '137a': 'cut by a surface',
       '717d': 'thread sign'}


def operations(b):
    """[(what, number, name, raw)]. The head of each record is known, of the rest
    only the sizes in format.md, so the rest is handed out as it is."""
    r = R(b)
    r.want('80622c')
    r.ds(12)
    r.want('0001')
    n, out, at = r.u4(), [], []
    p = r.p
    while p < len(b) - 12:                      # a record: 02 80 class, 00/01 01, number, name with a space in front
        if b[p:p + 2] == b'\x02\x80' and b[p + 2:p + 4].hex() in OPS and b[p + 5] == 1 and b[p + 13:p + 14] == b' ' and b[p + 12] == 0:
            at.append(p)
            p += 10
        p += 1
    for a, e in zip(at, at[1:] + [len(b)]):
        q = R(b)
        q.p = a + 2
        what = OPS[q.raw(2).hex()]
        q.raw(2)
        no, _, t = q.u4(), q.u1(), q.text()
        flags = q.u4()                          # 0x100: the step is excluded from the part
        if flags & ~0x100:
            raise Bad('operation flags %x' % flags)
        q.u4()
        q.want('33010008')
        out.append((what, no, t.strip() + (' [excluded]' if flags else ''), b[q.p:e]))
    if len(out) != n and not any(o[0] in ('pattern',) for o in out):
        raise Bad('%d operations found, %d counted' % (len(out), n))
    return out


# ---------------------------------------------------------------- the small streams
def sizes(b, *n):
    if len(b) not in n:
        raise Bad('length %d, expected %s' % (len(b), n))


def titles(b):
    """/202/65535: what is written in the title block: {cell: [lines]}"""
    r = R(b)
    r.want('0100000000000000')
    o = {'size': r.u4(), 'times': r.u4()}
    o['lying'] = r.u2()                         # 1: the sheet lies on its side
    r.want('0000')
    o['sheet'] = r.f(), r.f()
    o.update(form=r.text(), form2=r.text(), style=r.d(), x=r.u4(), cells={})
    if r.p == len(b):
        return o                                # nothing written, or a form without cells
    r.want('01')
    for _ in range(r.u4()):
        n = r.u4()
        r.want('01')
        lines = []
        for _ in range(r.u4()):
            t = r.text()
            r.want('01')
            [r.ptr() for _ in range(r.u4())]
            lines.append(t)
            r.want('00')
        o['cells'][n] = lines
    r.end('title block')
    return o


def part_name(b):
    """/100: name, number, colour, material, density, then the default colours"""
    r = R(b)
    o = {'name': r.text(), 'mark': r.text(), 'colour': colour(r)}
    o['fine'] = r.ds(2)
    o['material'], o['density'] = r.text(), r.d()
    r.want('00' * 16)
    o['colours'] = [(r.text(), r.raw(12)) for _ in range(r.u4())]
    r.end('part name')
    return o


def picture(b):
    """/2: the stored picture, a TIFF"""
    i = b.index(b'MM\0*')
    r = R(b)
    o = {'pos': (r.u4(), r.u4()), 'name': r.text()}
    r.want('ffffff00')
    n = r.u4()
    if i != r.p:
        raise Bad('no picture')
    o['tiff'] = r.raw(n)
    r.want('04000000')
    o['mark'], o['name'], o['t3'], o['t4'] = r.text(), r.text(), r.text(), r.text()
    r.end('picture')
    return o


def when(b):
    f = lambda d, t: '%04d-%02d-%02d %02d:%02d:%02d' % (1980 + (d >> 9), d >> 5 & 15, d & 31, t >> 11, t >> 5 & 63, t & 31)
    d1, t1, d2, t2 = struct.unpack('<4H', b)
    return f(d1, t1), f(d2, t2)


# ---------------------------------------------------------------- the whole file
class File:
    def __init__(s, path):
        s.path, s.bad, s.notes, s.rough = path, [], None, None
        s.c = Container(open(path, 'rb').read())
        s.sketchreg = [None, None, None]
        s.views, s.body, s.mesh, s.sketches = [], None, [], {}
        s.ops, s.title, s.about, s.part, s.dates, s.pic, s.sheet = [], None, None, None, None, None, {}
        reg = [None]
        for n in s.c.order:
            b = s.c.streams[n]
            try:
                reg = s.stream(n, b, reg)
            except Bad as e:
                s.bad.append('%s: %s' % (n, e))

    def stream(s, n, b, reg):
        a = n.split('/')
        short = n[n.index('/', 10):] if n.startswith('/160/150/') and n.count('/') > 3 else n
        if '/115/' in n and '/100/' in n:
            if a[-1] == '65535':                # a sketch: its numbers start at 3 and go on in the next one
                reg = [None] if short == n else s.sketchreg
            r = R(b)
            r.reg = reg
            r.want('02')
            o = r.obj('5471 453a 2e5b')
            r.end('view')
            if short == n:
                s.views.append(o)
            else:
                s.sketches[int(a[3])] = o
                s.last = o
            if a[-1] == '65535':                # the numbers go on from view to view; of the system view only its own
                reg = [None] + ([o] if 'no' in o else [])
        elif short == '/2': s.pic = picture(b)
        elif short.endswith('/_DI_D'): sizes(b, 8); s.dates = when(b)
        elif short.endswith('/20255'): r = R(b); s.about = r.text(); r.end('about')
        elif short in ('/114',): sizes(b, 2)
        elif short == '/106':
            sizes(b, 2256)                      # letter styles, the same in all our files
        elif short == '/124':                   # named groups: name and the numbers of the members
            r = R(b)
            r.want('01')
            s.groups = []
            for _ in range(r.u4()):
                name = r.text()
                r.want('0101000000')
                r.u4()
                members = []
                for _ in range(r.u4()):
                    r.want('01')
                    members.append(r.u2())
                s.groups.append((name, members))
            r.end('groups')
        elif short == '/120': sizes(b, 11)
        elif short == '/133': sizes(b, 0)
        elif short == '/115/122': sizes(b, 32)
        elif short == '/115/222': sizes(b, 4)
        elif short == '/115/220':
            r = R(b)
            s.notes = r.obj('7e74')             # technical requirements, one part a line
            r.u2()
            r.end('requirements')
        elif short == '/115/221':
            r = R(b)
            r.u1()                              # 24 with a bracketed sign
            s.rough = r.ptr('5a71')
            r.raw(2)
            r.end('roughness')
        elif short == '/129':                   # rules of a sketch
            r = R(b)
            r.reg = s.sketchreg
            r.want('01')
            v = [r.ptr('3729') for _ in range(r.u4())]
            s.last['rules'] = v, r.list()
            r.end('rules')
        elif short == '/241': sizes(b, 5)
        elif n == '/500/100':
            r = R(b)
            r.want('01')
            s.links = []
            for _ in range(r.u4()):             # a section view and its cutting line, its title and the letter
                r.want('00')
                a = ident(r)
                r.want('01')
                s.links.append((a, r.u4() if a[0] == 0x5e01 else ident(r)))
            r.end('links')
        elif n == '/230': s.linked = b
        elif n == '/240': r = R(b); s.link = r.text(), r.text(); r.want('0000'); r.end('link')
        elif n == '/202/65535': s.title = titles(b)
        elif a[1] == '201':
            s.sheet[int(a[3])] = b
            sizes(b, 2, 3, 4, 8, 134, 146)
        elif n == '/100': s.part = part_name(b)
        elif n == '/140': sizes(b, 145)
        elif n == '/160/150/_FD_F':
            pass
        elif n == '/160/110': r = R(b); s.body = body(r); r.end('body')
        elif n.endswith('/Triangle'): r = R(b); s.mesh += triangles(r); r.end('triangles')
        elif n == '/160/157/158': sizes(b, 4)
        elif n == '/160/130': s.ops = operations(b)
        else:
            raise Bad('unknown stream, %d bytes' % len(b))
        return reg


# ---------------------------------------------------------------- saying what is there
def objects(v):
    out = list(v['geometry']) + list(v['helpers']) + list(v['marks']) + list(v['l4'])
    if v.get('part'):
        out += [q for _, q, off in v['part']['in'] if off <= (v['part']['x'][4] & 1) and q['tag'] != '6e4c'] + v['part']['hatch']
    return out


SYMBOL = {1: '\u00b0', 2: '\u2300', 0x1a: '\u25ce', 0x4d: 'R'}     # signs out of the program's symbol font


def signs(text, marks):
    """put the signs in; raising and lowering is left out"""
    out, m = '', {q['at']: q for q in marks if q}
    taken = {q['at']: q['is'] for q in marks if q and q['tag'] == '2058'}
    for i, ch in enumerate(text):
        if i in taken:                          # letters of a cutting line, over the view made with it
            out += taken[i]
            continue
        q = m.get(i + 1)                        # a mark counts from 1 and stands on a character 1
        if ch != '\x01':
            out += ch
        elif q and q['tag'] == '7c42':
            out += SYMBOL.get(q['x'][1], '<%d>' % q['x'][1])
    return out


def words(o):
    """all texts inside an object"""
    if isinstance(o, dict):
        if o.get('k') == 'text part':
            yield signs(o['text'], o['marks'])
        if o.get('k') == 'dimension text':
            p = o['parts']
            t = ''.join(SYMBOL.get(q['x'][1], '?') for q in o['signs'] if q['tag'] == '7c42')
            yield (signs(*p['before']) if 'before' in p else '') + t
            yield ''.join(signs(*p[k]) for k in ('value', 'tolerance', 'unit') if k in p) + signs(o['text'], o['marks'])
        for k, v in o.items():
            if k not in ('of', 'c', 'on'):
                yield from words(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            yield from words(v)


def show(f):
    print('%s: %s, %d bytes, %s' % (f.path.split('/')[-1], f.c.kind, len(f.c.data), ' / '.join(f.dates or ())))
    if f.part:
        p = f.part
        print('   part %r, number %r, %s, %g g/cm3, colour %02x%02x%02x' % ((p['name'], p['mark'], p['material'], p['density']) + tuple(p['colour'][0][:3])))
    for what, no, t, raw in f.ops:
        if what not in ('given plane', 'origin'):
            print('   %3d %s (%s)' % (no, what, t))
    if f.body:
        for sh in f.body['shells']:
            k = {}
            for q in sh['faces']:
                k[q['on']['k']] = k.get(q['on']['k'], 0) + 1
            print('   finished shape: %d faces: %s' % (len(sh['faces']), ', '.join('%d %s' % (v, a) for a, v in k.items())))
    if f.mesh:
        print('   %d faces as %d triangles' % (len(f.mesh), sum(len(m['t']) for m in f.mesh)))
    for v in f.views + [f.sketches[k] for k in sorted(f.sketches)]:
        k = {}
        for o in objects(v):
            k[o['k']] = k.get(o['k'], 0) + 1
        if v['tag'] != '453a' or k:
            print('   %s%s scale %g at %g,%g layers %s: %s' % (v['k'], ' %d %r' % (v['no'], v['name']) if 'name' in v and 'no' in v else '', v['scale'], v['at'][0], v['at'][1],
                  [l['name'] for l in v['layers']][1:], ', '.join('%d %s' % (n, a) for a, n in k.items())))
        t = [w for w in (''.join(words(o)) for o in v['marks'] + v['l4']) if w]
        if t:
            print('      texts: ' + ' | '.join(t))
    for name, m in getattr(f, 'groups', []):
        print('   group %r: objects %s' % (name, ', '.join(map(str, m))))
    if f.notes:
        print('   requirements: ' + ' / '.join(words(f.notes)))
    if f.rough:
        print('   all other surfaces: ' + ''.join(words(f.rough)))
    if f.title:
        print('   title block', f.title['cells'])
    for e in f.bad:
        print('   NOT UNDERSTOOD', e)


# ---------------------------------------------------------------- pictures
# Colour, width and dashes of the line styles by the number in the file, as in the
# program's own preview pictures. The number the program shows is another one:
# 1 Основная 0, 2 Тонкая 1, 3 Осевая 2, 4 Штриховая 3, 6 вспомогательная 8, 7 4, 8 5, 9 7, 10 6, 11 9, 12 10
K = (0, 0, 0)
STYLE = {0: ((0, 0, 255), 2, None), 1: (K, 1, None), 2: ((255, 128, 0), 1, (15, 1.5, 1.5, 1.5)), 3: (K, 1, (4, 1.5)),
         4: ((0, 128, 128), 2, None), 5: (K, 1, (12, 1.5, 1.5, 1.5, 1.5, 1.5)), 6: ((0, 0, 255), 2, (12, 2, 1.5, 2)),
         7: ((0, 0, 255), 2, (5, 2)), 8: ((150, 150, 150), 1, None), 9: (K, 1, None), 10: (K, 1, (20, 3)),
         16387: ((255, 0, 0), 1, (15, 1.5, 1.5, 1.5))}


def flat(c):
    """a curve as a list of chains of points"""
    k = c[0]
    if k == 'line':
        return [[tuple(c[1][:2]), tuple(c[1][2:])]]
    if k == 'poly':
        return [[tuple(p) for p in c[1]]]
    if k == 'circle':
        c = ('arc', c[1] + [0, 2 * math.pi])
    if c[0] == 'arc':
        x, y, r, a, b = c[1]
        return [[(x + r * math.cos(a + b * i / 72), y + r * math.sin(a + b * i / 72)) for i in range(73)]]
    if k in ('ellipse', 'ellarc'):
        x, y, ux, uy, vx, vy, p, q = c[1][:8]
        a, b = (0, 2 * math.pi) if k == 'ellipse' else c[1][8:10]
        if k == 'ellarc' and (b - a) * c[1][10] < 0:
            b += 2 * math.pi * c[1][10]
        o = []
        for i in range(97):
            t = a + (b - a) * i / 96
            u, v = p * math.cos(t), q * math.sin(t)
            o.append((x + u * ux + v * vx, y + u * uy + v * vy))
        return [o]
    if k == 'bezier':                           # handle, point, handle; handle, point, handle; ...
        p = c[1] + (c[1][:3] if c[2] else [])
        o = []
        for i in range(1, len(p) - 3, 3):
            a, b, d, e = p[i:i + 4]
            for j in range(25):
                t = j / 24
                o.append(tuple((1 - t) ** 3 * a[m] + 3 * t * (1 - t) ** 2 * b[m] + 3 * t * t * (1 - t) * d[m] + t ** 3 * e[m] for m in (0, 1)))
        return [o]
    if k == 'nurbs':
        p, w, t, n = c[1:]
        lo, hi = t[n - 1], t[len(p)]
        o = []
        for s in range(201):
            u = lo + (hi - lo) * s / 200
            i = max(j for j in range(n - 1, len(p)) if t[j] <= u and t[j] < t[j + 1])
            d = [(p[j][0] * w[j], p[j][1] * w[j], w[j]) for j in range(i - n + 1, i + 1)]
            for r in range(1, n):
                for j in range(n - 1, r - 1, -1):
                    q = i - n + 1 + j
                    f = t[q + n - r] - t[q]
                    f = (u - t[q]) / f if f else 0
                    d[j] = tuple((1 - f) * g + f * h for g, h in zip(d[j - 1], d[j]))
            o.append((d[-1][0] / d[-1][2], d[-1][1] / d[-1][2]))
        return [o]
    if k == 'contour':
        return [q for x in c[1] for q in flat(x)]
    return []


def pieces(o):
    """[(chain, style, end marks)] and [(text, x, y, ux, uy, height)] of one drawing object.
    A mark has its own place and axes; what is inside is counted from there."""
    c, t = [], []

    def put(m, x, y): return m[0] + x * m[2] + y * m[4], m[1] + x * m[3] + y * m[5]

    def inside(m, a):
        x, y = put(m, a[0], a[1])
        return [x, y] + [a[i] * m[2 + j] + a[i + 1] * m[4 + j] for i in (2, 4) for j in (0, 1)]

    def text(q, m):
        p = q['line']['parts']
        i = [j for a in p for j in a['marks'] if j and j['k'] == 'font']
        h = i[0]['h'] if i else max([a['size'][1] for a in p] + [5]) * .67
        a = inside(m, q['at'])
        t.append((''.join(words(p)), a[0], a[1], a[2], a[3], h))

    def go(q, m):
        if not isinstance(q, dict):
            return
        k = q['k']
        if k == 'Hatch':
            return hatch(q)
        if k in ('Text', 'dimension text place', 'Text in a cell'):
            return text(q, m)
        if isinstance(q.get('at'), list) and len(q['at']) >= 6:
            m = inside(m, q['at'])
        if k == 'Cutting line':
            for a, b in (q['points'][:2], q['points'][:-3:-1]):     # drawn at both ends only, 10 mm outwards
                n = math.dist(a, b) or 1
                e = [a[i] + (a[i] - b[i]) * 10 / n for i in (0, 1)]
                c.append(([put(m, *a), put(m, *e)], 0, None))
                x, y = put(m, *e)
                t.append((''.join(words(q['text'])), x, y, 1, 0, 7))
            return
        if q.get('c') and q['c'][0] != 'point':
            for ch in flat(q['c']):
                c.append(([put(m, *x) for x in ch], q.get('style', 1), q.get('ends')))
        elif q.get('c'):
            x, y = put(m, *q['c'][1])
            c.append(([(x - 1, y), (x + 1, y)], 0, None))
            c.append(([(x, y - 1), (x, y + 1)], 0, None))
        for a in ('lines', 'in', 'branches', 'texts'):
            for x in q.get(a) or ():
                go(x, m)
        for a in ('text', 'table'):
            if isinstance(q.get(a), dict):
                go(q[a], m)

    def hatch(q):
        s = q['s']
        edges = [ch for e in q['edges'] if e and e.get('c') for ch in flat(e['c'])]
        if 'rgb' in s or not s['step']:
            return
        a = math.radians(s['angle'])
        ux, uy, vx, vy = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
        seg = [((p[0] - s['base'][0], p[1] - s['base'][1]), (r[0] - s['base'][0], r[1] - s['base'][1])) for ch in edges for p, r in zip(ch, ch[1:])]
        rows = {}
        for p, r in seg:
            v0, v1 = p[0] * vx + p[1] * vy, r[0] * vx + r[1] * vy
            u0, u1 = p[0] * ux + p[1] * uy, r[0] * ux + r[1] * uy
            lo, hi = sorted((v0, v1))
            for n in range(math.ceil(lo / s['step'] - 1e-9), math.floor(hi / s['step'] - 1e-9) + 1):
                v = n * s['step']
                if v1 != v0 and lo <= v < hi:
                    rows.setdefault(n, []).append(u0 + (u1 - u0) * (v - v0) / (v1 - v0))
        for n, us in rows.items():
            us.sort()
            v = n * s['step']
            for x, y in zip(us[::2], us[1::2]):
                c.append(([tuple(s['base'][i] + z * (ux, uy)[i] + v * (vx, vy)[i] for i in (0, 1)) for z in (x, y)], 1, None))

    go(o, [0, 0, 1, 0, 0, 1])
    return c, t


def sheet_of(f):
    """everything flat, in sheet millimetres"""
    C, T, fills = [], [], []
    for v in f.views:
        m = v['matrix']
        k, (px, py), co, si = v['scale'], v['at'], m[9], m[10]
        put = lambda p: (px + k * (p[0] * co - p[1] * si), py + k * (p[0] * si + p[1] * co))
        hidden = {l['no'] for l in v['layers'] if l['state'] & 2}
        for o in objects(v):
            if o.get('layer') in hidden:
                continue
            if o['k'] == 'Hatch' and 'rgb' in o['s']:
                fills.append(([put(p) for e in o['edges'] if e and e.get('c') for ch in flat(e['c']) for p in ch], o['s']['rgb']))
            c, t = pieces(o)
            C += [([put(p) for p in ch], s, e) for ch, s, e in c]
            T += [(w, *put((x, y)), ux * co - uy * si, ux * si + uy * co, h) for w, x, y, ux, uy, h in t]
    return C, T, fills


def draw_flat(f, out, width=900):
    from PIL import Image, ImageDraw, ImageFont
    C, T, fills = sheet_of(f)
    P = [p for c in C for p in c[0]] + [q for w, x, y, ux, uy, h in T for q in ((x, y), (x + ux * h * .8 * len(w) - uy * h, y + uy * h * .8 * len(w) + ux * h))] + [p for c in fills for p in c[0]]
    if f.title:
        P += [(0, 0), f.title['sheet']]
    if not P:
        P = [(0, 0), (10, 10)]
    x0, y0, x1, y1 = min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P)
    s = min(width / (x1 - x0 + 4), width / (y1 - y0 + 4))
    W, H = int((x1 - x0 + 4) * s) + 1, int((y1 - y0 + 4) * s) + 1
    N = 2
    im = Image.new('RGB', (W * N, H * N), 'white')
    d = ImageDraw.Draw(im)
    q = lambda p: ((p[0] - x0 + 2) * s * N, (y1 + 2 - p[1]) * s * N)
    if f.title:
        d.rectangle([q((0, f.title['sheet'][1])), q((f.title['sheet'][0], 0))], outline=(170, 170, 170))
    for pts, rgb in fills:
        d.polygon([q(p) for p in pts], fill=rgb)
    for ch, st, ends in C:
        col, wid, dash = STYLE.get(st, ((0, 0, 0), 1, None))
        for part in (dashes(ch, dash) if dash else [ch]):
            if len(part) > 1:
                d.line([q(p) for p in part], fill=col, width=wid * N, joint='curve')
        for i, (a, b) in enumerate(((0, 1), (-1, -2))):
            if ends and ends[i] in (51, 56, 59, 60) and len(ch) > 1:
                (ax, ay), (bx, by) = ch[a], ch[b]
                l = math.hypot(bx - ax, by - ay) or 1
                e = (bx - ax) / l, (by - ay) / l
                t = [(ax, ay), (ax + 4 * e[0] - .7 * e[1], ay + 4 * e[1] + .7 * e[0]), (ax + 4 * e[0] + .7 * e[1], ay + 4 * e[1] - .7 * e[0])]
                d.polygon([q(p) for p in t], fill=col)
    for w, x, y, ux, uy, h in T:
        if not w:
            continue
        w = ''.join(ch for ch in w if ch >= ' ')
        try:
            font = ImageFont.truetype('DejaVuSans.ttf', max(4, int(h * 1.35 * s * N)))
        except OSError:
            font = ImageFont.load_default(max(4, h * 1.35 * s * N))
        b = font.getbbox(w, anchor='ls')
        t = Image.new('L', (b[2] - min(b[0], 0) + 4, b[3] - b[1] + 4), 0)
        ImageDraw.Draw(t).text((-min(b[0], 0) + 1, -b[1] + 1), w, fill=255, font=font, anchor='ls')
        a = math.degrees(math.atan2(uy, ux))
        # turn about the left end of the base line
        cx, cy = -min(b[0], 0) + 1, -b[1] + 1
        r = t.rotate(a, expand=True, resample=Image.BICUBIC)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        ex, ey = cx - t.width / 2, cy - t.height / 2
        gx, gy = ex * ca + ey * sa + r.width / 2, -ex * sa + ey * ca + r.height / 2
        X, Y = q((x, y))
        im.paste((0, 0, 0), (int(X - gx), int(Y - gy)), r)
    im.resize((W, H), Image.LANCZOS).save(out)


def dashes(ch, pat):
    out, cur, i, left = [], [ch[0]], 0, pat[0]
    for a, b in zip(ch, ch[1:]):
        l, at = math.hypot(b[0] - a[0], b[1] - a[1]), 0
        while l - at > left:
            at += left
            p = a[0] + (b[0] - a[0]) * at / l, a[1] + (b[1] - a[1]) * at / l
            if i % 2 == 0:
                out.append(cur + [p])
            cur, i = [p], (i + 1) % len(pat)
            left = pat[i]
        left -= l - at
        cur.append(b)
    if i % 2 == 0:
        out.append(cur)
    return out


def draw_solid(f, out, width=700):
    """the stored triangles, seen from the front right above"""
    from PIL import Image
    e = (.612, .612, .5)                        # towards the eye
    R_, U = (-.7071, .7071, 0), (-.3536, -.3536, .866)
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    tri = []
    for m in f.mesh:
        for t in m['t']:
            p = [m['p'][i] for i in t]
            n = [sum(m['n'][i][j] for i in t) for j in (0, 1, 2)]
            l = math.sqrt(dot(n, n)) or 1
            tri.append((m, [((dot(q, R_), dot(q, U)), dot(q, e)) for q in p], .35 + .65 * abs(dot(n, (.3, .75, .6)) / l), m['colour'][0][:3]))
    if not tri:
        raise SystemExit('nothing solid in it')
    P = [p for t in tri for p, _ in t[1]]
    x0, y0, x1, y1 = min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P)
    s = 2 * min(width / (x1 - x0), width / (y1 - y0)) * .94
    W, H = int((x1 - x0) * s * 1.06) + 2, int((y1 - y0) * s * 1.06) + 2
    depth, pix = [-BIG] * (W * H), [(255, 255, 255)] * (W * H)
    for m, p3, light, col in tri:
        (ax, ay, az), (bx, by, bz), (cx, cy, cz) = [((p[0] - x0) * s + W * .028, H - (p[1] - y0) * s - H * .028, z) for p, z in p3]
        area = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
        if not area:
            continue
        c = tuple(min(255, int(v * light * 1.1)) for v in col)
        for y in range(max(0, int(min(ay, by, cy))), min(H, int(max(ay, by, cy)) + 2)):
            xs = []
            for (px, py), (qx, qy) in (((ax, ay), (bx, by)), ((bx, by), (cx, cy)), ((cx, cy), (ax, ay))):
                if (py <= y) != (qy <= y):
                    xs.append(px + (qx - px) * (y - py) / (qy - py))
            if len(xs) < 2:
                continue
            for x in range(max(0, math.ceil(min(xs) - .5)), min(W, math.floor(max(xs) + .5) + 1)):
                u = ((x - ax) * (cy - ay) - (y - ay) * (cx - ax)) / area
                v = ((bx - ax) * (y - ay) - (by - ay) * (x - ax)) / area
                z = az + u * (bz - az) + v * (cz - az)
                if z > depth[y * W + x]:
                    depth[y * W + x], pix[y * W + x] = z, c
    im = Image.new('RGB', (W, H))
    im.putdata(pix)
    im.resize((W // 2, H // 2), Image.LANCZOS).save(out)


def draw(f, out):
    if f.mesh:
        draw_solid(f, out)
    else:
        draw_flat(f, out)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == '-t':
        c = Container(open(a[1], 'rb').read())
        for n in c.order:
            print('%-32s %7d  %s' % (n, len(c.streams[n]), c.streams[n][:24].hex(' ')))
    elif a[0] == '-v':
        open(a[1], 'wb').write(File(a[2]).pic['tiff'])
    elif a[0] == '-p':
        draw(File(a[2]), a[1])
    else:
        bad = 0
        for p in a:
            f = File(p)
            show(f)
            bad += len(f.bad)
        sys.exit(bad > 0)
