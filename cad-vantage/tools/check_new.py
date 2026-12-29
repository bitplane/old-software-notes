#!/usr/bin/env python3
"""Checks the drawings of the second round against what was typed. Usage: python3 -I check_new.py FOLDER"""
import glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cadvread import read

def brief(e):
    k, n = e['kind'], lambda v: f'{round(v, 4):g}'
    s = f'{k} {n(e["x"])},{n(e["y"])}'
    if k == 'line': s += f' {n(e["x2"])},{n(e["y2"])} t{e["ltype"]} w{n(e["width"])}'
    if k == 'circle': s += f' r{n(e["radius"])} t{e["ltype"]} w{n(e["width"])}'
    if k == 'arc': s += f' r{n(e["radius"])} {n(e["start"])}..{n(e["end"])} t{e["ltype"]} w{n(e["width"])}'
    if k == 'point': s += f' s{e["shape"]} {n(e["size"])}'
    if k == 'text': s += f' "{e["text"]}" f{e["font"]} h{n(e["height"])} a{n(e["angle"])} o{n(e["orient"])} j{e["just"]}'
    if e['rgb'] != (0, 0, 0): s += ' rgb%d,%d,%d' % e['rgb']
    return s

def font(f):
    return f['name'] + (' bold' if f['weight'] == 700 else '') + ' italic' * f['italic'] + ' underline' * f['underline'] + \
        ' strikeout' * f['strikeout'] + (f' cs{f["charset"]}' if f['charset'] else '')

def t(x, y, s, f=0, h=.3333, a=0, o=0, j=0):
    return f'text {x},{y} "{s}" f{f} h{h} a{a} o{o} j{j}'

SEL = ['line 10,90 40,70 t0 w0', 'circle 70,80 r10 t0 w0', 'arc 115,80 r10 0..180 t0 w0', 'point 20,40 s1 2', t(60, 40, 'ABC')]
XF = ['line 10,10 40,20 t0 w3', 'circle 60,60 r10 t0 w2', 'arc 90,60 r10 0..90 t0 w2', 'point 30,60 s1 4',
      t(70, 20, 'ABC'), t(20, 80, 'XY', a=30)]
AB, CD, EF, GH = t(20, 50, 'AB'), t(20, 20, 'CD', f=-1), t(60, 20, 'EF', f=1), t(60, 70, 'GH', h=.5)
A = ['Arial']
AT = ['Arial', 'Times New Roman']
ln = 'line 10,80 60,80 '
# name: (plot scale, elements, fonts)
WANT = {
    'opt0': (100, [], []), 'opt1': (100, [], ['Arial bold']),
    'sel0': (20, SEL, A), 'sel1': (20, SEL, A),
    'xf0': (20, XF, A),
    'xfscl2': (20, ['line -40,-20 20,0 t0 w3', 'circle 60,80 r20 t0 w2', 'arc 120,80 r20 0..90 t0 w2', 'point 0,80 s1 8',
                    t(80, 0, 'ABC', h=.6667), t(-20, 120, 'XY', h=.6667, a=30)], A),
    'xfsclh': (20, ['line 35,25 50,30 t0 w3', 'circle 60,50 r5 t0 w2', 'arc 75,50 r5 0..90 t0 w2', 'point 45,50 s1 2',
                    t(65, 30, 'ABC', h=.1667), t(40, 60, 'XY', h=.1667, a=30)], A),
    'xfrot90': (20, ['line 90,-10 80,20 t0 w3', 'circle 40,40 r10 t0 w2', 'arc 40,70 r10 90..180 t0 w2', 'point 40,10 s1 4',
                     t(80, 50, 'ABC', a=90), t(20, 0, 'XY', a=120)], A),
    'fnt1': (20, [AB], A), 'fnt0': (20, [], A), 'fnt2': (20, [AB, CD], A), 'fnt3': (20, [AB, CD, EF], AT),
    'fnt4': (20, [AB, CD, EF, GH], AT), 'pst1': (20, [EF], AT),
    'lcblack': (20, [ln + 't0 w0'], []), 'lcred': (20, [ln + 't0 w0 rgb255,0,0'], []),
    'lcwhite': (20, [ln + 't0 w0 rgb255,255,255'], []), 'ltdash': (20, [ln + 't1 w0'], []),
    'lwide': (20, [ln + 't0 w2'], []), 'scale10': (10, [ln + 't0 w0'], []),
    'txbase': (20, [t(60, 50, 'AB')], A), 'txang30': (20, [t(60, 50, 'AB', a=30)], A),
    'txsize36': (20, [t(60, 50, 'AB', h=.5)], A), 'txbold': (20, [t(60, 50, 'AB')], ['Arial bold']),
    'txital': (20, [t(60, 50, 'AB')], ['Arial italic']), 'txunder': (20, [t(60, 50, 'AB')], ['Arial underline']),
    'txstrike': (20, [t(60, 50, 'AB')], ['Arial strikeout']), 'txcb': (20, [t(60, 50, 'AB', j=30)], A),
    'ptplus': (20, ['point 60,50 s1 2'], []), 'ptx': (20, ['point 60,50 s2 2'], []),
    'circle': (20, ['circle 60,50 r20 t0 w0'], []), 'arc': (20, ['arc 60,50 r20 0..90 t0 w0'], []),
    'symbol': (20, [t(20, 50, 'abc'), t(60, 50, 'abc', f=1)], ['Symbol cs2', 'Wingdings cs2']),
}
for name, face, a, o in [('vr00', 'Roman', 0, 0), ('vra30', 'Roman', 30, 0), ('vro30', 'Roman', 0, 30),
                         ('vra30o30', 'Roman', 30, 30), ('vscript', 'Script', 0, 30), ('vmodern', 'Modern', 0, 30)]:
    WANT[name] = (20, [t(40, 40, 'ABC', h=.5, a=a, o=o)], [face + ' cs255'])

bad = 0
files = {os.path.basename(f)[:-4]: f for f in glob.glob(sys.argv[1] + '/*.dwg')}
for name, (scale, els, fonts) in WANT.items():
    if name not in files:
        print(name, 'MISSING'); bad += 1; continue
    d = read(files[name])
    got = (d['scale'], [brief(e) for e in d['elements']], [font(f) for f in d['fonts'].values()])
    if got != (scale, els, fonts) or any(e['zero'] for e in d['elements']) or d['reserved'] != bytes(32):
        print(name, 'DIFFERS', got); bad += 1
print(len(WANT), 'drawings checked,', bad, 'wrong;', len(set(files) - set(WANT)), 'files without an expectation')
