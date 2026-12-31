#!/usr/bin/env python3
"""Small reader for 3D Landscape 1.0 (.lnd) drawings.  lnd.py FILE... prints a summary.
read(path) -> {'version', 'view', 'site', 'terrain', 'objects': [{'index','type', KEY: text...}]}"""
import re, sys
def read(path):
    lines = open(path, 'rb').read().decode('cp1252').splitlines()
    if not lines or lines[0] != 'Landscape 1.0': raise ValueError('not a 3D Landscape 1.0 file')
    blocks, objects, stack, head = [], [], [], None
    for line in lines[1:]:
        t = line.strip()
        m = re.match(r'\s*(\d+)\t(.*)$', line) if ':' not in t else None
        if t == '<':
            if head:                                   # a new object, maybe attached to another
                o = {'index': head[0], 'type': head[1], 'attached': []}; head = None
                (stack[-1]['attached'] if stack else objects).append(o)
            elif stack: o = stack[-1]                  # inner block: same object
            else: o = {}; blocks.append(o)             # one of the three header blocks
            stack.append(o)
        elif t == '>': stack.pop()
        elif m: head = int(m[1]), m[2]
        elif ':' in t:
            k, v = t.split(':', 1); stack[-1][k] = v.strip()
    view, site, terrain = blocks[:3]
    return {'version': lines[0], 'view': view, 'site': site, 'terrain': terrain, 'objects': objects}
def heights(d):
    """ground heights in feet, column by column (x, then y from the bottom); [] if flat"""
    t = d['terrain']
    return [] if t.get('FLAT') == '1' else [float(v) for v in t['HEIGHT'].strip('<> \t').split()]
def nums(v): return [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', v)]
if __name__ == '__main__':
    for p in sys.argv[1:]:
        d = read(p); h = heights(d)
        print(p, 'plot', d['site']['BOUNDS'], 'grid', d['view']['GRIDSPACING'], 'shown' if d['view']['GRIDON'] == '1' else 'hidden',
              'flat' if not h else 'terrain %d heights %g..%g ft' % (len(h), min(h), max(h)),
              'lat', d['site'].get('LATITUDE'), 'mask', d['view'].get('PAINTMASK'))
        def show(o, pad):
            flags = ('Existing ' if o.get('EXISTING') == '1' else '') + ('Locked ' if o.get('MOVEABLE') == '0' else '')
            x = flags + ' '.join(k + '=' + o[k] for k in ('HEIGHT', 'PLANTINDEX', 'AGE', 'STRING', 'RADIUS', 'STARTSWEEP', 'TYPE', 'SIDE', 'LOCATION', 'NOTES') if o.get(k))
            print(pad + '%d %-20s pos %s size %s %s' % (o['index'], o['type'], ' x '.join('%.1f' % v for v in nums(o['POSITION'])),
                  ' x '.join('%g' % round(v, 1) for v in nums(o.get('SIZE', ''))), x))
            for c in o['attached']: show(c, pad + '    ')
        for o in d['objects']: show(o, '  ')
