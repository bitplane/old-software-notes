#!/usr/bin/env python3
"""Check the filmed layout and its untouched exports using the workshop reader."""
import argparse
from collections import Counter
import importlib.util
import io
from pathlib import Path
import struct
import sys

from PIL import Image


def reader(path):
    spec = importlib.util.spec_from_file_location('xtrkcad_reader', path)
    module = importlib.util.module_from_spec(spec)
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


def footprint(objects):
    return {(tuple(segment[k] for k in ('x', 'y')), tuple(segment[k] for k in ('x2', 'y2')))
            for item in objects if item['tag'] == 'DRAW' for segment in item['segments']}


def check_native(data):
    assert data['version'] == 4 and data['application'] == '1.1.2'
    assert data['scale'] == 'N' and data['room'] == {'width': 96.0, 'height': 48.0}
    assert data['title1'] == 'Creamery runaround' and data['title2'] == 'N scale - 72 x 14 in bench'
    assert data['visibility_mask'] & 3 == 3
    objects = data['objects']
    assert Counter(item['tag'] for item in objects) == {
        'STRAIGHT': 6, 'TURNOUT': 2, 'CURVE': 2, 'DRAW': 11, 'TEXT': 6}
    graph = {}
    free = set()
    for item in objects:
        if item['tag'] in ('DRAW', 'TEXT'):
            assert item['layer'] == 1
            continue
        assert item['layer'] == 0
        graph[item['id']] = {end['neighbor'] for end in item['segments'] if end['tag'] == 'T'}
        free.update((end['x'], end['y']) for end in item['segments'] if end['tag'] == 'E')
    assert free == {(9, 22), (79, 22)}
    visited, pending = set(), {1}
    while pending:
        current = pending.pop()
        visited.add(current)
        pending.update(graph[current] - visited)
    assert visited == set(graph) and sum(map(len, graph.values())) == 20
    assert [(item['x'], item['y'], item['angle'], item['label'])
            for item in objects if item['tag'] == 'TURNOUT'] == [
        (23, 22, 0, 'Peco-55 Medium Left SL-E396F'),
        (65, 22, 180, 'Peco-55 Medium Right SL-E395F')]
    assert [round(item['radius'], 3) for item in objects if item['tag'] == 'CURVE'] == [51.929] * 2
    for a, b, c, d in [(8, 16, 80, 30), (36, 17, 52, 20)]:
        rectangle = {(a, b), (a, d), (c, b), (c, d)}
        assert sum(start in rectangle and end in rectangle for start, end in footprint(objects)) == 4
    assert {frozenset((a, b)) for a, b in footprint(objects)}.issuperset({
        frozenset(((39, 20), (39, 21.5))), frozenset(((39, 21.5), (49, 21.5))),
        frozenset(((49, 21.5), (49, 20)))})
    assert {seg['color'] for item in objects if item['tag'] == 'DRAW'
            for seg in item['segments']} == {4620980}
    assert {item['text']: item['size'] for item in objects if item['tag'] == 'TEXT'} == {
        'CREAMERY': 80, 'ENGINE BYPASS': 80, 'LEFT LEAD': 80, 'RIGHT LEAD': 80,
        '72 x 14 IN BENCH': 80, 'CREAMERY RUNAROUND': 160}
    print('XTC: 27 objects, 10 linked tracks in one circuit with two open lead tips; placement and labels checked')


def check_translation(source, target):
    assert len(source) == len(target)
    offset = tuple(target[0]['segments'][0][axis] - source[0]['segments'][0][axis]
                   for axis in ('x', 'y'))
    target_ids = {new['id']: old['id'] for old, new in zip(source, target)}
    for old, new in zip(source, target):
        assert old['tag'] == new['tag']
        assert len(old['segments']) == len(new['segments'])
        for record, moved in [(old, new), *zip(old['segments'], new['segments'])]:
            assert record.keys() == moved.keys()
            for key, value in record.items():
                if key in ('id', 'layer', 'segments'):
                    continue
                if key in ('x', 'y') and record['tag'] in ('T', 'E', 'DRAW', 'TEXT', 'CURVE', 'TURNOUT'):
                    assert abs(moved[key] - value - offset[key == 'y']) < 0.000003
                elif key == 'neighbor':
                    assert target_ids[moved[key]] == value
                else:
                    assert moved[key] == value, (record['tag'], key, value, moved[key])
    return offset


def bitmap(raw, picture):
    payload = raw.read_bytes()
    expected = struct.unpack_from('<I', payload, 2)[0]
    offset = struct.unpack_from('<I', payload, 10)[0]
    assert payload[:2] == b'BM' and offset == 1078
    pixels = payload[offset:]
    if len(payload) != expected:
        pixels = pixels.replace(b'\r\n', b'\n')
    repaired = payload[:offset] + pixels
    assert len(repaired) == expected
    with Image.open(io.BytesIO(repaired)) as image:
        assert image.size == (1920, 960) and image.mode == 'P'
        image.save(picture)
    print(f'BMP: 1920 × 960, 8-bit indexed; {len(payload) - expected} extra CR bytes in the raw pixel payload')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reader', type=Path)
    parser.add_argument('testdata', type=Path)
    parser.add_argument('imported', type=Path)
    args = parser.parse_args()
    base = args.testdata / 'CREAMERY'
    read = reader(args.reader).read_layout
    native = read(base.with_suffix('.XTC'))
    selection = read(base.with_suffix('.XTI'))
    imported = read(args.imported)
    check_native(native)
    print('XTI translation from layout:', check_translation(native['objects'], selection['objects']))
    print('Imported translation from selection:', check_translation(selection['objects'], imported['objects']))
    assert len({item['layer'] for item in imported['objects']}) == 1
    bitmap(base.with_suffix('.BMP'), args.testdata / 'pictures' / 'CREAMERY-bitmap.png')
    macro = base.with_suffix('.XTR').read_bytes()
    geometry = base.with_suffix('.XTC').read_bytes().partition(b'STRAIGHT 1 ')[1:]
    assert macro.startswith(b'VERSION 4\r\nSCALE N\r\n')
    assert (geometry[0] + geometry[1].removesuffix(b'END\r\n')) in macro
    assert b'MOUSE ' in macro and b'COMMAND ' in macro
    for path in (base.with_suffix(suffix) for suffix in ('.XTC', '.XTI', '.XTR')):
        assert not any(mark in path.read_bytes().lower() for mark in (b'c:\\', b'/home/', b'/data/', b'@'))
    print('XTR: recorded commands and 27-object geometry checked; fixture text contains no paths')


if __name__ == '__main__':
    main()
