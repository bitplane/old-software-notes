#!/usr/bin/env python3
"""Compare ../../testdata/fine/ with the numbers that were typed (settings.txt there, and EMB below).
usage: python3 -B -I check_fine.py"""
import math, os, sys
here = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
from las_read import read, pieces, LINE, CIRCLE, IMAGE, INSERT, TEXT
F = os.path.join(here, '../../testdata/fine')
bad, n = [], 0
def want(name, what, a, b, tol=0.002):
    global n
    n += 1
    if (abs(a - b) > tol) if isinstance(b, float) else (a != b):
        bad.append('%s: %s is %r, expected %r' % (name, what, a, b))
def sheet(p):
    t = open(p, encoding='cp1252').read().split('\n')
    return dict(l.strip().split(' = ', 1) for l in t if ' = ' in l)
def boxes(path):
    """label -> (width, height) of every piece"""
    out = {}
    for q in pieces(path):
        if q['box']:
            x0, y0, x1, y1 = q['box']
            out[q['labels'][0] if q['labels'] else q['name']] = (x1 - x0, y1 - y0)
    return out
KEY = {'head': 'Around Forehead', 'brim': 'Brim Depth', 'band': 'Band Height', 'diam': None, 'len': 'Finished Length',
       'h': 'Bag Height', 'w': None, 'd': 'Bag Depth', 'ph': 'Pocket Height', 'pw': 'Pocket Width'}
WRAPS = ('EVENINGWRAP', 'TUNIC', 'PONCHO', 'APRON', 'SHAWL', 'CAPE')
for line in open(F + '/settings.txt'):
    name, style, *kv = line.split()
    kv = dict(a.split('=') for a in kv)
    cm = 'cm' in kv
    s = sheet('%s/%s-STYLE.DXF' % (F, name))
    rnd = lambda v: round(float(v) / 2.54) if cm else round(float(v))   # what the program drafts, in inches (half to even)
    if style not in ('SLIPPERS', 'THONGS'):       # their style sheet records the last wrap instead
        for k, v in kv.items():
            if k in ('cm', 'pocket', 'flap'):
                continue
            key = KEY.get(k)
            if k == 'w':
                key = 'Finished Width' if style in WRAPS else 'Bag Width'
            if k == 'diam':
                key = 'Hat Diameter' if style == 'EARMUFFS' else 'Bag Diameter'
            if k == 'head':
                shown = float(v)
            elif k in ('ph', 'pw'):
                shown = float(round(float(v)))
            else:
                shown = float(round(rnd(v) * 2.54)) if cm else float(v)
            if cm and k in ('ph', 'pw'):
                shown = float(v)
            want(name, 'sheet ' + key, float(s[key]), shown)
    b = boxes('%s/%s.LAS' % (F, name))
    if style == 'SUNHAT':
        head = float(kv['head']) / (2.54 if cm else 1)
        want(name, 'crown diameter', b['Sun Hat Crown - Cut 1'][0], head / math.pi + 0.75)
        want(name, 'band length', b['Sun Hat Band - Cut 1'][0], head + 0.75)
        want(name, 'band height', b['Sun Hat Band - Cut 1'][1], rnd(kv['band']) + 0.75)
    if style == 'SLIPPERS':
        w, h = b['Slipper Bottom - Cut 4']
        want(name, 'slipper width', w, rnd(kv['w']) + 0.75, 0.03)
        want(name, 'slipper length', h, rnd(kv['len']) + 0.75, 0.03)
    if kv.get('pocket') == 'PATCH':
        ph = rnd(kv['ph']) if 'ph' in kv else 4
        pw = rnd(kv['pw']) if 'pw' in kv else 3
        w, h = boxes('%s/%s-POCKET.LAS' % (F, name))['Patch Pocket']
        want(name, 'pocket width', w, pw + 0.75)
        want(name, 'pocket height', h, ph + 1.75)

# embroidery: (picture, angle, width, height, x, y) of every picture, wherever it is in the file; None = not checked
S, T, A = 'star.bmp', 'tall.bmp', 'étoile.bmp'
N = None
EMB = {
 'BASE': [], 'DELETED': [],
 'STAR-ROT30': [(S,30,10,10)], 'STAR-ROT45': [(S,45,10,10)], 'STAR-ROT30-ROT30': [(S,60,10,10)], 'STAR-ROT315': [(S,315,10,10)],
 'STAR-ROT90-ROT45': [(S,135,10,10)], 'STAR-ROT90-ROT90-ROT90': [(S,270,10,10)], 'STAR-ROT90-ROT90': [(S,180,10,10)],
 'STAR-ROT100': [(S,0,-10,-10)], 'STAR-ROT135': [(S,0,-10,-10)], 'STAR-ROT180': [(S,0,-10,-10)], 'STAR-ROT225': [(S,0,-10,-10)],
 'STAR-ROT270': [(S,0,-10,-10)], 'STAR-ROT270-TYPED': [(S,0,-10,-10)], 'STAR-FLIPBOTH': [(S,0,-10,-10)],
 'STAR-STRETCH': [(S,0,15,5,7.5,12.5)], 'STAR-SCALE200': [(S,0,20,20,5,5)], 'STAR-SCALE5': [(S,0,.5,.5,14.75,14.75)],
 'STAR-COPY': [(S,0,10,10,10,10), (S,0,10,10,15,10)], 'STAR-NEGATIVE': [(S,0,10,10)],
 'COPY-TWICE': [(A,0,2,2,14,14), (A,0,2,2,19,14), (A,0,2,2,24,14)],
 'TWO-STAR-TALL': [(S,0,10,10,10,10), (T,0,10/3,10,10,10)], 'TWO-TALL-STAR': [(T,0,10/3,10,10,10), (S,0,10,10,10,10)],
 'MONO': [('mono.bmp',0,20/3,10,10,10)], 'MONO-ROT90': [('mono.bmp',90,20/3,10)], 'GREY': [('grey.jpg',0,10,20/3,10,10)],
 'ACCENT': [(A,0,10,10,10,10)], 'LONGNAME': [('a rather long name for an embroidery picture number 1.bmp',0,10,20/3,10,10)],
 'ACCENT-ROT90': [(A,90,10,10,20,10)], 'ACCENT-ROT90-FLIPV': [(A,90,-10,10,20,10)], 'ACCENT-ROT90-FLIPH': [(A,90,10,-10,20,10)],
 'ACCENT-FLIPV-ROT90': [(A,90,-10,10,20,10)],
 'GROUP-PICTURES': [(T,0,5/3,5), (S,0,5,5)], 'GROUP-PICTURES-MOVED': [(T,0,5/3,5), (S,0,5,5)],
 'GROUP-UNGROUPED': [(T,0,5/3,5), (S,0,5,5)], 'GROUP-NESTED': [(T,0,5/3,5), (S,0,5,5), (A,0,3,3)],
 'UNGROUP-CROWN': [], 'UNGROUP-CROWN-MOVED': [], 'TWO-PIECES-GROUP': [], 'TWO-PIECES-GROUP-MOVED': [],
 'ALL': [('grey.jpg',45,10,20/3), (T,0,5/3,5), (A,0,2,2), (S,0,3,3)],
}
def images(path):
    blocks, top = read(path)
    out = []
    def walk(es):
        for e in es:
            if e['kind'] == IMAGE:
                out.append(e)
            elif e['kind'] == INSERT:
                walk(blocks[e['block']][1])
    walk(top)
    return out
for name, exp in EMB.items():
    p = '%s/EMB-%s.LAS' % (F, name)
    got = images(p)
    want(name, 'number of pictures', len(got), len(exp))
    # an ungrouped group's pictures are loose; the block left behind is not walked
    if name.startswith('GROUP'):
        got = sorted(got, key=lambda e: e['pts'][0][0]); exp = [x for x in exp]
        got.sort(key=lambda e: ('tall.bmp', 'star.bmp', 'étoile.bmp').index(e['path'].split('\\')[-1]))
    for e, x in zip(got, exp):
        pic, ang, w, h, *at = x
        want(name, 'picture', e['path'].split('\\')[-1], pic)
        want(name, 'angle', math.degrees(e['angle']) % 360, float(ang), 0.01)
        want(name, 'width', e['width'], float(w)); want(name, 'height', e['height'], float(h))
        for i, v in enumerate(at):
            want(name, 'xy'[i], e['pts'][0][i], float(v))
b = open(F + '/EMPTY.LAS', 'rb').read()
want('EMPTY', 'bytes', b.hex(), '04000000010000000000000000000000')
print(n, 'comparisons,', len(bad), 'differ')
print('\n'.join(bad))
