#!/usr/bin/env python3
"""mkasc.py OUTDIR - writes our CADja .ASC test files (one per object type, plus pairs that differ in one thing).
They are Atari ST bytes with CR LF, except LF.ASC (LF only). No export is possible in the demo: we write them."""
import math, os, sys

HEAD = ['M,1,1', 'D,4,Q', 'x0=0,y0=0']
def li(x, y, x1, y1, layer=1, pen=3, style='Vo'):
    return [f'LI,{layer},{pen},{style}', f'x={x},y={y},x1={x1},y1={y1}']
def kr(xm, ym, r, aw, ew, g=3, layer=1, pen=3, style='Vo', ends=None):
    pt = lambda a: (round(xm + r*math.cos(math.radians(a)), 8), round(ym + r*math.sin(math.radians(a)), 8))
    p1, p2 = (pt(aw), pt(ew)) if g == 3 else (pt(ew), pt(aw))
    if ends: p1, p2 = ends
    return [f'KR,{layer},{pen},{style}', f'xm={xm},ym={ym},r={r},aw={aw},ew={ew}',
            f'x1={p1[0]:g},y1={p1[1]:g},x2={p2[0]:g},y2={p2[1]:g},g={g}']
def pu(x, y, nr, layer=1): return [f'PU,{layer},3,Vo', f'x={x},y={y},nr={nr}']
def te(x, y, text, th=5, tw=0, layer=1, pen=3): return [f'TE,{layer},{pen},Vo', f'x1={x},y1={y},th={th},tw={tw}', text]
def sc(lines, layer=1, pen=1):
    return [f'SC,{layer},{pen},Vo'] + [f'x={a},y={b},x1={c},y1={d}' for a, b, c, d in lines] + ['SCE']
def box(x0, y0, x1, y1): return li(x0,y0,x1,y0)+li(x1,y0,x1,y1)+li(x1,y1,x0,y1)+li(x0,y1,x0,y0)

# 45 degree hatch of the square 20..60, 5 mm apart (y = x + c)
hatch = [(max(20, 20-c), max(20, 20+c), min(60, 60-c), min(60, 60+c)) for c in range(-35, 40, 5)]
STYLES = ['Vo', 'S-k', 'S-l', 'S-p-p', 'S-p', 'P-p']
files = {
 'PUNKT':   pu(50, 50, 1) + pu(100, 50, 2000),
 'LINIE':   li(20, 20, 100, 60),
 'LINIEN':  sum((li(20, 20+20*i, 150, 20+20*i, style=s) + te(160, 18+20*i, s) for i, s in enumerate(STYLES)), [])
            + li(20, 150, 150, 150, style='XX') + te(160, 148, 'XX'),
 'STIFTE':  sum((li(20, 20+12*i, 150, 20+12*i, pen=p) + te(160, 18+12*i, f'Stift {p}') for i, p in enumerate([1,2,3,4,5,12])), [])
            + li(20, 110, 150, 110, layer=2, pen=1) + li(20, 125, 150, 125, layer=5, pen=4),
 'KREIS':   kr(100, 80, 40, 0, 360),
 'BOGEN3':  kr(100, 80, 40, 0, 90, g=3),
 'BOGEN2':  kr(100, 80, 40, 0, 90, g=2),
 'BOGENW':  kr(60, 80, 30, 0, 90, ends=((180, 80), (150, 110))) + kr(200, 80, 30, 270, 45),
 'TEXT':    te(20, 20, 'H 2.5', 2.5) + te(20, 35, 'H 5', 5) + te(20, 55, 'H 10', 10) + te(20, 90, 'H 20', 20)
            + te(150, 50, 'Winkel 90', 5, 90) + te(180, 50, 'Winkel 45', 5, 45)
            + te(20, 130, 'äöüÄÖÜß ,;=x1=', 5) + te(20, 150, 'abcdefghijklmnopqrstuvwxyz0123456789', 5),
 'SCHRAFF': box(20, 20, 60, 60) + sc(hatch),
 'BEM':     ['BE'] + li(20, 40, 20, 62, pen=1) + li(100, 40, 100, 62, pen=1) + li(20, 60, 100, 60, pen=1)
            + te(55, 62, '80', 5, 0, pen=2) + ['BEE'] + li(20, 40, 100, 40),
}
 
files['GRENZ'] = (li(20, 20, 150, 20, layer=40) + te(160, 18, 'Ebene 40') + li(20, 35, 150, 35, layer=41) + te(160, 33, 'Ebene 41')
    + li(20, 50, 150, 50, pen=13) + te(160, 48, 'Stift 13') + li(20, 65, 150, 65, pen=1) + te(160, 63, 'danach')
    + li(-20, 80, 350, 80) + te(160, 83, 'x=-20 bis 350'))
base = li(20, 20, 100, 20) + te(20, 40, 'Test', 10) + kr(100, 80, 20, 0, 360)
variants = {
 'BASIS':  HEAD + base,
 'MASS2':  ['M,1,2', 'D,4,Q', 'x0=0,y0=0'] + base,
 'FMTA3H': ['M,1,1', 'D,3,H', 'x0=0,y0=0'] + base,
 'NULL50': ['M,1,1', 'D,4,Q', 'x0=50,y0=50'] + base,
 'NOHEAD': base,
 'UNBEK':  HEAD + li(20, 20, 100, 20) + ['ZZ,1,3,Vo', 'x=1,y=2'] + li(20, 40, 100, 40),
}

def write(path, lines, eol='\r\n'):
    with open(path, 'wb') as f: f.write(''.join(l + eol for l in lines).replace('\u00df', '\u20a7').encode('cp437'))   # Atari \u00df is byte 9E

out = sys.argv[1]
for n, body in files.items(): write(os.path.join(out, n + '.ASC'), HEAD + body)
for n, lines in variants.items(): write(os.path.join(out, n + '.ASC'), lines)
write(os.path.join(out, 'LF.ASC'), HEAD + base, '\n')
