#!/usr/bin/env python3
"""Reader for AI-CAD 1.13 files.  usage: aicad_read.py FILE.XYZ | FILE.ATZ"""
import sys

def read_xyz(b):
    lines = b.split(b'\x1a')[0].split(b'\r\n')
    n = int(lines[0])
    pts = []
    for s in lines[1:1 + n]:          # name 12 bytes (Shift-JIS), X %16.7f, Y %16.7f, Z %14.7f
        pts.append((s[:12].decode('cp932', 'replace').rstrip(),
                    float(s[12:28]), float(s[28:44]), float(s[44:58])))
    return pts

def read_atz(b):
    """PE-CAD export: comma lines; first field 0 header, 1 line, 2 circle/arc, 4 text."""
    return [s.split(',') for s in b.decode('cp932', 'replace').splitlines() if s]

if __name__ == '__main__':
    b = open(sys.argv[1], 'rb').read()
    if sys.argv[1].upper().endswith('.ATZ'):
        for r in read_atz(b):
            print({'0': 'header', '1': 'line', '2': 'circle', '4': 'text'}.get(r[0], '?'), r[1:])
    else:
        for i, p in enumerate(read_xyz(b), 1):
            print(i, *p, sep='\t')
