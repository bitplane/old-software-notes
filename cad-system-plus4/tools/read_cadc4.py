#!/usr/bin/env python3
"""Read object files of CAD System C+4 (Commodore Plus/4): a SEQ file, or every SEQ file in a .d64 image.

    python3 -I read_cadc4.py FILE.seq|DISK.d64 ...

The file is text, one number per CR-terminated line: N, then N times x, y, z, then M, then M edge entries.
An edge entry is a point number (from 1); 0 ends a polyline. BASIC runs a FOR loop once even for 1 TO 0, so
with N = 0 one stray point (x, y, z) follows the count, and with M = 0 one stray entry: both are skipped here.
The program checks no entry: a number may be beyond N, or not whole (BASIC drops the fraction when it draws)."""
import sys


def parse(data):
    """Return (points, edges, polylines). Raises ValueError on a file of another shape."""
    lines = data.split(b'\r')
    if lines and not lines[-1].strip():
        lines.pop()
    values = [float(t.decode('ascii').strip()) for t in lines]
    pos = 0

    def take(count):
        nonlocal pos
        if pos + count > len(values):
            raise ValueError('file ends early')
        pos += count
        return values[pos - count:pos]

    n = int(take(1)[0])
    points = [tuple(take(3)) for _ in range(n)]
    if n == 0:
        take(3)  # the stray point
    m = int(take(1)[0])
    edges = [int(v) if v == int(v) else v for v in take(m)]
    if m == 0:
        take(1)  # the stray entry
    if pos != len(values):
        raise ValueError(f'{len(values) - pos} numbers left over')
    # the program draws from entry j to entry j+1 when neither is 0
    polylines, run = [], []
    for e in edges + [0]:
        if e:
            run.append(int(e))
        else:
            if run:
                polylines.append(run)
            run = []
    return points, edges, polylines


def d64_files(image):
    """Yield (name, data) for every closed SEQ file of a 35-track .d64 image."""
    def offset(track, sector):
        before = sum(21 if t < 18 else 19 if t < 25 else 18 if t < 31 else 17 for t in range(1, track))
        return (before + sector) * 256

    def chain(track, sector):
        seen, out = set(), b''
        while track and (track, sector) not in seen:
            seen.add((track, sector))
            block = image[offset(track, sector):offset(track, sector) + 256]
            track, sector = block[0], block[1]
            out += block[2:] if track else block[2:sector + 1]
        return out

    track, sector, seen = 18, 1, set()
    while track and (track, sector) not in seen:
        seen.add((track, sector))
        block = image[offset(track, sector):offset(track, sector) + 256]
        for i in range(0, 256, 32):
            entry = block[i:i + 32]
            if entry[2] == 0x81:
                name = entry[5:21].rstrip(b'\xa0').decode('latin1').lower()
                yield name, chain(entry[3], entry[4])
        track, sector = block[0], block[1]


if __name__ == '__main__':
    for path in sys.argv[1:]:
        with open(path, 'rb') as f:
            data = f.read()
        files = d64_files(data) if path.lower().endswith('.d64') else [(path, data)]
        for name, content in files:
            try:
                points, edges, polylines = parse(content)
            except ValueError as error:
                print(f'{name}: not an object file ({error})')
                continue
            print(f'{name}: {len(points)} points, {len(edges)} edge entries, {len(polylines)} polylines')
            for i, p in enumerate(points, 1):
                print(f'  point {i}: ' + ', '.join(f'{v:.10g}' for v in p))
            for line in polylines:
                print('  line: ' + '-'.join(map(str, line)))
