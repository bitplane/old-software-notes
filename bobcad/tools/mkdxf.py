#!/usr/bin/env python3
"""mkdxf.py OUTDIR - writes the small DXF R12 files that were opened in the demo to see what it imports."""
import sys, os
def w(name, ents, blocks=()):
    out = []
    def sec(n, rows):
        out.extend([0, 'SECTION', 2, n]); out.extend(rows); out.extend([0, 'ENDSEC'])
    if blocks: sec('BLOCKS', blocks)
    sec('ENTITIES', ents); out += [0, 'EOF']
    open(os.path.join(sys.argv[1], name), 'w', newline='').write(''.join(f'{v}\r\n' for v in out))
def e(kind, *pairs, layer='0', color=None):
    r = [0, kind, 8, layer] + ([62, color] if color else [])
    for code, val in pairs: r += [code, val]
    return r
def xy(x, y, n=0): return [(10+n, x), (20+n, y), (30+n, 0)]
w('BASIC.DXF',
  e('LINE', *xy(0, 0), *xy(4, 0, 1), layer='1', color=1) +
  e('CIRCLE', *xy(2, 2), (40, 1), layer='2', color=3) +
  e('ARC', *xy(5, 1), (40, 1), (50, 0), (51, 90), layer='3', color=5) +
  e('TEXT', *xy(0, 3.5), (40, 0.25), (1, 'PLATE A'), layer='4', color=2))
vert = lambda x, y: e('VERTEX', *xy(x, y))
w('MORE.DXF',
  e('POINT', *xy(0, 0)) +
  e('POLYLINE', (66, 1), *xy(0, 0), (70, 1)) + vert(1, 1) + vert(3, 1) + vert(3, 2) + e('SEQEND') +
  e('SOLID', *xy(4, 1), *xy(5, 1, 1), *xy(4, 2, 2), *xy(5, 2, 3)) +
  e('INSERT', (2, 'CROSS'), *xy(2, 4)) +
  e('ELLIPSE', *xy(6, 4), (11, 1), (21, 0), (31, 0), (40, 0.5), (41, 0), (42, 6.283185)),
  blocks=e('BLOCK', (2, 'CROSS'), (70, 0), *xy(0, 0)) + e('LINE', *xy(-.5, 0), *xy(.5, 0, 1)) +
         e('LINE', *xy(0, -.5), *xy(0, .5, 1)) + e('ENDBLK'))
w('PLINE.DXF', e('POLYLINE', (66, 1), *xy(0, 0), (70, 1)) + vert(1, 1) + vert(3, 1) + vert(3, 2) + e('SEQEND'))
