#!/usr/bin/env python3
"""List the elements of a CoCreate ME10 MI file (plain or gzip). Usage: python3 -I mi_elements.py [--dump] FILE...
--dump prints every line of the file except the preview picture, one section per line.
Covers the records in new/testdata (MI 2.80 from ME10 11.00); see new/notes/format.md."""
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
         'TEX', 'LED', 'DSGL', 'DDIA', 'DTA', 'DTF', 'DAF', 'DDA', 'DLA', 'DTV'}      # listed with their raw fields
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

def parse(path):
    pts, out = {}, []
    for r in records(read(path)):
        while r and r[0] not in KINDS | OTHER:
            r = r[1:]                                      # part name after #~6
        if not r:
            continue
        kind = r[0]
        if kind == 'P':
            pts[r[1]] = (float(r[2]), float(r[3]))
            continue
        if kind not in KINDS:
            out.append((kind, r[1:]))
            continue
        n = int(r[6])                                      # number of attribute references
        d = r[7 + n:]
        e = {'id': r[1], 'colour': COLOUR.get(int(r[2]), r[2]), 'linetype': LINE.get(int(r[3]), r[3])}
        if kind == 'LIN':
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
        for kind, e in parse(f):
            if kind in ('ASSP', 'ATNS', 'PSTAT'):
                continue
            s = str(e)
            print('  ', kind, s if len(s) < 300 else s[:300] + ' ...')
