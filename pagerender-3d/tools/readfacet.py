#!/usr/bin/python3 -I
# readfacet.py FILE... : read PageRender3D facet, setup and script files; print what is in each.
import sys, math, re
def cart(cs, a, b, c):
    r = math.radians
    if cs == 'cyl':   return (a*math.cos(r(b)), a*math.sin(r(b)), c)
    if cs == 'spher': return (a*math.sin(r(b))*math.cos(r(c)), a*math.sin(r(b))*math.sin(r(c)), a*math.cos(r(b)))
    return (a, b, c)          # cart; tetra is left as written
def read(path):
    L = open(path, 'rb').read().decode('latin-1').split('\n')
    h = L[0].split()
    if len(h) < 3 or h[0] != 'facet': raise ValueError('not a facet file')
    o = dict(csys=h[1], name=h[2], facets=[])
    o['center'] = tuple(map(float, L[1].split()[1:4]))
    o['axis'] = (float(L[2].split()[2]), float(L[2].split()[4]))
    for n, line in enumerate(L[3:], 4):
        w = line.split()
        if not w or w[0].startswith('^'): continue
        if not re.fullmatch('[0-9a-fA-F]{3}', w[0]) or (len(w)-1) % 3 or not 3 <= (len(w)-1)//3 <= 6:
            raise ValueError(f'bad facet on line {n}')
        v = list(map(float, w[1:]))
        o['facets'].append((w[0].lower(), [cart(o['csys'], *v[i:i+3]) for i in range(0, len(v), 3)]))
    return o
def read_setup(path):
    L = open(path, 'rb').read().decode('latin-1').split('\n')
    if L[0].split()[:1] != ['setup']: raise ValueError('not a setup file')
    labels = ('HiRes', 'Interlace', 'Pixels', 'Ham', 'Dimensions', 'BitPlanes', 'Positions', 'DualScreen', 'DrawMode', 'DistOPP',
              'AutoDraw', 'Dither', 'Genlock', 'AutoClear', 'Outlined', 'Stereo', 'Light', 'WorkEnhanced', 'PrinterColumns',
              'Wattage', 'FrontFacetsOnly', 'PrinterRows', 'Disk:Drawer', 'Library_Disk:Drawer', 'ViewPoint', 'Colors:',
              'ObservPoint', 'BackGround', 'LightSource', 'Detail', 'GordOrigin', 'Register_0', 'CSysOrigin', 'Axis', 'Icons',
              'Centers', 'Setlace', 'ArraySpacing', 'HexArraySpacing')
    o, key = {}, None
    for w in ' '.join(L[1:]).split():
        if w in labels: key = w; o[key] = []
        elif key and w not in ('centimeters', 'x', 'y', 'Page', 'Width', 'Height'): o[key].append(w)
    o.pop('Colors:', None)
    return {k: ' '.join(v) for k, v in o.items()}

def read_script(path):
    L = open(path, 'rb').read().decode('latin-1').split('\n')
    if L[0].split()[:1] != ['script']: raise ValueError('not a script file')
    return [c.strip() for line in L[1:] if line.strip() and not line.startswith('^') for c in line.split(';')]

if __name__ == '__main__':
    for p in sys.argv[1:]:
        kind = open(p, 'rb').read(20).split()[:1]
        if kind == [b'setup']: print(p, 'setup', read_setup(p)); continue
        if kind == [b'script']: print(p, 'script', read_script(p)); continue
        try: o = read(p)
        except (ValueError, IndexError) as e: print(p, 'ERROR', e); continue
        pts = [q for _, f in o['facets'] for q in f]
        box = [(round(min(q[i] for q in pts), 3), round(max(q[i] for q in pts), 3)) for i in range(3)] if pts else []
        print(p, o['csys'], 'facets', len(o['facets']), 'corners', sorted({len(f) for _, f in o['facets']}),
              'colours', sorted({c for c, _ in o['facets']}), 'center', o['center'], 'axis', o['axis'], 'xyz', box)
