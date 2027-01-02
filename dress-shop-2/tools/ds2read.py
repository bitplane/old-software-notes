#!/usr/bin/env python3
"""Reader for Dress Shop 2 files.
  ds2read.py USER.DBF                 measurements of every person (fields that are not empty)
  ds2read.py PIECE.PLT [OUT.png]      size of a saved or plotted piece (HPGL), and a picture of it
HPGL units: 1016 to the inch (0.025 mm), true size. Needs Pillow for the picture only.
"""
import re, struct, sys

UNITS = 1016.0

def read_dbf(path):
    b = open(path, 'rb').read()
    n, h, r = struct.unpack('<IHH', b[4:12])
    fields, o = [], 32
    while b[o] != 13:
        fields.append((b[o:o+11].split(b'\0')[0].decode(), chr(b[o+11]), b[o+16], b[o+17]))
        o += 32
    rows = []
    for i in range(n):
        rec = b[h+i*r:h+(i+1)*r]
        o, d = 1, {'_deleted': rec[:1] == b'*'}
        for name, _t, length, _dec in fields:
            d[name] = rec[o:o+length].decode('cp437').strip()
            o += length
        rows.append(d)
    return rows

def read_hpgl(path):
    """-> (lines [(x0,y0,x1,y1,pen,linetype)], labels [(x,y,text,height)])  in HPGL units"""
    s = open(path, 'rb').read().decode('cp437')
    lines, labels = [], []
    x = y = 0.0
    down, rel, pen, lt, h, term = False, False, 1, 0, 0.285, '\x03'
    i = 0
    ip, sx, sy = None, 1.0, 1.0        # IP + SC (PPD's own plotter output): user units -> plotter units
    num = r'-?\d+(?:\.\d+)?'
    while i < len(s):
        m = re.compile(r'\s*;*\s*([A-Z]{2})').match(s, i)
        if not m:
            i += 1
            continue
        op, i = m.group(1), m.end()
        if op == 'DT':                      # label terminator: the character right after DT
            if i < len(s) and s[i] != ';':
                term, i = s[i], i + 1
            else:
                term = '\x03'
            continue
        if op == 'LB':
            j = s.find(term, i)
            j = len(s) if j < 0 else j
            labels.append((x*sx, y*sy, s[i:j], h))
            i = j + 1
            continue
        a = re.compile(r'[^A-Z;]*').match(s, i)
        v = [float(t) for t in re.findall(num, a.group(0))]
        i = a.end()
        if op == 'PU': down = False
        elif op == 'PD': down = True
        elif op == 'PA': rel = False
        elif op == 'PR': rel = True
        elif op == 'IP' and len(v) >= 4: ip = v
        elif op == 'SC' and len(v) >= 4 and ip:
            sx, sy = (ip[2]-ip[0]) / (v[1]-v[0]), (ip[3]-ip[1]) / (v[3]-v[2])
        elif op == 'SP': pen = int(v[0]) if v else 0
        elif op == 'LT': lt = int(v[0]) if v else 0
        elif op == 'SI' and len(v) > 1: h = v[1] / 2.54
        if op in ('PU', 'PD', 'PA', 'PR'):
            for k in range(0, len(v) - 1, 2):
                nx, ny = (x + v[k], y + v[k+1]) if rel else (v[k], v[k+1])
                if down:
                    lines.append((x*sx, y*sy, nx*sx, ny*sy, pen, lt))
                x, y = nx, ny
    return lines, labels

def lettering(labels):
    """what a saved piece says about itself (first labels of the file, in a fixed order)"""
    t = [l[2] for l in labels]
    d = {}
    for x in t:
        m = re.search(r'PIECE LENGTH =\s*([\d.]+), WIDTH =\s*([\d.]+)', x)
        if m: d['length'], d['width'] = float(m.group(1)), float(m.group(2))
        m = re.match(r'DRESS SHOP 2\.0 (\S+) (.*),(Right|Left)', x)
        if m: d['block'], d['person'], d['side'] = m.groups()
        m = re.match(r'SEAM ALLOWANCE = ([\d.]+)', x)
        if m: d['seam'] = float(m.group(1))
        if x.startswith('Wear ease:'):
            d['ease'] = {k.strip(): float(v) for k, v in re.findall(r'([A-Za-z][A-Za-z ]*?)\s*=\s*(-?[\d.]+)', x[10:])}
    if len(t) > 2: d['garment'] = t[2].strip()
    d['notes'] = [x for x in t[4:] if not x.startswith('Wear ease:')]
    return d

def picture(lines, labels, out, size=1000):
    from PIL import Image, ImageDraw
    xs = [c for l in lines for c in (l[0], l[2])]
    ys = [c for l in lines for c in (l[1], l[3])]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    k = (size - 40) / max(x1 - x0, y1 - y0, 1)
    im = Image.new('RGB', (int((x1-x0)*k)+40, int((y1-y0)*k)+40), 'white')
    d = ImageDraw.Draw(im)
    P = lambda a, b: (20 + (a-x0)*k, im.height - 20 - (b-y0)*k)
    for a, b, c, e, pen, lt in lines:
        d.line([P(a, b), P(c, e)], fill=(150, 150, 150) if lt else (0, 0, 0), width=1 if lt else 2)
    for a, b, text, _h in labels:
        d.text(P(a, b), text, fill=(0, 90, 200))
    im.save(out)

if __name__ == '__main__':
    p = sys.argv[1]
    if p.upper().endswith('.DBF'):
        for row in read_dbf(p):
            print('deleted' if row.pop('_deleted') else '', {k: v for k, v in row.items() if v})
    else:
        lines, labels = read_hpgl(p)
        solid = [l for l in lines if l[5] == 0]
        xs = [c for l in solid for c in (l[0], l[2])]
        ys = [c for l in solid for c in (l[1], l[3])]
        print('%d solid lines, extent %.3f x %.3f in (x %.3f..%.3f, y %.3f..%.3f)' % (len(solid),
              (max(xs)-min(xs))/UNITS, (max(ys)-min(ys))/UNITS, min(xs)/UNITS, max(xs)/UNITS, min(ys)/UNITS, max(ys)/UNITS))
        for _x, _y, t, _h in labels:
            print('label:', t)
        d = lettering(labels)
        if 'length' in d:
            xs = [c for l in lines for c in (l[0], l[2])]
            ys = [c for l in lines for c in (l[1], l[3])]
            print('lettering says %.2f x %.2f, all pen-down lines %.2f x %.2f' % (d['length'], d['width'],
                  (max(xs)-min(xs))/UNITS, (max(ys)-min(ys))/UNITS))
        if len(sys.argv) > 2:
            picture(lines, labels, sys.argv[2])
