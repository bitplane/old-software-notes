#!/usr/bin/env python3
"""Small reader for the ASCII DXF files that A9CAD 2.2.1 writes (AC1015).
read(path) -> dict: header {var: [values]}, layers / styles / dimstyles {name: {code: value}},
blocks {name: [entity]}, entities [entity]. An entity is a dict: type, pairs [(code, value)],
and "a9" (A9CAD's own extra data, application VDEXTRAPARAM) if it has it.
Run with file names to print a summary."""
import sys
FILL = ['None', 'Solid', 'Hatch BDiagonal', 'Hatch Cross', 'Hatch DiagCross', 'Hatch FDiagonal',
        'Hatch Horizontal', 'Hatch Vertical']

def pairs_of(path):
    data = open(path, 'rb').read()
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        text = data.decode('cp1252', 'replace')
    lines = text.split('\n')
    return [(int(lines[i].strip()), lines[i + 1].rstrip('\r')) for i in range(0, len(lines) - 1, 2)
            if lines[i].strip().lstrip('-').isdigit()]

def a9data(pairs):
    for i, (c, v) in enumerate(pairs):
        if c == 1001 and v == 'VDEXTRAPARAM':
            x = pairs[i + 1:i + 9]
            if len(x) == 8 and [p[0] for p in x] == [1071, 1071, 1071, 1040, 1000, 1000, 1040, 1040]:
                return dict(fill_mode=int(x[0][1]), fill_color=int(x[1][1]), fill_bk_color=int(x[2][1]),
                            unknown=float(x[3][1]), pen_width=float(x[6][1]), unknown2=float(x[7][1]))

def read(path):
    p = pairs_of(path)
    out = dict(header={}, layers={}, styles={}, dimstyles={}, blocks={}, entities=[])
    section = var = block = None
    groups, cur = [], None
    for c, v in p:
        if c == 0:
            cur = [(c, v)]
            groups.append(cur)
        elif cur is not None:
            cur.append((c, v))
    for g in groups:
        kind, d = g[0][1], g[1:]
        first = {}
        for c, v in d:
            first.setdefault(c, v)
        if kind == 'SECTION':
            section = first.get(2)
            if section == 'HEADER':
                for c, v in d[1:]:
                    if c == 9:
                        var = v
                        out['header'][var] = []
                    elif var:
                        out['header'][var].append(v.strip())
        elif section == 'TABLES' and kind in ('LAYER', 'STYLE', 'DIMSTYLE'):
            if 2 in first:
                out[kind.lower() + 's'][first[2]] = {c: v.strip() for c, v in first.items()}
        elif section in ('BLOCKS', 'ENTITIES') and kind not in ('ENDSEC', 'EOF'):
            if kind == 'BLOCK':
                block = first.get(2)
                out['blocks'][block] = []
                continue
            if kind == 'ENDBLK':
                block = None
                continue
            e = dict(type=kind, pairs=d)
            x = a9data(d)
            if x:
                e['a9'] = x
            (out['blocks'][block] if section == 'BLOCKS' else out['entities']).append(e)
    return out

def get(e, code, default=None):
    for c, v in e['pairs']:
        if c == code:
            return v.strip() if code != 1 else v
    return default

def describe(e):
    keep = [(c, v.strip()) for c, v in e['pairs'] if c < 1000 and c not in (5, 100, 102, 330, 360, 30, 31, 210, 220, 230)]
    s = e['type'] + ' ' + ' '.join('%d=%s' % (c, v[:30]) for c, v in keep)
    if 'a9' in e:
        a = e['a9']
        s += ' [A9CAD: fill=%s colour=%d back=%d pen=%g]' % (
            FILL[a['fill_mode']] if a['fill_mode'] < len(FILL) else a['fill_mode'],
            a['fill_color'], a['fill_bk_color'], a['pen_width'])
    return s

if __name__ == '__main__':
    for f in sys.argv[1:]:
        r = read(f)
        print(f, r['header'].get('$ACADVER', ['?'])[0], len(r['entities']), 'entities; layers', ', '.join(r['layers']))
        for e in r['entities'][:12]:
            print('  ' + describe(e)[:300])
        if len(r['entities']) > 12:
            print('  ... %d more' % (len(r['entities']) - 12))
        for n, es in r['blocks'].items():
            if n.startswith('VDRAWCLIP'):
                print('  block %s: %s' % (n, '; '.join(describe(e)[:120] for e in es)))
