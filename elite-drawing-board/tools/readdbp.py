#!/usr/bin/env python3
"""readdbp.py FILE.dbp|.mdp  -- list the objects in an Elite Drawing Board drawing (see ../format.md).
A compressed .dbp is an LHA archive; 7z on the PATH unpacks it. Run with python3 -I."""
import struct, subprocess, sys

TYPES = {0: 'container (group, imported picture)', 1: 'line', 2: 'rectangle', 3: 'rounded rectangle', 4: 'ellipse', 5: 'arc', 6: 'pie', 7: 'chord',
         8: 'polyline', 9: 'polygon', 10: 'text', 13: 'catalog figure', 22: 'dimension line', 14: 'bezier'}
TWIP_PER_FOOT = 17280.0

def load(path):
    d = open(path, 'rb').read()
    if d[:4] != b'MDRP':
        d = subprocess.run(['7z', 'e', '-so', '--', path], capture_output=True, check=True).stdout
    if d[:4] != b'MDRP':
        raise ValueError('not a Drawing Board or MetaDraw file')
    return d

def props(d, i):
    """property list: u16 count, then u16 length, name, NUL, u16 VARIANT type, value"""
    n = struct.unpack_from('<H', d, i)[0]; i += 2; out = {}
    for _ in range(n):
        l = struct.unpack_from('<H', d, i)[0]; name = d[i+2:i+2+l].decode('latin1'); i += 3 + l
        vt = struct.unpack_from('<H', d, i)[0]; i += 2
        if vt in (2, 11): v = struct.unpack_from('<h', d, i)[0]; i += 2
        elif vt == 3: v = struct.unpack_from('<i', d, i)[0]; i += 4
        elif vt == 4: v = struct.unpack_from('<f', d, i)[0]; i += 4
        elif vt in (5, 7): v = struct.unpack_from('<d', d, i)[0]; i += 8
        elif vt == 17: v = d[i]; i += 1
        elif vt in (0, 1): v = None
        elif vt == 8:
            m = struct.unpack_from('<I', d, i)[0]; v = d[i+4:i+4+m].decode('utf-16le', 'replace'); i += 4 + m
        else: raise ValueError('VARIANT type %d' % vt)
        out[name] = v
    return out, i

FILL = ['solid', 'transparent', 'horizontal', 'vertical', 'upward diagonal', 'downward diagonal', 'cross', 'diagonal cross']
LINE = ['solid', 'dash', 'dot', 'dash dot', 'dash dot dot', 'invisible']
SHADOW = ['none', 'light', 'normal', 'solid']

def record(d, p):
    """the object record at p, or None: MD, u16 type, u32 flags, 4 x i32 box, u16 0, property list, 50 bytes of pen and brush"""
    t, flags = struct.unpack_from('<HI', d, p + 2)
    scale = None
    at = p + 8                                   # the box
    if t == 13:                                  # a placed catalog figure: its own data, then x,y scale, u32, box
        j = d.find(b'\x07\x00LayerID\x00', p, p + 300)
        if j < 0:
            return None
        at = j - 2 - 18
        scale = struct.unpack_from('<2f', d, at - 12)
        flags = 0
    if t == 0:                                   # container: two floats (x and y scale) come before the flags
        scale = struct.unpack_from('<2f', d, p + 4)
        flags = struct.unpack_from('<I', d, p + 12)[0]
        at = p + 16
    if d[p:p+2] != b'MD' or t not in TYPES or flags > 0xffff:
        return None
    try:
        pr, end = props(d, at + 18)
    except (ValueError, struct.error, IndexError):
        return None
    if not ('SheetID' in pr or 'LayerID' in pr or 'Type' in pr):
        return None
    o = {'type': t, 'at': p, 'props': pr, 'end': end,
         'box': [v / TWIP_PER_FOOT for v in struct.unpack_from('<4i', d, at)]}
    if scale:
        o['scale'] = scale
    b = d[end:end+50]
    if len(b) < 50:
        return o
    o['pen'] = {'line_style': struct.unpack_from('<H', b, 14)[0], 'width': struct.unpack_from('<f', b, 16)[0],
                'line': struct.unpack_from('<I', b, 20)[0], 'fill_style': struct.unpack_from('<H', b, 24)[0],
                'fill': struct.unpack_from('<I', b, 26)[0], 'rotation': struct.unpack_from('<f', b, 30)[0],
                'shadow': struct.unpack_from('<H', b, 34)[0], 'shadow_color': struct.unpack_from('<I', b, 36)[0],
                'shadow_xy': [v / TWIP_PER_FOOT for v in struct.unpack_from('<2i', b, 40)]}
    q = end + 50
    try:
        if t in (8, 9, 14) and d[q:q+2] == b'\x08\x00':
            n = struct.unpack_from('<I', d, q + 2)[0]
            if n < 10000:
                o['points'] = [tuple(o['box'][k] + struct.unpack_from('<i', d, q + 6 + 8*j + 4*k)[0] / TWIP_PER_FOOT for k in (0, 1))
                               for j in range(n)]
        elif t in (5, 6, 7):
            o['arc'] = list(struct.unpack_from('<4f', d, q))      # two unit vectors, y up; the arc runs clockwise from the second to the first
        elif t == 22:                            # ... u8 arrow style, u8, u8 arrow style, u8, 4 floats, 01 01 (end of record)
            z = d.find(b'\x01\x01MD', end, end + 200)
            if z > 0:
                o['arrow'] = (d[z-20] & 15, d[z-18] & 15, *struct.unpack_from('<2f', d, z - 16))
        elif t == 3:
            o['corner'] = list(struct.unpack_from('<2i', d, q))
        elif t == 10:
            x, y, _, n = struct.unpack_from('<iiIH', d, q)
            o['pos'] = [x / TWIP_PER_FOOT, y / TWIP_PER_FOOT]
            o['text'] = d[q+14:q+14+n].decode('cp1252', 'replace')
            m = d.find(b'\x05Arial', q + 14 + n)
            f = d.find(b'\x0bCourier New', q + 14 + n)
            if 0 <= f and (m < 0 or f < m) and f - (q + 14 + n) < 60:
                m = f
            if 0 <= m < q + 14 + n + 60:
                o['font'] = d[m+1:m+1+d[m]].decode('cp1252')
                k = q + 14 + n
                o['style'] = {'style': d[k+10], 'halign': d[k+11], 'valign': d[k+12]} if False else None
                o['flags'] = {'bold': d[m-4], 'italic': d[m-3], 'underline': d[m-2], 'strikeout': d[m-1]}
                o['textstyle'] = (d[m-9], d[m-8], d[m-7])
    except (struct.error, IndexError):
        pass
    return o

INTERNAL = ('Figure', 'SaveDrawing')      # records of the program's own in the object list; not drawn

def objects(d):
    """every drawn object, in file order = back to front; 'depth' counts the containers around it (their coordinates
    are then the origin). A container's or catalog figure's children follow it and end with MD FF FF.
    The program's own records (catalog data, saved settings) sit in the same list and are skipped."""
    i = 12                                   # past MDRP, its two numbers and the file header's MD
    stack = []                               # one entry for each open container: is it internal?
    while True:
        i = d.find(b'MD', i)
        if i < 0 or i + 4 > len(d):
            return
        if d[i+2:i+4] == b'\xff\xff':
            if stack:
                stack.pop()
        elif i + 40 <= len(d):
            o = record(d, i)
            if o:
                hidden = any(stack) or o['props'].get('Type') in INTERNAL
                o['depth'] = len(stack)
                if o['type'] in (0, 13):
                    stack.append(hidden)
                if not hidden:
                    yield o
        i += 2

SETTINGS = ['UnitDisplayType', 'PaperWidth', 'PaperHeight', 'DrawingScale', 'GridWidth', 'GridHeight', 'SnapToGrid']

def settings(d):
    out = {}
    for name in SETTINGS:
        k = struct.pack('<H', len(name)) + name.encode() + b'\0'
        i = d.find(k)
        if i >= 0:
            vt = struct.unpack_from('<H', d, i + len(k))[0]
            fmt = {2: '<h', 11: '<h', 3: '<i', 4: '<f', 5: '<d'}.get(vt)
            if fmt:
                out[name] = struct.unpack_from(fmt, d, i + len(k) + 2)[0]
    return out

def col(v):
    return '#%02x%02x%02x' % (v & 255, v >> 8 & 255, v >> 16 & 255)

def describe(o):
    t, p, pr = o['type'], o.get('pen'), o['props']
    s = '%-18s at %#x box(ft)=%s' % (TYPES[t], o['at'], ','.join('%.3f' % v for v in o['box']))
    if 'SheetID' in pr:
        s += ' sheet=%s' % pr['SheetID']
    if pr.get('LayerID'):
        s += ' layer=%s' % pr['LayerID']
    if pr.get('Type') not in (None, 'Native'):
        s += ' Type=%s' % pr['Type']
    if p:
        s += ' line=%s' % col(p['line'])
        if p['line_style']:
            s += ',' + (LINE[p['line_style']] if p['line_style'] < len(LINE) else str(p['line_style']))
        if p['width']:
            s += ' width=%g' % p['width']
        if t not in (0, 1, 8, 13, 14):
            s += ' fill=%s' % col(p['fill'])
            if p['fill_style']:
                s += ',' + (FILL[p['fill_style']] if p['fill_style'] < len(FILL) else str(p['fill_style']))
        if p['rotation']:
            s += ' rotation=%g' % p['rotation']
        if p['shadow']:
            s += ' shadow=%s,%s,%.2f,%.2f' % ((SHADOW + ['?'] * 99)[p['shadow']], col(p['shadow_color']), *p['shadow_xy'])
    if pr.get('TextColor') and t == 10:
        s += ' textcolor=%s' % col(pr['TextColor'])
    if t == 22 and 'arrow' in o:
        s += ' arrowstyle=%d,%d arrowsize=%.5g,%.5g' % o['arrow']
    if 'scale' in o:
        s += ' scale=%.4g,%.4g' % o['scale']
    if 'points' in o:
        s += ' points=%s' % [(round(a, 3), round(b, 3)) for a, b in o['points']]
    if 'arc' in o:
        s += ' arc=%s' % [round(v, 3) for v in o['arc']]
    if 'text' in o:
        s += ' text=%r pos=%.2f,%.2f' % (o['text'], *o['pos'])
        if 'font' in o:
            s += ' font=%r %s style/halign/valign=%s' % (o['font'], ''.join(k[0].upper() for k, v in o['flags'].items() if v) or '-', o['textstyle'])
    for k, v in pr.items():
        if k.startswith('Arrow') or k.startswith('Dimline') or k.startswith('Layer') and k != 'LayerID' or k.startswith('Sheet') and k != 'SheetID':
            s += ' %s=%r' % (k, v)
    return s

def main():
    d = load(sys.argv[1])
    print('settings', settings(d))
    for o in objects(d):
        print('  ' * o['depth'] + describe(o))

if __name__ == '__main__':
    main()
