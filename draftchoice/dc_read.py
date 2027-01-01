"""dc_read.py FILE.DCH [...] - reads DraftChoice 2.15 drawings, by the layout in format.md. Lengths come out in millimetres (the file holds metres)."""
import struct, sys
MAGIC = b'\x12DRAFT CHOICE 2.15\x1a'
STYLES = 'SOLID DASHED HIDDEN CENTER PHANTOM DOT DASHDOT BORDER DIVIDE CROSS DBL-SLASH SLASH FENCE FENCE2'.split()
UNITS = dict(enumerate('mm m km inch ft.in feet yard mile none'.split(), 1))
ENDS = 'notch delta wire half slash msg'.split()
WIDTHS = {0: 'slim', 1: 'thick', 2: 'fat', 255: 'none'}
# a fill number is a place in the program's pattern list, DC.PAT; 128 more is see-through
FILLS = ('BLANK SOLID HORIZ VERTICAL CROSS RIGHT SLASH STICH WAFFLE CHECK BW3% BW6% BW13% BW25% BW38% BW50% BW63% BW75% BW88% BW93% DASH BRICK DIAMOND PLUS BOX GRID1 GRID2 HNYCB '
         'WAVE1 WAVE2 WEAVE CROSS2 FDOLMITE HORIZ1 HORIZ2 HYNCMB2 WEBWORK DOLO2 DSLASH2 SLASH CHECK1 SQUARE WEAVE XWEAVE WAVES BDOTS').split()
HATCHES = 'Horiz Vert Cross Slash SlashR Parq1 Flemish Plus Diam Box BRICK DblSlash Grid'.split()
def fill_name(n):
    if n == 0: return 'none'
    if 67 <= n < 67 + len(HATCHES): return 'hatch ' + HATCHES[n - 67]
    i = (n & 127) - 1
    return (FILLS[i] if i < len(FILLS) else f'fill {n}') + (' see-through' if n & 128 else '')
def real(b):
    """Turbo Pascal 6-byte real: exponent, 39-bit mantissa, sign in the top bit"""
    if b[0] == 0: return 0.0
    m = int.from_bytes(b[1:6], 'little')
    return (-1 if m >> 39 else 1) * (1 + (m & ((1 << 39) - 1)) / (1 << 39)) * 2.0 ** (b[0] - 129)
def R(b, o, n): return [real(b[o + 6 * i:o + 6 * i + 6]) for i in range(n)]
def mm(v): return float(f'{v * 1000:.8g}')
def g(v): return float(f'{v:.6g}')
def pstr(b, o): return b[o + 1:o + 1 + b[o]].decode('cp437')
def records(d):
    if not d.startswith(MAGIC): raise ValueError('not a DraftChoice drawing')
    p = len(MAGIC)
    version = struct.unpack_from('<H', d, p + 2)[0]
    p += 4
    out = []
    while p + 4 <= len(d):
        t, n = struct.unpack_from('<HH', d, p)
        if t == 40: n += 6            # a tape's length leaves out six bytes
        out.append((t, d[p + 4:p + 4 + n], p))
        p += 4 + n
        if t == 1: break
    return version, out, p
def obj(t, b):
    style, width, count, fill, b5, layer = struct.unpack_from('<HBBBBH', b)
    o = dict(type=t, style=style, width=width, b3=count, fill=fill, b5=b5, layer=layer, spacing=mm(real(b[8:14])))
    q = b[14:]
    P = lambda i: [mm(v) for v in R(q, 12 * i, 2)]
    if t in (28, 42):              # the first four bytes mean something else here
        o.update(unit=UNITS.get(style, style), decimals=width & 15, dim_kind=('parallel', 'ordinate', 'horizontal', '?')[width >> 4 & 3], ends=ENDS[(count << 2 | width >> 6) % 6], style=0, width=0)
    if t == 17: o.update(kind='line', start=P(0), delta=P(1))
    elif t == 18: o.update(kind='arrow', tip=P(0), length=P(1)[0], arrow_width=P(1)[1])
    elif t == 19: a = R(q, 0, 6); o.update(kind='circle', centre=P(0), r=mm(a[2]), angle=g(a[3]), ratio=g(a[4]), last=g(a[5]))
    elif t == 20: a = R(q, 0, 6); o.update(kind='text', at=P(0), char_width=mm(a[2]), height=mm(a[3]), cos=g(a[4]), sin=g(a[5]), text=pstr(q, 36))
    elif t == 22: o.update(kind='bezier', start=P(0), to_end=P(1), to_control=P(2))
    elif t == 23: a = R(q, 0, 6); o.update(kind='arc', centre=P(0), r=mm(a[2]), ratio=g(a[3]), start_cw=g(a[4] * 180 / 3.14159265359), end_cw=g(a[5] * 180 / 3.14159265359))
    elif t == 24: a = R(q, 0, 6); o.update(kind='polygon', centre=P(0), r=mm(a[2]), ratio=g(a[3]), angle=g(a[4]), sides=round(a[5]))
    elif t == 25: a = R(q, 0, 6); o.update(kind='symbol use', at=P(0), sx=g(a[2]), sy=g(a[3]), angle_deg=g(a[4] * 180 / 3.14159265359), last=g(a[5]), number=struct.unpack_from('<H', q, 36)[0], rest=q[38:].hex())
    elif t == 28: o.update(kind='dimension', at=P(0), delta=P(1), height=P(2)[0], char_width=P(2)[1], rest=q[36:].hex())
    elif t == 42: o.update(kind='radius/diameter', at=P(0), delta=P(1), char_width=P(2)[0], height=P(2)[1], rest=q[36:].hex())
    elif t in (30, 33):
        n = struct.unpack_from('<H', q, 14)[0]
        o.update(kind='polyline' if t == 30 else 'spline', start=P(0), u12=struct.unpack_from('<H', q, 12)[0], vectors=[[mm(v) for v in R(q, 16 + 12 * i, 2)] for i in range(n)])
    elif t == 31: o.update(kind='mark', at=P(0))
    elif t == 34: a = R(q, 0, 6); o.update(kind='coordinate label', at=P(0), char_width=mm(a[2]), height=mm(a[3]), cos=g(a[4]), sin=g(a[5]))
    elif t == 38: a = R(q, 0, 6); o.update(kind='leader', tip=P(0), delta=P(1), angle=g(a[4]), arrow=mm(a[5]), leader=struct.unpack_from('<H', q, 36)[0])
    elif t == 40:
        n = struct.unpack_from('<H', q, 20)[0]
        o.update(kind='tape', start=P(0), tape_width=mm(real(q[14:20])), vectors=[[mm(v) for v in R(q, 22 + 12 * i, 2)] for i in range((len(q) - 22) // 12)], count=n)
    else: o.update(kind={29: 'picture', 35: 'angle', 41: 'balloon', 21: 'box'}.get(t, f'type {t}'), reals=[g(v) for v in R(q, 0, min(6, len(q) // 6))], bytes=len(q))
    return o
def read(path):
    d = open(path, 'rb').read()
    version, recs, end = records(d)
    D = dict(version=version, size=len(d), end=end, layers=[], views=[], objects=[], symbols=[])
    left = 0                      # objects that still belong to the symbol definition
    for t, b, _ in recs:
        if t == 2: a = R(b, 0, 8); D['window'] = dict(x=mm(a[0]), y=mm(a[1]), r3=g(a[2]), pixels_per_metre=g(a[3]), grid=[mm(a[4]), mm(a[5])], snap=[mm(a[6]), mm(a[7])])
        elif t == 3: D['current_layer'] = struct.unpack_from('<H', b)[0]
        elif t == 9: D['sheet_pixels_per_metre'] = [g(v) for v in R(b, 0, 2)]
        elif t == 11: D['layers'].append(dict(name=pstr(b, 0).rstrip(), visible=b[13], protected=b[14], colour=b[15]))
        elif t == 12: v = R(b, 9, 4); D['views'].append(dict(name=pstr(b, 0).rstrip(), x=mm(v[0]), y=mm(v[1]), pixels_per_metre=[g(v[2]), g(v[3])]))
        elif t == 13:
            D['settings'] = dict(aspect=g(real(b[0:6])), grid=[mm(v) for v in R(b, 18, 2)], snap=[mm(v) for v in R(b, 30, 2)], char_width=mm(real(b[42:48])), line_space=g(real(b[48:54])), text_angle=g(real(b[86:92]) * 180 / 3.14159265359), text_height=mm(real(b[92:98])))
        elif t == 14:
            u = struct.unpack_from('<%dH' % (len(b) // 2), b)
            D.setdefault('settings', {}).update(decimals=u[5], unit=u[6], ref_mark=u[15], sheet=u[27])
        elif t == 15: D.setdefault('settings', {}).update(grid_on=b[10], snap_on=b[11], toggles=b.hex())
        elif t == 6:
            left = struct.unpack_from('<H', b)[0]
            D['symbols'].append(dict(name=pstr(b, 2), objects=[]))
        elif t == 1: break
        elif t >= 17:
            o = obj(t, b)
            if left: D['symbols'][-1]['objects'].append(o); left -= 1
            else: D['objects'].append(o)
        else: D.setdefault('other_records', []).append((t, len(b)))
    return D
def show(o):
    head = f"{o['kind']} L{o['layer']} {STYLES[o['style']] if o['style'] < 14 else o['style']} {WIDTHS.get(o['width'], o['width'])} fill={fill_name(o['fill'])}"
    return head + ' ' + ' '.join(f'{k}={v}' for k, v in o.items() if k not in ('type', 'kind', 'layer', 'style', 'width', 'fill', 'b3', 'b5', 'spacing', 'rest', 'u12'))
if __name__ == '__main__':
    for f in sys.argv[1:]:
        D = read(f)
        print(f"{f}: version {D['version']}, {len(D['objects'])} objects, {len(D['symbols'])} symbols, read {D['end']} of {D['size']}")
        for s in D['symbols']:
            print('  symbol', s['name'])
            for o in s['objects']: print('     ', show(o)[:200])
        for o in D['objects']: print('  ', show(o)[:200])
