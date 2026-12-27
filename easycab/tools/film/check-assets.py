#!/usr/bin/env python3
"""Verify the film's EasyCab outputs using the workshop reader and baseline."""
import csv
import importlib.util
from pathlib import Path
import sys

reader_path, root_path, rehearsal_path = (Path(arg) for arg in sys.argv[1:])
spec = importlib.util.spec_from_file_location('easycab_reader', reader_path)
reader = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(reader)

cabinet = reader.read_cabinet((root_path / 'Base/Packer.ecf').read_bytes())
assert tuple(float(cabinet[key]) for key in ('width', 'height', 'depth')) == (35, 35.25, 24)
assert cabinet['section_1_lower'] == dict(shelves=0, drawers=1, doors=1)
project = reader.read_project((root_path / 'Projects/Packing.ecp').read_bytes())
assert project['title'] == 'Packing Counter'
wall, *other_walls = project['walls']
assert (wall['name'], wall['width'], wall['height'], wall['lower_used_width']) == ('Packing Recess', 72, 96, 70)
assert not any(wall['placements'] for wall in other_walls)
placements = wall['placements']
assert len(placements) == 2
for i, cabinet_on_wall in enumerate(placements):
    assert cabinet_on_wall['reference'] == r'Base\Packer.ecf'
    assert cabinet_on_wall['bitmap'] == r'Base\Packer.bmp'
    assert (cabinet_on_wall['x'], cabinet_on_wall['y_from_top']) == (35 * i, 60.75)
    assert (cabinet_on_wall['width'], cabinet_on_wall['height']) == (35, 35.25)
    assert cabinet_on_wall['lower_flag']
with (root_path / 'Xport/Packer.txt').open(newline='') as file:
    rows = list(csv.reader(file))
assert len(rows) == 20
rows_by_number = {row[0]: row for row in rows}
assert rows_by_number['10'] == ['10', '2', '35.25', '23', 'Side(s)', 'Oak ply-3/4']
assert rows_by_number['11'] == ['11', '1', '30.125', '23', 'Divider(s)', 'Oak ply-3/4']

for name in ('Base/Packer.ecf', 'Base/Packer.bmp', 'Projects/Packing.ecp', 'Xport/Packer.txt'):
    same = (root_path / name).read_bytes() == (rehearsal_path / name).read_bytes()
    print(f'{name} matches rehearsal' if same else f'{name} differs from rehearsal')
print('Cabinet, wall, placements and report dimensions verified')
