#!/usr/bin/env python3
"""Check the film's native cut solids and the two MINOS exports."""
import argparse
import importlib
import math
from pathlib import Path
import re
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('drawings', type=Path)
parser.add_argument('reader', type=Path, help='Directory containing the workshop minos.py and compare.py')
args = parser.parse_args()
sys.dont_write_bytecode = True
sys.path.insert(0, str(args.reader.resolve()))
minos = importlib.import_module('minos')
compare = importlib.import_module('compare')


def cut_vertices(name):
    drawing = minos.File(args.drawings / name)
    assert not drawing.complaints, drawing.complaints
    cuts = [element for cell in drawing.cells for element in cell.tops() if element.kind == 0x3c]
    assert len(cuts) == 2
    faces = [minos.faces(cut) for cut in cuts]
    assert all(len(solid) == 72 for solid in faces)
    assert [cut.colour for cut in cuts] == ([None, None] if 'fitted' in name else [10, None])
    vertices = [{tuple(point) for face in solid for ring in face for point in ring} for solid in faces]
    assert [len(solid) for solid in vertices] == [140, 140]
    return vertices


def check_bores(solid, y_planes):
    for z in (-90, -10):
        for y in y_planes:
            ring = [p for p in solid if abs(p[1] - y) < .001 and abs(math.hypot(p[0] - 50, p[2] - z) - 6) < .002]
            assert len(ring) == 32, (y, z, len(ring))


fitted, apart = (cut_vertices(f'post-foot-{state}.ids') for state in ('fitted', 'apart'))
check_bores(fitted[0], (50, 100))
check_bores(fitted[1], (0, 50))
check_bores(apart[0], (50, 100))
check_bores(apart[1], (250, 300))
assert compare.same(compare.close(fitted[0]), compare.close(apart[0]))
assert compare.same(compare.close((x, y + 250, z) for x, y, z in fitted[1]), compare.close(apart[1]))
print('IDS: two 72-face cut solids per drawing. Each bore has two 32-vertex rims. The upper timber alone moved +250 mm in Y.')

kinds, lines, _ = compare.iges(args.drawings / 'post-foot-apart.igs')
assert kinds[110] == 840
assert compare.same(compare.close(apart[0] | apart[1]), compare.close(p for edge in lines for p in edge))
print('IGES: all 280 solid vertices match. The 840 line entities bound the exported faces.')

vrml = (args.drawings / 'post-foot-apart.wrl').read_text()
points = re.findall(r'point\s*\[([^\]]+)\]', vrml)
indices = re.findall(r'coordIndex\s*\[([^\]]+)\]', vrml)
assert len(points) == len(indices) == 2
for expected, mesh, faces in zip(apart, points, indices):
    xyz = [tuple(map(float, p.split())) for p in mesh.split(',') if p.strip()]
    rings = [re.findall(r'\d+', face) for face in faces.split('-1') if re.search(r'\d', face)]
    assert len(rings) == 284 and all(len(ring) == 3 for ring in rings)
    assert all(int(i) < len(xyz) for ring in rings for i in ring)
    assert compare.same(compare.close(expected), compare.close(xyz))
print('VRML: both 140-vertex, 284-triangle bodies match the exploded native model within 0.0015 mm.')
