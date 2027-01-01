#!/usr/bin/env python3
"""Reader for the files of Quilt-Pro 1.0 (Windows 3.1, 1994): PRJ, BLK, BOR, SAS and PAL.

    quiltpro.py FILE...              list what is in each file
    quiltpro.py --svg OUT.svg FILE   draw one PRJ, BLK, BOR or SAS as SVG

The format is described in ../format.md. Only the standard library is used.
"""
import math
import struct
import sys

MAGIC = b'QULTVER5TY'
KINDS = ('PRJ', 'BLK', 'BOR', 'SAS')

TYPES = {400: 'arc', 402: 'circle', 403: 'line', 404: 'oval', 405: 'rectangle', 406: 'square',
         407: 'right triangle', 408: 'equilateral triangle', 409: 'hexagon', 410: 'polygon',
         411: 'pie', 412: 'short diamond', 413: 'long diamond', 414: 'bezier curve',
         # made by Layout itself, where no border or sash file was opened; four corners
         415: 'empty border corner', 416: 'empty border strip', 417: 'empty sash corner',
         418: 'empty sash strip', 419: 'on-point setting triangle'}

ROLES = {415: 'border corner', 416: 'border strip', 417: 'sash corner', 418: 'sash strip',
         419: 'setting triangle', 420: 'patch'}

PEN_STYLES = {0: 'solid', 1: 'dash', 2: 'dot', 5: 'null'}
BRUSH_STYLES = {0: 'solid', 1: 'null', 5: 'fabric'}


class QuiltError(ValueError):
    pass


def _text(raw):
    return raw.split(b'\0', 1)[0].decode('cp1252', 'replace')


def read_shape(raw):
    if len(raw) != 44:
        raise QuiltError('SH chunk of %d bytes' % len(raw))
    kind, selected, pen_index, brush_index, group = struct.unpack_from('<HHHHi', raw, 0)
    pen_style, width_x, width_y = struct.unpack_from('<HHH', raw, 12)
    role, = struct.unpack_from('<H', raw, 30)
    count, = struct.unpack_from('<H', raw, 34)
    section, = struct.unpack_from('<I', raw, 36)
    return {
        'type': kind, 'selected': bool(selected), 'pen_index': pen_index,
        'brush_index': brush_index, 'group': group,
        'pen_style': pen_style, 'pen_width': (width_x, width_y), 'pen_rgb': tuple(raw[18:21]),
        'brush_style': struct.unpack_from('<H', raw, 22)[0], 'brush_rgb': tuple(raw[24:27]),
        'fabric': struct.unpack_from('<H', raw, 28)[0],
        'role': role, 'count': count, 'section': section, 'points': [],
    }


def read(path):
    """Return a dict with kind, version, title, shapes, layout, palette and fabrics."""
    with open(path, 'rb') as f:
        data = f.read()
    if data[:10] != MAGIC or len(data) < 15:
        raise QuiltError('not a Quilt-Pro file')
    out = {'version': struct.unpack_from('<H', data, 10)[0],
           'kind': data[12:15].decode('ascii', 'replace'),
           'title': '', 'shapes': [], 'layout': None, 'palette': None, 'fabrics': None,
           'ended': False}
    pos = 15
    while pos < len(data):
        tag = data[pos:pos + 2]
        if tag == b'EN':
            out['ended'] = True
            break
        if pos + 4 > len(data):
            raise QuiltError('cut short at %d' % pos)
        size, = struct.unpack_from('<H', data, pos + 2)
        body = data[pos + 4:pos + 4 + size]
        if len(body) != size:
            raise QuiltError('chunk %r at %d is cut short' % (tag, pos))
        pos += 4 + size
        if tag == b'NA':
            out['title'] = _text(body)
        elif tag == b'SH':
            out['shapes'].append(read_shape(body))
        elif tag == b'PT':
            if not out['shapes'] or size % 8:
                raise QuiltError('bad PT chunk')
            shape = out['shapes'][-1]
            shape['points'] = [struct.unpack_from('<ii', body, i) for i in range(0, size, 8)]
            if len(shape['points']) != shape['count']:
                raise QuiltError('point count differs')
        elif tag == b'LA':
            if size != 64:
                raise QuiltError('LA chunk of %d bytes' % size)
            sizes = struct.unpack_from('<4d', body, 0)
            words = struct.unpack_from('<16H', body, 32)
            out['layout'] = {'block_height': sizes[0] / 1000, 'block_width': sizes[1] / 1000,
                             'border_width': sizes[2] / 1000, 'sash_width': sizes[3] / 1000,
                             'across': words[0], 'down': words[1], 'border': bool(words[2]),
                             'sashing': bool(words[3]), 'on_point': bool(words[4]),
                             # (mode, count): mode 1 = specific count, 2 = one per block
                             'fit_top_bottom': words[5:7], 'fit_sides': words[7:9],
                             'other': words[5:]}
        elif tag == b'PA':
            out['palette'] = [tuple(body[i:i + 3]) for i in range(0, 768, 3)]
        elif tag == b'FA':
            out['fabrics'] = [(_text(body[i + 2:i + 82]), _text(body[i + 82:i + 162]))
                              for i in range(0, size, 162)]
        else:
            raise QuiltError('unknown chunk %r at %d' % (tag, pos - 4 - size))
    return out


def read_palette(path):
    """A .PAL file: 256 colours as red, green, blue (and three more bytes, zero)."""
    with open(path, 'rb') as f:
        data = f.read()
    if len(data) != 771:
        raise QuiltError('a palette is 771 bytes, this is %d' % len(data))
    return [tuple(data[i:i + 3]) for i in range(0, 768, 3)]


# ---------------------------------------------------------------- where things are

def circle_offsets(shape):
    """True if a circle's points 2-5 are stored as offsets from its centre.

    The program does this to some newly drawn circles (small ones on the screen), and then
    shows them centred on 0,0 when the file is opened again.
    """
    p = shape['points']
    if shape['type'] != 402 or len(p) != 5:
        return False
    r = p[1][0]
    return r > 0 and p[1:] == [(r, 0), (0, -r), (-r, 0), (0, r)] and p[0] != (0, 0)


def circle_box(shape):
    """Left, top, right, bottom of a circle, where its maker drew it."""
    p = shape['points']
    dx, dy = p[0] if circle_offsets(shape) else (0, 0)
    return p[3][0] + dx, p[2][1] + dy, p[1][0] + dx, p[4][1] + dy


def outline(shape):
    """The line the program draws for one object, in its stored units (1/1000 inch)."""
    kind, p = shape['type'], shape['points']
    if kind == 402:                             # centre, right, top, left, bottom
        left, top, right, bottom = circle_box(shape)      # point 1 isn't always the middle
        cx, cy = (left + right) / 2, (top + bottom) / 2
        rx, ry = abs(right - left) / 2, abs(bottom - top) / 2
        return [(cx + rx * math.cos(a * math.pi / 36), cy + ry * math.sin(a * math.pi / 36))
                for a in range(72)]
    if kind in (400, 411):                      # centre, start, end, two corners of the box
        cx, cy = (p[3][0] + p[4][0]) / 2, (p[3][1] + p[4][1]) / 2
        rx, ry = abs(p[4][0] - p[3][0]) / 2, abs(p[4][1] - p[3][1]) / 2
        a, b = (math.atan2(-(y - cy) / (ry or 1), (x - cx) / (rx or 1)) for x, y in p[1:3])
        sweep = (b - a) % (2 * math.pi) or 2 * math.pi
        arc = [(cx + rx * math.cos(a + sweep * i / 48), cy - ry * math.sin(a + sweep * i / 48))
               for i in range(49)]
        return arc if kind == 400 else [(cx, cy)] + arc
    if kind == 414:                             # 4 control points, then the curve as lines
        return p[4:]
    return p


def place(q):
    """Return [(shape, outline in inches)], in drawing order.

    Without a layout the points are simply inches from the top left of the work area.
    In a layout each design (a block, a border section, a sash) is stored in its own
    drawing coordinates, and is stretched from its bounding box into its place.
    The cell numbers are only worked out for what format.md lists as checked.
    """
    lay = q['layout']
    if not lay:
        return [(s, [(x / 1000, y / 1000) for x, y in outline(s)]) for s in q['shapes']]

    width, height = lay['block_width'], lay['block_height']
    border = lay['border_width'] if lay['border'] else 0.0
    sash = lay['sash_width'] if lay['sashing'] else 0.0
    across, down = lay['across'], lay['down']
    if lay['on_point']:                        # each place is as wide as the block's diagonal
        width = height = math.hypot(width, height)
    total_w = 2 * border + across * width + (across - 1) * sash
    total_h = 2 * border + down * height + (down - 1) * sash

    groups = {}
    for s in q['shapes']:
        groups.setdefault((s['role'], s['section']), []).append(s)
    sides = {}
    for role, cell in groups:
        if role == 416 and cell >= 20:
            sides[cell // 10] = sides.get(cell // 10, 0) + 1

    placed = []
    for (role, cell), shapes in groups.items():
        row, col = divmod(cell % 100, 10)
        if role == 419:                        # already in quilt inches, under the blocks
            placed[:0] = [(s, [(x / 1000, y / 1000) for x, y in outline(s)]) for s in shapes]
            continue
        if role == 420:
            box = (border + col * (width + sash), border + (row - 1) * (height + sash),
                   width, height)
        elif role == 416:
            if cell < 10:                      # the design itself, not drawn
                continue
            side, n = cell // 10, cell % 10
            if side in (2, 4):
                length = (total_w - 2 * border) / sides[side]
                y = 0 if side == 2 else total_h - border
                box = (border + n * length, y, length, border)
            else:
                length = (total_h - 2 * border) / sides[side]
                x = 0 if side == 5 else total_w - border
                box = (x, border + n * length, border, length)
        elif role == 415:
            if cell < 10:
                continue
            x = 0 if cell in (10, 12) else total_w - border
            y = 0 if cell in (10, 11) else total_h - border
            box = (x, y, border, border)
        elif role == 418:
            if cell < 10:
                continue
            if cell >= 100:                    # lies flat, under block row "row"
                box = (border + col * (width + sash), border + row * height + (row - 1) * sash,
                       width, sash)
            else:                              # stands up, right of block "col"
                box = (border + (col + 1) * width + col * sash,
                       border + (row - 1) * (height + sash), sash, height)
        elif role == 417:
            if cell < 100:
                continue
            box = (border + (col + 1) * width + col * sash,
                   border + (row + 1) * height + row * sash, sash, sash)
        else:
            raise QuiltError('unknown role %d' % role)

        pts = [outline(s) for s in shapes]
        if role == 420 and lay['on_point']:
            half = 2 ** -.5
            pts = [[((x + y) * half, (y - x) * half) for x, y in p] for p in pts]
        xs = [x for p in pts for x, _ in p]
        ys = [y for p in pts for _, y in p]
        bx, by, bw, bh = box
        kx = bw / ((max(xs) - min(xs)) or 1)
        ky = bh / ((max(ys) - min(ys)) or 1)
        for s, p in zip(shapes, pts):
            placed.append((s, [(bx + (x - min(xs)) * kx, by + (y - min(ys)) * ky) for x, y in p]))
    return placed


def svg(q):
    placed = place(q)
    xs = [x for _, p in placed for x, _ in p] or [0, 1]
    ys = [y for _, p in placed for _, y in p] or [0, 1]
    w, h = max(xs) + .25, max(ys) + .25
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %g %g">'
           % (w * 96, h * 96, w, h), '<rect width="100%" height="100%" fill="white"/>']
    for s, p in placed:
        fill = 'none' if s['brush_style'] == 1 else '#%02x%02x%02x' % s['brush_rgb']
        line = 'none' if s['pen_style'] == 5 else '#%02x%02x%02x' % s['pen_rgb']
        dash = {1: ' stroke-dasharray="0.12 0.05"', 2: ' stroke-dasharray="0.03 0.03"'}.get(
            s['pen_style'], '')
        style = 'stroke="%s" stroke-width="%g"%s' % (line, max(1, s['pen_width'][0]) / 96, dash)
        d = ' '.join('%g,%g' % xy for xy in p)
        if s['type'] in (400, 403, 414):
            out.append('<polyline points="%s" fill="none" %s/>' % (d, style))
        else:
            out.append('<polygon points="%s" fill="%s" %s/>' % (d, fill, style))
    out.append('</svg>')
    return '\n'.join(out) + '\n'


def describe(path):
    if path.upper().endswith('.PAL'):
        colours = read_palette(path)
        print('%s: palette' % path)
        for i, rgb in enumerate(colours[:16]):
            print('  colour %2d  #%02x%02x%02x' % ((i + 1,) + rgb))
        return
    q = read(path)
    print('%s: %s version %d, title "%s", %d objects' %
          (path, q['kind'], q['version'], q['title'], len(q['shapes'])))
    if q['layout']:
        print('  layout ' + ', '.join('%s %s' % kv for kv in q['layout'].items()))
    if q['fabrics']:
        for i, (folder, name) in enumerate(q['fabrics']):
            print('  fabric %2d  %s\\%s' % (i + 1, folder, name))
    for s in q['shapes']:
        fill = BRUSH_STYLES.get(s['brush_style'], s['brush_style'])
        if fill == 'fabric':
            fill = 'fabric %d' % (s['fabric'] + 1)
        elif fill == 'solid':
            fill = '#%02x%02x%02x (colour %d)' % (s['brush_rgb'] + (s['brush_index'] + 1,))
        where = ROLES.get(s['role'], 'role %d' % s['role'])
        if q['layout'] and s['role'] == 420:
            where = 'block cell %d' % s['section']
        elif q['layout'] or s['role'] != 420:
            where += ' %d' % s['section']
        print('  %s, %s, group %d%s, fill %s, pen %s %d #%02x%02x%02x, %s' %
              ((TYPES.get(s['type'], 'type %d' % s['type']), where,
                s['group'], ', selected' if s['selected'] else '', fill,
                PEN_STYLES.get(s['pen_style'], s['pen_style']), s['pen_width'][0]) +
               s['pen_rgb'] + (' '.join('%g,%g' % (x / 1000, y / 1000) for x, y in s['points']),)))
        if circle_offsets(s):
            print('    (points 2-5 are offsets from point 1: Quilt-Pro reopens this circle at 0,0)')


def main(argv):
    if len(argv) >= 3 and argv[0] == '--svg':
        with open(argv[1], 'w') as f:
            f.write(svg(read(argv[2])))
        return 0
    if not argv:
        print(__doc__)
        return 1
    bad = 0
    for path in argv:
        try:
            describe(path)
        except (OSError, QuiltError) as e:
            print('%s: %s' % (path, e), file=sys.stderr)
            bad = 1
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
