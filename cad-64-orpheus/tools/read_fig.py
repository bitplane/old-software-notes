#!/usr/bin/env python3
"""Reader for CAD 64 (Orpheus, C64) files.  usage: read_fig.py FILE.fig|FILE.scr [...]
.fig: prints the table and the corners of each figure.  .scr: writes FILE.scr.pbm (the drawing screen)."""
import struct, sys

def fig(d):
    load = d[0] | d[1] << 8
    m = d[2:]
    assert load == 0x0400 and len(m) == 0x1BFF, "not a CAD 64 figure file"
    t = 0x1F00 - load
    nfig, sides, slices = m[t + 1], m[t + 2], m[t + 3]
    start, end = struct.unpack_from("<2H", m, t + 4)
    out = dict(figures=nfig, sides=sides, slices=slices, start=start, end=end, records=[])
    for a in range(start, end - 9, 10):
        out["records"].append(struct.unpack_from("<5h", m, a - load))
    return out

def scr(d):
    """C64 hi-res bitmap after a 2-byte address: 320x200, 8x8 cells."""
    b = d[2:8002]
    rows = bytearray()
    for y in range(200):
        for c in range(40):
            rows.append(b[(y // 8) * 320 + c * 8 + y % 8])
    return b"P4\n320 200\n" + bytes(rows)

for path in sys.argv[1:]:
    d = open(path, "rb").read()
    if len(d) == 7169:
        f = fig(d)
        print(f"{path}: figures={f['figures']} sides={f['sides']} slices={f['slices']} data ${f['start']:04X}-${f['end']:04X}")
        for i, (x, y, z, sx, sy) in enumerate(f["records"]):
            print(f"  {i:3d}  x={x} y={y} z={z}  screen=({sx},{sy})")
        if not f["slices"]:
            print("  no slices recorded: CAD 64 cannot view this in 3D")
            for i in range(8):
                x, y, z, sx, sy = struct.unpack_from("<5h", d, 2 + i * 10)
                print(f"  raw {i}: x={x} y={y} z={z} screen=({sx},{sy})")
    elif len(d) == 8193:
        open(path + ".pbm", "wb").write(scr(d))
        print(f"{path}: load ${d[0] | d[1] << 8:04X}, bitmap written to {path}.pbm")
    else:
        print(f"{path}: unknown length {len(d)}")
