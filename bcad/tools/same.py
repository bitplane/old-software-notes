#!/usr/bin/env python3
"""same.py FILE FILE  -  are two bCAD drawings the same, apart from the order of layers, of points and of the letters in a text?

bCAD turns all of these around each time that a drawing is opened and saved."""
import sys

import bcad


def way(ps):
    return min(tuple(ps), tuple(ps[::-1]))


def plain(o):
    o = dict(o)
    if 'points' in o:
        ps = o['points']
        # the outline of a solid may start at another corner
        o['points'] = min(way(ps[i:] + ps[:i]) for i in range(len(ps))) if o['type'] == 'solid' else way(ps)
    if 'pieces' in o:
        o['pieces'] = sorted(way(q) for q in o['pieces'])
    if 'text' in o:
        o['text'] = bcad.words(o)
        del o['backwards']
    if 'objects' in o:
        o['objects'] = [plain(k) for k in o['objects']]
    return o


def main(a, b):
    d = []
    for p in (a, b):
        with open(p, 'rb') as f:
            d.append({lay['name']: [plain(o) for o in lay['objects']] for lay in bcad.read(f.read())})
    if d[0] == d[1]:
        same = open(a, 'rb').read() == open(b, 'rb').read()
        print('same' if same else 'same, turned around')
        return 0
    if d[0].keys() != d[1].keys():
        print('other layers', *d[0], '/', *d[1])
        return 1
    for k in d[0]:
        x, y = d[0][k], d[1][k]
        if sorted(map(repr, x)) == sorted(map(repr, y)):
            x != y and print('same, objects in another order')
            continue
        for o, q in zip(x, y):
            if o != q:
                print('differs:', bcad.line(o, False)[:120], '/', bcad.line(q, False)[:120])
        len(x) != len(y) and print(len(x), 'objects /', len(y))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:]))
