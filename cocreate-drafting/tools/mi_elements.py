#!/usr/bin/env python3
"""List the elements of a CoCreate ME10 MI file (plain or gzip). Usage: python3 -I mi_elements.py [--dump] FILE...
--dump prints every line of the file except the preview picture, one section per line.
Reads the records in new/testdata (MI 2.80 from ME10 11.00); see new/notes/format.md."""
import sys, gzip

COLOUR = {0: 'black', 1: 'red', 2: 'green', 3: 'yellow', 4: 'blue', 5: 'magenta', 6: 'cyan', 7: 'white'}
LINE = {0: 'solid', 1: 'dashed', 2: 'dotted', 3: 'dot-center', 5: 'long-dashed', 6: 'dash-center',
        7: 'phantom', 10: 'center-dash-dash'}

def read(path):
    data = open(path, 'rb').read()
    if data[:2] == b'\x1f\x8b':
        data = gzip.decompress(data)
    return data.decode('latin-1').replace('\r', '').split('\n')

def records(lines):
    rec, on = [], False
    for l in lines:
        if l.startswith('#~') or l.startswith('##~~'):
            sec = l[2:]
            on = on or sec == '41'
            if sec == '6':
                skip = True      # the line after #~6 is the part name
            rec = []
            continue
        if not on:
            continue
        if l == '|~':
            yield rec
            rec = []
        else:
            rec.append(l)

OTHER = {'CENL', 'SYML', 'COC', 'PFA', 'ASSE', 'ASSP', 'ATNS', 'PSTAT', 'HAPP',
         'TEX', 'LED', 'BAL', 'DSGL', 'DDIA', 'DTA', 'DTF', 'DAF', 'DDA', 'DLA', 'DTV'}      # listed with their raw fields
KINDS = {'P', 'LIN', 'CIR', 'ARC', 'FIL', 'CLIN', 'CCIR', 'PMA', 'SPL', 'BSPL', 'HAT'}

def dump(path):
    sec, out = None, []
    for l in read(path):
        if l.startswith('#~'):
            sec = l
            out.append('\n' + l + ':')
        elif sec != '#~31':
            out.append('/' if l == '|~' else l)
    print(' '.join(out))

def unit(path):
    """(millimetres per unit, name) from the header; coordinates are in that unit."""
    lines = read(path)
    for i, l in enumerate(lines):
        if l in ('mm', 'in') and i:
            return lines[i - 1], l

def colour(v):
    """0..7 are the basic colours; any other is 65 + (r<<2) + (g<<12) + (b<<22), r g b 0..255."""
    v = int(v)
    if v in COLOUR:
        return COLOUR[v]
    v -= 65
    return 'rgb(%d,%d,%d)' % ((v >> 2) & 255, (v >> 12) & 255, (v >> 22) & 255)

def face_colour(v):
    """FACE_COLOR info of a covering face: 0x00RRGGBB as generated (default 47,47,100), 0x01RRGGBB once set by the user."""
    v = int(v)
    return {'rgb': ((v >> 16) & 255, (v >> 8) & 255, v & 255), 'set': bool(v >> 24)}

def pixmaps(path):
    """The PXMAP records of section #~31: the preview picture (id 1) and any placed bitmaps. Fields: PXMAP, id, ?, name,
    width, height, bits, x1, y1, x2, y2 (drawing units), 9 unexplained numbers, number of colours, r g b of each,
    then runs COUNTxINDEX (index from 1), rows from the top."""
    lines = read(path)
    if '#~31' not in lines:
        return []
    out, rec = [], []
    for l in lines[lines.index('#~31') + 1:]:
        if l.startswith('#~') or l.startswith('##~~'):
            break
        if l != '|~':
            rec.append(l)
            continue
        if rec and rec[0] == 'PXMAP':
            rec = rec[1:]
        w, h = int(rec[3]), int(rec[4])
        n = int(rec[19])
        colours = [tuple(int(v) for v in rec[20 + 3 * i:23 + 3 * i]) for i in range(n)]
        px = []
        for run in ' '.join(rec[20 + 3 * n:]).split():
            count, index = run.split('X')
            px += [colours[int(index) - 1]] * int(count)
        out.append({'id': rec[0], 'name': rec[2], 'width': w, 'height': h, 'bits': int(rec[5]),
                    'box': tuple(float(v) for v in rec[6:10]), 'colours': colours, 'pixels': px})
        rec = []
    return out

def common(r):
    """The fields every drawn record starts with: id, colour, linetype, width, 0, n, n attribute ids."""
    n = int(r[6])
    e = {'id': r[1], 'colour': colour(r[2]), 'linetype': LINE.get(int(r[3]), r[3])}
    w = float(r[4])
    if w > 0:
        e['pensize'] = w
    if w < 0:
        e['linesize'] = -w
    return e, r[7:7 + n], r[7 + n:]

def assembly(r):
    """ASSE id, n, n ids (PSTAT), name, drawing scale, 0, 0, x, y, number of subparts, then per subpart:
    id of the part it shares with (0 in the others), 0, 0, n, n attribute ids, part id, 3x3 matrix by rows, part number."""
    n = int(r[2])
    ids, d = r[3:3 + n], r[3 + n:]
    e = {'id': r[1], 'name': d[0], 'scale': float(d[1]), 'at': (float(d[4]), float(d[5])), 'state': ids, 'parts': []}
    i = 7
    for _ in range(int(d[6])):
        m = int(d[i + 3])
        part = d[i + 4 + m]
        matrix = [float(x) for x in d[i + 5 + m:i + 14 + m]]
        e['parts'].append({'part': part, 'matrix': matrix[:6], 'number': d[i + 14 + m]})
        i += 15 + m
    return e

def parse(path):
    pts, out, info = {}, [], {}
    for r in records(read(path)):
        while r and r[0] not in KINDS | OTHER:
            r = r[1:]                                      # part name after #~6
        if not r:
            continue
        kind = r[0]
        if kind == 'P':
            pts[r[1]] = (float(r[2]), float(r[3]))
            continue
        if kind == 'ASSP':
            info[r[1]] = r[3]
        if kind == 'ASSE':
            out.append((kind, assembly(r)))
            continue
        if kind == 'PSTAT':                                # id, 0, 1 on a symbol part
            out.append((kind, {'id': r[1], 'symbol': r[3] == '1'}))
            continue
        if kind == 'HAPP':                                 # id, n, then per line family
            out.append((kind, {'id': r[1], 'lines': [
                {'offset': float(a), 'distance': float(b), 'angle_rad': float(c), 'colour': colour(d), 'linetype': LINE.get(int(f), f)}
                for a, b, c, d, f in (r[3 + 5 * i:8 + 5 * i] for i in range(int(r[2])))]}))
            continue
        if kind == 'PFA':                                  # id, n, n attribute ids, hatch id or 0, outline, holes
            n = int(r[2])
            d = r[3 + n:]
            fc = [info[i].split(':')[1] for i in r[3:3 + n] if info.get(i, '').startswith('FACE_COLOR:')]
            out.append((kind, {'id': r[1], 'hatch': d[0] if d[0] != '0' else None, 'outline': d[1],
                               'holes': d[3:3 + int(d[2])], 'face_colour': face_colour(fc[0]) if fc else None}))
            continue
        if kind == 'DSGL':                                 # one straight dimension; no colour or line type of its own
            n = int(r[2])
            d = r[3 + n:]
            out.append((kind, {'id': r[1], 'text_at': (float(d[7]), float(d[8])), 'value': float(d[20]),
                               'shown': float(d[21]), 'points': [pts.get(i) for i in d[:4]], 'fields': d}))
            continue
        if kind not in KINDS | {'COC', 'TEX', 'LED'}:
            out.append((kind, r[1:]))
            continue
        e, attrs, d = common(r)
        layers = sorted({info[i] for i in attrs if i in info and not info[i].startswith(('PD_ZONE', 'Z_LEVEL'))})
        if layers and layers != ['LAYER: 1']:
            e['info'] = layers
        if kind == 'COC':                                  # 1 hatch outline, 2 open polyline, 3 closed polyline
            e.update(type={'1': 'hatch outline', '2': 'polyline', '3': 'closed polyline'}.get(d[0], d[0]), elements=d[3:3 + int(d[2])])
        elif kind == 'TEX':
            cnt = int(d[21])
            e.update(adjust=int(d[0]), matrix=[float(x) for x in d[1:7]], font=d[12], frame=d[14] if d[14] != '0' else None,
                     width=float(d[16]), height=float(d[17]), slant_rad=float(d[18]), linespace=float(d[19]),
                     filled=d[20] == '1',
                     text=[t.encode('latin-1').decode('hp_roman8') for t in d[22:22 + 2 * cnt:2]])
        elif kind == 'LED':
            cnt = int(d[2])
            e.update(arrow={'1': 'arrow', '2': 'dot'}.get(d[0], d[0]),
                     points=[(float(d[3 + 3 * i]), float(d[4 + 3 * i])) for i in range(cnt)])
        elif kind == 'LIN':
            e.update(p1=pts[d[0]], p2=pts[d[1]])
        elif kind == 'CIR':
            e.update(centre=pts[d[0]], on=pts[d[1]])
        elif kind in ('ARC', 'FIL'):
            e.update(centre=pts[d[0]], begin=pts[d[1]], end=pts[d[2]])
        elif kind == 'CLIN':
            e.update(point=pts[d[0]], direction=(float(d[1]), float(d[2])))
        elif kind == 'CCIR':
            e.update(centre=pts[d[0]], radius=float(d[1]))
        elif kind == 'PMA':
            e.update(at=[pts[i] for i in d[1:1 + int(d[0])]])
        elif kind == 'SPL':
            cnt = int(d[0])
            e.update(type={'1': 'natural', '4': 'cyclic'}.get(d[1], d[1]), angles=(float(d[2]), float(d[3])),
                     damping=[float(x) for x in d[4:4 + 2 * cnt:2]], points=[pts[i] for i in d[5:4 + 2 * cnt:2]])
        elif kind == 'BSPL':
            cnt = int(d[6]); k = int(d[7 + cnt])
            e.update(order=int(d[0]), closed=d[1] != '0', t=(float(d[2]), float(d[3])), begin=pts[d[4]],
                     end=pts[d[5]], control=[pts[i] for i in d[7:7 + cnt]],
                     knots=[float(x) for x in d[8 + cnt:8 + cnt + k]])
            rest = d[8 + cnt + k:]                          # interpolation points: n, then 7 values each
            if rest and rest[0] != '0':
                e['through'] = [pts[rest[1 + 7 * i]] for i in range(int(rest[0]))]
        elif kind == 'HAT':
            e.update(ref=(float(d[0]), float(d[1])), angle_rad=float(d[2]), distance=float(d[3]))
        out.append((kind, e))
    return out

if __name__ == '__main__':
    args = sys.argv[1:]
    if args[:1] == ['--dump']:
        for f in args[1:]:
            print(f)
            dump(f)
        sys.exit()
    for f in args:
        print(f, 'unit', unit(f))
        for x in pixmaps(f):
            print('   PXMAP', x['name'], x['width'], 'x', x['height'], 'box', x['box'], len(x['colours']), 'colours')
        for kind, e in parse(f):
            if kind in ('ASSP', 'ATNS') or kind == 'PSTAT' and not e['symbol']:
                continue
            s = str({k: v for k, v in e.items() if k != 'fields'} if isinstance(e, dict) else e)
            print('  ', kind, s if len(s) < 300 else s[:300] + ' ...')
