#!/usr/bin/env python3
"""Reader for FelixCAD 3.1b drawings (FLX 3.0 and the FLX 2.1 it saves). See ../format.md.

Usage: python3 -I read_flx.py [--json] FILE.flx ...
Prints the tables, the parts with their contents, and the entities. Angles are in degrees.
"""
import json, struct, sys

NAMES = {1: 'POINT', 2: 'LINE', 3: 'CIRCLE', 4: 'ARC', 6: 'SOLID', 7: 'TEXT', 11: 'ATTDEF', 13: 'POLYLINE',
         17: '3DFACE', 18: 'DIMENSION', 23: 'INSERT', 26: 'VIEWPORT'}
NONE = 0xffffffff
# The header's table offsets, in file order from byte 0x28.
SLOTS = ('settings', 'vport', 'ltype', 'layer', 'style', 'view', 'ucs', 'unknown', 'appid', 'dimstyle', 'part', 'entity')


class FormatError(ValueError):
    pass


class Cursor:
    def __init__(self, data, pos):
        self.data, self.pos = data, pos

    def take(self, size):
        if size < 0 or self.pos + size > len(self.data):
            raise FormatError('file ends inside a record at 0x%x' % self.pos)
        self.pos += size
        return self.data[self.pos - size:self.pos]

    def get(self, layout):
        values = struct.unpack('<' + layout, self.take(struct.calcsize('<' + layout)))
        return values if len(values) > 1 else values[0]

    def text(self):
        return self.take(self.get('H')).decode('cp1252', 'replace')


def read_xdata(c):
    items = []
    for _ in range(c.get('I')):
        code = c.get('H')
        if code in (1000, 1001, 1002, 1003, 1005):
            value = c.text()
        elif 1010 <= code <= 1013:
            value = c.get('3d')
        elif 1040 <= code <= 1042:
            value = c.get('d')
        elif code == 1070:
            value = c.get('h')
        elif code == 1071:
            value = c.get('i')
        else:
            raise FormatError('extended data code %d at 0x%x' % (code, c.pos))
        items.append((code, value))
    return items


def read_text_body(c, e, kind):
    """TEXT, ATTDEF and ATTRIB: the same fields, with more or fewer pointers and strings."""
    e['at'], e['height'] = c.get('3d'), c.get('d')
    c.take({'TEXT': 4, 'ATTRIB': 8, 'ATTDEF': 12}[kind])          # addresses in memory
    if kind != 'TEXT':
        e['attribute_flags'] = c.get('I')
    e['angle'], e['width_factor'], e['slant'] = c.get('3d')
    c.take(4)
    e['mirrored'], e['horizontal'], e['vertical'] = c.get('3H')
    e['align_at'] = c.get('3d')
    e['text'] = c.text()
    if kind != 'TEXT':
        e['tag'] = c.text()
    if kind == 'ATTDEF':
        e['prompt'] = c.text()
    e['style'] = c.text()


def read_polyline(c, e):
    c.take(2 + 24)                                              # "vertices follow", unused base point
    e['polyline_flags'] = c.get('H')
    e['start_width'], e['end_width'] = c.get('2d')
    e['mesh'] = c.get('5H')                                     # M, N, density M, density N, curve type
    c.take(4)
    e['vertices'] = []
    for _ in range(c.get('I')):
        v = read_base(c)
        mask = c.get('I')
        if mask & ~0x1ff:
            raise FormatError('vertex mask 0x%x at 0x%x' % (mask, c.pos))
        v['at'] = c.get('3d')
        for bit, name, layout in ((1, 'start_width', 'd'), (2, 'end_width', 'd'), (4, 'bulge', 'd'), (8, 'vertex_flags', 'H'),
                                  (0x10, 'tangent', 'd'), (0x20, 'a', 'h'), (0x40, 'b', 'h'), (0x80, 'c', 'h'), (0x100, 'd', 'h')):
            if mask & bit:
                v[name] = c.get(layout)
        if mask & 0x1e0:
            v['face'] = [v.pop(k) for k in 'abcd' if k in v]
        e['vertices'].append(v)


def read_insert(c, e):
    mask = c.get('I')
    if mask & ~0x43f:
        raise FormatError('insert mask 0x%x at 0x%x' % (mask, c.pos))
    e['at'] = c.get('3d')
    if mask & 1:
        c.take(2)                                               # "attributes follow"
    e['part'] = c.text()
    x = c.get('d') if mask & 4 else 1.0
    y = c.get('d') if mask & 8 else 1.0
    z = c.get('2d')[0] if mask & 0x10 else 1.0
    e['scale'] = (x, y, z)
    e['angle'] = c.get('d') if mask & 0x20 else 0.0
    if mask & 0x400:
        e['attributes'] = []
        for _ in range(c.get('I')):
            a = read_base(c)
            read_text_body(c, a, 'ATTRIB')
            e['attributes'].append(a)


def read_dimension(c, e):
    has_text = c.get('I')                                       # an address in memory, or 0
    c.take(8)
    for name in ('line_at', 'text_at', 'insert_at', 'first', 'second', 'p15', 'p16'):
        e[name] = c.get('3d')
    e['leader'], e['angle'], e['horizontal_angle'], e['oblique'], e['text_angle'] = c.get('5d')
    c.take(8)
    e['dimension_type'] = c.get('H')
    e['part'], e['style'] = c.text(), c.text()
    e['text'] = c.text() if has_text else ''


def read_viewport(c, e):
    e['centre'], e['width'], e['height'] = c.get('3d'), c.get('d'), c.get('d')
    e['status'], e['id'] = c.get('2H')
    c.take(14)
    e['view'] = {'target': c.get('3d'), 'direction': c.get('3d'), 'twist': c.get('d'), 'height': c.get('d'), 'centre': c.get('2d')}
    c.take(106)


def read_short_number(c):
    kind = c.get('B')                                           # 0: zero, nothing follows; 1: a double follows
    if kind > 1:
        raise FormatError('direction byte %d at 0x%x' % (kind, c.pos))
    return c.get('d') if kind else 0.0


def read_base(c):
    e = {'flags': c.get('H')}
    f = e['flags']
    if f & ~0xff:
        raise FormatError('entity flags 0x%x at 0x%x' % (f, c.pos))
    if f & 0x01: e['layer'] = c.get('H')
    if f & 0x02: e['linetype'] = c.get('H')
    e['handle'] = c.get('Q')
    if f & 0x08: e['thickness'] = c.get('d')
    if f & 0x10: e['color'] = c.get('H')
    if f & 0x20: e['paper'] = c.get('H')
    if f & 0x40: e['extrusion'] = tuple(read_short_number(c) for _ in range(3))
    if f & 0x80: e['xdata'] = read_xdata(c)
    return e


def read_entity(c):
    start = c.pos
    code = c.get('H')
    if code not in NAMES:
        raise FormatError('entity type %d at 0x%x' % (code, start))
    kind = NAMES[code]
    e = {'type': kind}
    e.update(read_base(c))
    if kind == 'POINT':
        e['at'], e['angle'] = c.get('3d'), c.get('d')
    elif kind == 'LINE':
        e['from'], e['to'] = c.get('3d'), c.get('3d')
    elif kind in ('CIRCLE', 'ARC'):
        e['centre'], e['radius'] = c.get('3d'), c.get('d')
        if kind == 'ARC':
            e['start'], e['end'] = c.get('2d')
    elif kind in ('SOLID', '3DFACE'):
        e['corners'] = [c.get('3d') for _ in range(4)]
        if kind == '3DFACE':
            e['hidden_edges'] = c.get('H')
    elif kind in ('TEXT', 'ATTDEF'):
        read_text_body(c, e, kind)
    else:
        {'POLYLINE': read_polyline, 'INSERT': read_insert, 'DIMENSION': read_dimension, 'VIEWPORT': read_viewport}[kind](c, e)
    return e


def read_settings(d, start, end):
    """The drawing's variables, in alphabetical order; strings end with a zero byte, so later ones move."""
    c = Cursor(d[:end], start)

    def z():
        stop = c.data.index(b'\0', c.pos)
        return (c.take(stop - c.pos), c.take(1))[0].decode('cp1252', 'replace')
    v = {}
    c.take(10); v['ANGBASE'], v['ANGDIR'] = c.get('dH')
    c.take(6); v['AUNITS'], v['AUPREC'] = c.get('2H')
    c.take(20); v['CECOLOR'], v['CELTYPE'] = c.get('H'), z()
    c.take(16); v['CLAYER'] = z()
    z(); c.take(8); v['DIMALT'], v['DIMALTD'], v['DIMALTF'] = c.get('HHd')
    v['DIMAPOST'] = z(); v['DIMASO'], v['DIMASZ'] = c.get('Hd')
    v['DIMBLK'], v['DIMBLK1'], v['DIMBLK2'] = z(), z(), z()
    v['DIMCEN'], v['DIMCLRD'], v['DIMCLRE'], v['DIMCLRT'] = c.get('d3H')
    v['DIMDLE'], v['DIMDLI'], v['DIMEXE'], v['DIMEXO'], v['DIMGAP'] = c.get('5d')
    c.take(2); v['DIMLFAC'], v['DIMLIM'] = c.get('dH')
    c.take(8); v['DIMPOST'] = z()
    v['DIMRND'], _, v['DIMSCALE'] = c.get('dHd')
    c.take(8); v['DIMSTYLE'] = z()
    v['DIMTAD'], v['DIMTFAC'], v['DIMTIH'], _, v['DIMTM'] = c.get('HdHHd')
    c.take(3); v['DIMTOH'], v['DIMTOL'], v['DIMTP'], _, v['DIMTSZ'], v['DIMTVP'], v['DIMTXT'] = c.get('HHdHddd')
    c.take(6); v['DWGNAME'], v['DWGPREFIX'] = z(), z()
    c.take(4); v['ELEVATION'], v['EXTMIN'], v['EXTMAX'] = c.get('d'), c.get('3d'), c.get('3d')
    c.take(20); v['GRIDMODE'] = c.get('H')
    c.take(18); v['HPANG'], v['HPDOUBLE'], v['HPNAME'] = c.get('d'), c.get('H'), z()
    c.take(4); v['HPSCALE'], v['HPSPACE'] = c.get('2d')
    c.take(8); v['INSBASE'] = c.get('3d')
    v['INSNAME'] = z(); c.take(10); v['LASTPOINT'] = c.get('3d')
    c.take(2); v['LIMMAX'], v['LIMMIN'] = c.get('2d'), c.get('2d')
    c.take(1); v['LTSCALE'], v['LUNITS'], v['LUPREC'] = c.get('dHH')
    c.take(2); v['MENUNAME'] = z()
    c.take(7); v['PDMODE'], v['PDSIZE'] = c.get('Hd')
    c.take(8); v['PEXTMIN'], v['PEXTMAX'] = c.get('3d'), c.get('3d')
    c.take(2); v['PLIMMAX'], v['PLIMMIN'] = c.get('2d'), c.get('2d')
    c.take(10); v['last_command'] = z()
    c.take(0x370 - 0x2af); v['SNAPMODE'] = c.get('H')
    c.take(2); v['SNAPUNIT'] = c.get('2d')
    c.take(0x3cd - 0x384); v['TEXTSIZE'], v['TEXTSTYLE'], v['THICKNESS'] = c.get('d'), z(), c.get('d')
    c.take(0x445 - 0x3e6); v['USERI1'], v['USERR1'] = c.get('H'), (c.take(8), c.get('d'))[1]
    return v


def read_tables(d, at):
    def table(name):
        if at[name] == NONE:
            return None, 0
        c = Cursor(d, at[name])
        return c, c.get('I')
    out = {}
    c, n = table('ltype'); out['linetypes'] = []
    for _ in range(n):
        c.take(4); status = c.get('H'); c.take(4)
        align, count, length = c.get('HHd')
        c.take(4)
        index, name, look = c.get('H'), c.text(), c.text()
        out['linetypes'].append(dict(name=name, index=index, used=bool(status & 0x40), look=look, length=length, dashes=[c.get('d') for _ in range(count)]))
    c, n = table('layer'); out['layers'] = []
    for _ in range(n):
        c.take(4)
        status, color, linetype, index = c.get('HhHH')
        out['layers'].append(dict(name=c.text(), index=index, color=abs(color), off=color < 0, frozen=bool(status & 1), locked=bool(status & 4),
                                  used=bool(status & 0x40), linetype=linetype))
    c, n = table('style'); out['styles'] = []
    for _ in range(n):
        c.take(4)
        status, height, width, slant, mirrored, last = c.get('HdddHd')
        fonts = c.get('3I')
        out['styles'].append(dict(name=c.text(), font=c.text(), height=height, width_factor=width, slant=slant, mirrored=mirrored,
                                  last_height=last, vertical=bool(status & 4)))
    c, n = table('view'); out['views'] = []
    for _ in range(n):
        c.take(6)
        v = c.get('14d')
        mode = c.get('H')
        out['views'].append(dict(name=c.text(), height=v[0], width=v[1], centre=v[2:4], direction=v[4:7], target=v[7:10], rest=v[10:], mode=mode))
    c, n = table('ucs'); out['ucs'] = []
    for _ in range(n):
        c.take(6)
        origin, x, y = c.get('3d'), c.get('3d'), c.get('3d')
        out['ucs'].append(dict(name=c.text(), origin=origin, x_axis=x, y_axis=y))
    c, n = table('appid'); out['applications'] = []
    for _ in range(n):
        c.take(6)
        out['applications'].append(c.text())
    return out


def read_parts(d, at):
    c = Cursor(d, at['part'])
    parts = []
    for _ in range(c.get('I')):
        mask = c.get('I')
        if mask & ~0x1f0 or not mask & 0x20:
            raise FormatError('part mask 0x%x at 0x%x' % (mask, c.pos))
        p = {'flags': c.get('H') if mask & 0x10 else 0}
        p['name'] = c.text()
        if mask & 0x80:
            p['file'] = c.text()
        if mask & 0x40:
            p['name2'] = c.text()
        p['entities'] = [read_entity(c) for _ in range(c.get('I'))]
        parts.append(p)
    if c.pos + 0 != at['entity']:
        raise FormatError('parts end at 0x%x, entities begin at 0x%x' % (c.pos, at['entity']))
    return parts


def read(path):
    d = open(path, 'rb').read()
    if d[:1] != b'\0' or d[1:2] not in (b'\2', b'\4') or d[2:6] != b'FCAD':
        raise FormatError('not an FLX 2.1 or 3.0 drawing')
    at = dict(zip(SLOTS, struct.unpack_from('<12I', d, 0x28)))
    out = {'version': '3.0' if d[1] == 4 else '2.1', 'format': d[2:0x20].split(b'\0')[0].decode('latin1')}
    out.update(read_tables(d, at))
    out['settings'] = read_settings(d, at['settings'], at['vport'])
    out['parts'] = read_parts(d, at)
    c = Cursor(d, at['entity'])
    out['entities'] = [read_entity(c) for _ in range(c.get('I'))]
    out['end'] = c.pos
    out['groups'] = []
    if d[c.pos:c.pos + 9] == b'GroupDic\0':                       # a part file ends without it
        c.take(9 + 6)
        for _ in range(c.get('I')):
            g = {'name': c.text(), 'selectable': c.get('H'), 'description': c.text()}
            g['handles'] = [c.get('Q') for _ in range(c.get('I'))]
            out['groups'].append(g)
    return out


if __name__ == '__main__':
    args = sys.argv[1:]
    as_json = '--json' in args
    bad = 0
    for path in [a for a in args if a != '--json']:
        try:
            r = read(path)
        except (FormatError, struct.error, OSError) as x:
            print('%s: %s' % (path, x), file=sys.stderr); bad = 1
            continue
        if as_json:
            print(json.dumps(r)); continue
        print('==', path, 'FLX', r['version'])
        print('settings', r['settings'])
        for key in ('linetypes', 'layers', 'styles', 'views', 'ucs', 'applications', 'groups'):
            for item in r[key]: print(key, item)
        for p in r['parts']:
            print('part', p['name'], {k: v for k, v in p.items() if k not in ('name', 'entities')})
            for e in p['entities']: print('   ', e)
        for e in r['entities']: print(e)
    sys.exit(bad)
