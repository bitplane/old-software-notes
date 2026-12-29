#!/usr/bin/env python3
"""readproj.py NAME.ipf : list the meshes of an Inquire Design 2 project (.NAME/Graphics/*.iv, binary Inventor 2.1)."""
import sys, os, struct, glob, re
def mfield(d, name):
    key = struct.pack('>I', len(name)) + name.encode() + b'\0' * (-len(name) % 4)
    for m in re.finditer(re.escape(key), d):
        p = m.end(); yield p + 4, struct.unpack_from('>I', d, p)[0]
def read(path):
    d = open(path, 'rb').read()
    pts = [struct.unpack_from('>3f', d, p + 12 * i) for p, n in mfield(d, 'point') for i in range(n)]
    faces = sum(struct.unpack_from('>%di' % n, d, p).count(-1) for p, n in mfield(d, 'coordIndex'))
    col = [tuple(round(c, 3) for c in struct.unpack_from('>3f', d, p)) for p, n in mfield(d, 'diffuseColor')]
    names = [d[p:p + n].decode('latin-1') for p, n in mfield(d, 'DEF') if not d[p:p + n].startswith(b'Inq')]
    return names, pts, faces, col
def lines(path):
    """feature lines: (name, point indices) - InqFeatureLineSep: Label.label, then IndexedLineSet.coordIndex"""
    d = open(path, 'rb').read()
    names = [d[p:p + n].decode('latin-1') for p, n in mfield(d, 'label')]
    sets = []
    for m in re.finditer(b'IndexedLineSet', d):
        for p, n in mfield(d[m.start():], 'coordIndex'):
            sets.append(list(struct.unpack_from('>%di' % n, d, m.start() + p))); break
    return list(zip(names, sets))
folder, base = os.path.split(os.path.abspath(sys.argv[1]))
for f in sorted(glob.glob(os.path.join(glob.escape(folder), '.' + glob.escape(base[:-4]), 'Graphics', '*.iv'))):
    names, pts, faces, col = read(f)
    box = [(round(min(c), 3), round(max(c), 3)) for c in zip(*pts)]
    print(os.path.basename(f), names, len(pts), 'points', faces, 'faces', 'x y z', box, 'diffuse', col)
    for name, idx in lines(f):
        print('  feature line', repr(name), 'points', idx)
