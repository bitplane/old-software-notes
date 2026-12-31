#!/usr/bin/env python3
"""Compare read_flx.py with the program's own entget listings: compare_listings.py FINE_DIRECTORY"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import read_flx


def parse(line):
    """A flat list of (code, value) from one listing line; extended data stays as text."""
    line = line.split(' (-3 ')[0] + ')'
    out = {}
    for code, dot, value in re.findall(r"\((-?\d+)( \.)? (.*?)\)(?= \(|\)|$)", line[line.index('((') + 1:]):
        out[int(code)] = value if dot else tuple(float(v) for v in value.split())
    return out


def expected(e, drawing):
    """The same group codes, worked out from what the reader gives."""
    r = math.radians
    layers = {l['index']: l['name'] for l in drawing['layers']}
    types = {t['index']: t['name'] for t in drawing['linetypes']}
    types.update({0xfffe: 'BYBLOCK', 0xffff: 'BYLAYER'})
    k = e['type']
    g = {0: k, 8: layers[e.get('layer', 0)], 5: '%X' % e['handle'], 210: e.get('extrusion', (0, 0, 1))}
    if 'color' in e: g[62] = e['color']
    if 'linetype' in e: g[6] = types[e['linetype']]
    if 'thickness' in e: g[39] = e['thickness']
    if 'paper' in e: g[67] = e['paper']
    if k == 'POINT': g.update({10: e['at']})
    elif k == 'LINE': g.update({10: e['from'], 11: e['to']})
    elif k in ('CIRCLE', 'ARC'):
        g.update({10: e['centre'], 40: e['radius']})
        if k == 'ARC': g.update({50: r(e['start']), 51: r(e['end'])})
    elif k in ('SOLID', '3DFACE'):
        g.update({10 + i: p for i, p in enumerate(e['corners'])})
        if k == '3DFACE': g[70] = e['hidden_edges']
    elif k in ('TEXT', 'ATTDEF', 'ATTRIB'):
        g.update({10: e['at'], 40: e['height'], 1: e['text'], 7: e['style'], 50: r(e['angle']), 41: e['width_factor'], 51: r(e['slant']),
                  71: e['mirrored'], 72: e['horizontal'], (73 if k == 'TEXT' else 74): e['vertical']})
        if e['horizontal'] or e['vertical']: g[11] = e['align_at']
        if k != 'TEXT': g.update({2: e['tag'], 70: e['attribute_flags']})
        if k == 'ATTDEF': g[3] = e['prompt']
    elif k == 'POLYLINE':
        g.update({70: e['polyline_flags'], 40: e['start_width'], 41: e['end_width']})
        g.update({71 + i: v for i, v in enumerate(e['mesh'])})
    elif k == 'VERTEX':
        g.update({10: e['at'], 40: e.get('start_width', 0), 41: e.get('end_width', 0), 42: e.get('bulge', 0), 70: e.get('vertex_flags', 0),
                  50: r(e.get('tangent', 0))})
        g.update({71 + i: v for i, v in enumerate(e.get('face', []))})
    elif k == 'INSERT':
        g.update({10: e['at'], 2: e['part'], 50: r(e['angle'])}); g.update({41 + i: v for i, v in enumerate(e['scale'])})
    elif k == 'DIMENSION':
        g.update({2: e['part'], 3: e['style'], 1: e['text'], 70: e['dimension_type'], 10: e['line_at'], 11: e['text_at'], 12: e['insert_at'],
                  13: e['first'], 14: e['second'], 15: e['p15'], 16: e['p16'], 40: e['leader'], 50: r(e['angle']), 51: r(e['horizontal_angle']),
                  52: r(e['oblique']), 53: r(e['text_angle'])})
    elif k == 'VIEWPORT':
        g.update({10: e['centre'], 40: e['width'], 41: e['height'], 68: e['status'], 69: e['id']})
    return g


def flatten(entities):
    for e in entities:
        yield e
        for v in e.get('vertices', []):
            yield dict(v, type='VERTEX')
        for a in e.get('attributes', []):
            yield dict(a, type='ATTRIB')


def same(a, b):
    if isinstance(b, (tuple, list)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(b, str):
        return a == b
    return abs(float(a) - float(b)) <= 2e-6 + 1e-12 * abs(float(b))


def main(root):
    drawings = entities = values = bad = 0
    for name in sorted(os.listdir(root + '/listings')):
        stem = name[:-4]
        for path in (root + '/' + stem + '.flx', root + '/' + stem + '-flx21.flx'):
            if not os.path.exists(path):
                print(stem, 'no', path); continue
            d = read_flx.read(path)
            drawings += 1
            lines = [l for l in open(root + '/listings/' + name, encoding='cp1252') if re.match(r'ENTITY|  IN BLOCK', l)]
            lines = [parse(l) for l in lines if not re.search(r'\(0 \. (SEQEND|ENDBLK)\)', l)]
            mine = [e for p in d['parts'] for e in flatten(p['entities'])] + list(flatten(d['entities']))
            if len(lines) != len(mine):
                print(path, 'listing has', len(lines), 'reader has', len(mine)); bad += 1
            for want, e in zip(lines, mine):
                entities += 1
                for code, value in expected(e, d).items():
                    values += 1
                    if code not in want or not same(want[code], value):
                        print(os.path.basename(path), e['type'], code, 'listing', want.get(code), 'reader', value); bad += 1
    print(drawings, 'drawings', entities, 'entities', values, 'values', bad, 'differences')


main(sys.argv[1])
