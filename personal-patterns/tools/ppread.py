#!/usr/bin/env python3
"""Read Personal Patterns 4 measurement files (.mes, .std) and settings (pp4.cfg).

usage: python3 -I ppread.py FILE...
"""
import sys

MAGIC = 'Personal Patterns Adult - Measurements'


def read_measurements(data):
    """Return [(label, inches), ...] in file order. Repeated labels are kept."""
    lines = data.decode('cp1252').split('\r\n')
    if lines[0] != MAGIC:
        raise ValueError('not a Personal Patterns adult measurements file')
    pairs = []
    i = 1
    while i < len(lines) and lines[i] != 'END':
        pairs.append((lines[i], float(lines[i + 1])))
        i += 2
    if i >= len(lines):
        raise ValueError('no END line')
    return pairs


def read_cfg(data):
    """pp4.cfg: seam allowance x 1000, unit (1 inches, 2 metric), viewing scale - 4."""
    seam, unit, scale = (int(x) for x in data.decode('ascii').split())
    return {'seam_allowance': seam / 1000,
            'unit': {1: 'inches', 2: 'metric'}.get(unit, unit),
            'viewing_scale_percent': scale + 4}


def main():
    for path in sys.argv[1:]:
        with open(path, 'rb') as f:
            data = f.read()
        print(path)
        if data.startswith(MAGIC.encode()):
            for label, value in read_measurements(data):
                print(f'  {label:36} {value:10.6f}')
        else:
            for key, value in read_cfg(data).items():
                print(f'  {key:36} {value}')


if __name__ == '__main__':
    main()
