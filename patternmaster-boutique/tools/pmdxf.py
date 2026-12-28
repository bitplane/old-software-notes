#!/usr/bin/env python3
"""Reader for the DXF "design sheet" that PatternMaster Boutique writes (DesignFile.dxf).

    pmdxf.py FILE.dxf              settings, blocks and entity counts
    pmdxf.py FILE.dxf --svg OUT    draw it
    pmdxf.py A.dxf B.dxf --diff    what differs (settings, blocks)

See ../format.md. Needs only the standard library.
"""
import sys, math, collections


def pairs(path):
    lines = open(path, 'rb').read().decode('cp1252').split('\n')
    lines = [l.rstrip('\r') for l in lines]
    return [(int(lines[i]), lines[i + 1]) for i in range(0, len(lines) - 1, 2)]


def records(path):
    out = []
    for code, value in pairs(path):
        if code == 0:
            out.append((value.strip(), []))
        elif out:
            out[-1][1].append((code, value))
    return out


class Sheet:
    def __init__(self, path):
        self.header, self.layers, self.blocks, self.entities = {}, [], {}, []
        section, block, poly, var = None, None, None, None
        for kind, data in records(path):
            d = dict(data)
            if kind == 'SECTION':
                section = data[0][1]
                if section == 'HEADER':
                    for code, value in data[1:]:
                        if code == 9:
                            var = value
                            self.header[var] = []
                        elif var:
                            self.header[var].append((code, value.strip()))
                continue
            if section == 'TABLES' and kind == 'LAYER':
                self.layers.append((d[2], int(d[62])))
                continue
            if section not in ('BLOCKS', 'ENTITIES') or kind in ('ENDSEC', 'EOF'):
                continue
            if kind == 'BLOCK':
                block = self.blocks.setdefault(d[2], {'name': d.get(3, d[2]), 'entities': []})
                continue
            if kind == 'ENDBLK':
                block = None
                continue
            if kind == 'VERTEX':
                poly['points'].append((float(d[10]), float(d[20])))
                continue
            if kind == 'SEQEND':
                poly = None
                continue
            e = {'type': kind, 'd': d, 'points': [],
                 'xdata': data[[c for c, _ in data].index(1001):] if 1001 in d else []}
            if kind == 'POLYLINE':
                poly = e
            (block['entities'] if block is not None else self.entities).append(e)

    def texts(self):
        return [e['d'][1] for e in self.entities if e['type'] == 'TEXT']

    def settings(self):
        """The text lines as a dict: "Darts = Side/Waist Darts" -> {"Darts": "Side/Waist Darts"}."""
        out = {}
        for t in self.texts():
            for sep in (' = ', ': '):
                if sep in t:
                    k, v = t.split(sep, 1)
                    out[k.strip()] = v.strip()
                    break
        return out

    def segments(self):
        """All geometry as polylines in drawing units, block inserts applied."""
        out = []

        def walk(entities, at):
            for e in entities:
                d = e['d']
                f = lambda k, z=0.0: float(d.get(k, z))
                if e['type'] == 'LINE':
                    out.append([at(f(10), f(20)), at(f(11), f(21))])
                elif e['type'] == 'POLYLINE':
                    pts = e['points'] + (e['points'][:1] if int(f(70)) & 1 else [])
                    out.append([at(*p) for p in pts])
                elif e['type'] in ('ARC', 'CIRCLE'):
                    a0, a1 = (0.0, 360.0) if e['type'] == 'CIRCLE' else (f(50), f(51))
                    if a1 <= a0:
                        a1 += 360
                    out.append([at(f(10) + f(40) * math.cos(math.radians(a0 + (a1 - a0) * i / 48)),
                                   f(20) + f(40) * math.sin(math.radians(a0 + (a1 - a0) * i / 48)))
                                for i in range(49)])
                elif e['type'] == 'INSERT':
                    x0, y0, sx, sy = f(10), f(20), f(41, 1), f(42, 1)
                    r = math.radians(f(50))

                    def inner(x, y, x0=x0, y0=y0, sx=sx, sy=sy, r=r, at=at):
                        x, y = x * sx, y * sy
                        return at(x0 + x * math.cos(r) - y * math.sin(r),
                                  y0 + x * math.sin(r) + y * math.cos(r))
                    walk(self.blocks[d[2]]['entities'], inner)
        walk(self.entities, lambda x, y: (x, y))
        return out

    def svg(self, path, px=200):
        segs = self.segments()
        texts = [(float(e['d'][10]), float(e['d'][20]), float(e['d'][40]), e['d'][1])
                 for e in self.entities if e['type'] == 'TEXT']
        xs = [p[0] for s in segs for p in s] + [t[0] for t in texts] + [t[0] + .6 * t[2] * len(t[3]) for t in texts]
        ys = [p[1] for s in segs for p in s] + [t[1] for t in texts] + [t[1] + t[2] for t in texts]
        x0, x1, y0, y1 = min(xs) - .2, max(xs) + .2, min(ys) - .2, max(ys) + .2
        P = lambda x, y: ((x - x0) * px, (y1 - y) * px)
        esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
        with open(path, 'w', encoding='utf-8') as o:
            o.write('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d">'
                    '<rect width="100%%" height="100%%" fill="white"/>\n' % ((x1 - x0) * px, (y1 - y0) * px))
            for s in segs:
                o.write('<polyline fill="none" stroke="black" stroke-width="1.5" points="%s"/>\n'
                        % ' '.join('%.1f,%.1f' % P(*p) for p in s))
            for x, y, h, t in texts:
                o.write('<text x="%.1f" y="%.1f" font-family="sans-serif" font-size="%.1f">%s</text>\n'
                        % (P(x, y) + (h * px, esc(t))))
            o.write('</svg>\n')


def block_key(b):
    """Geometry of a block without handles, for comparing two files."""
    return sorted((e['type'], tuple(sorted((k, v.strip()) for k, v in e['d'].items() if 10 <= k <= 62 and k != 62)),
                   tuple(e['points'])) for e in b['entities'])


def main(argv):
    if '--diff' in argv:
        a, b = Sheet(argv[0]), Sheet(argv[1])
        sa, sb = a.settings(), b.settings()
        for k in list(sa) + [k for k in sb if k not in sa]:
            if sa.get(k) != sb.get(k):
                print('setting %s: %s -> %s' % (k, sa.get(k), sb.get(k)))
        for n in sorted(set(a.blocks) | set(b.blocks)):
            if n not in b.blocks:
                print('block %s: only in first' % n)
            elif n not in a.blocks:
                print('block %s: only in second' % n)
            elif block_key(a.blocks[n]) != block_key(b.blocks[n]):
                print('block %s: geometry differs' % n)
        return
    s = Sheet(argv[0])
    if '--svg' in argv:
        s.svg(argv[argv.index('--svg') + 1])
    print('version', s.header['$ACADVER'][0][1])
    print('layers', s.layers)
    for name, b in s.blocks.items():
        print('block %-10s "%s" %s' % (name, b['name'], dict(collections.Counter(e['type'] for e in b['entities']))))
    print('entities', dict(collections.Counter(e['type'] for e in s.entities)))
    for t in s.texts():
        print('  ', t)


if __name__ == '__main__':
    main(sys.argv[1:])
