#!/usr/bin/env python3
"""Run the reader over testdata/fine and compare with the positions typed when the drawings were made."""
import pathlib, sys
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from read_dynamiccad import read_records

FINE = here.parent.parent / 'testdata' / 'fine'
def got(name, *kinds):
    out = []
    for r in read_records(FINE / f'{name}.drw'):
        if r.get('kind') in kinds and 'pattern' not in r:
            p = [tuple(r['anchor'])]
            if 'end' in r: p.append(tuple(r['end']))
            if 'center' in r: p += [tuple(r['direction']), tuple(r['center'])]
            out.append(tuple(p))
    return out

TYPED = {
    'line-base': [((8, 8), (20, 8))], 'line-reversed': [((20, 8), (8, 8))],
    'line-vertical': [((12, 6), (12, 18))], 'line-diagonal': [((8, 8), (20, 14))],
    'line-dash4': [((8, 8), (20, 8))], 'line-two': [((8, 8), (20, 8)), ((8, 12), (20, 12))],
    'polyline-closed': [((8, 8), (20, 8)), ((20, 8), (20, 16)), ((20, 16), (8, 16)), ((8, 16), (8, 8))],
    'turn-minus90': [((20, 8), (8, 8)),  # the picked line is rewritten from the pivot end
                      ((20, 8), (20, -3))],
    'far-position': [((708, 508), (720, 508)), ((708, 512), (720, 516))],
    'arc-quarter': [((20, 12), (14, 6), (14, 12))], 'arc-half': [((20, 12), (8, 12), (14, 12))],
    'arc-across-0': [((18, 8), (18, 16), (14, 12))], 'arc-circle': [((20, 12), (20, 12), (14, 12))],
    'text-left': [((16, 12),)], 'text-up-center': [((15.5, 14),)],
    'sym-repeat': [((10, 12),), ((16, 12),), ((22, 12),)],
}
bad = 0
for name, want in TYPED.items():
    have = got(name, 'line', 'arc', 'text', 'symbol')
    if have != want:
        bad += 1
        print('DIFFERS', name, have, 'typed', want)
files = sorted(FINE.glob('**/*.drw'))
unknown = [(f.name, r['raw']) for f in files for r in read_records(f) if r['kind'] == 'unknown']
print(len(TYPED), 'compared,', bad, 'differ;', len(files), 'files read,', len(unknown), 'unknown records', unknown[:5])
