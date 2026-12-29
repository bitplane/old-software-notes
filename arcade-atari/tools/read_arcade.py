#!/usr/bin/env python3
"""Read ARCADE 1.2 (Atari ST) layer files (.BID) and drawing files (.ZNG). Usage: read_arcade.py FILE..."""
import struct
import sys

TYPES = {1: "polyline", 2: "rectangle", 3: "arc/ellipse", 4: "polygon", 5: "text"}


def layer(data):
    if data[6:14] != b"ACB 2.0\0":
        raise ValueError("no 'ACB 2.0' signature")
    words = struct.unpack(">I", data[:4])[0]
    if words * 2 != len(data):
        print(f"  warning: header says {words * 2} bytes, file has {len(data)}")
    pos = 24
    while pos + 2 <= len(data):
        n = struct.unpack(">H", data[pos:pos + 2])[0]
        if n < 7 or pos + 2 * n > len(data):
            if any(data[pos:]):
                print(f"  stopped at offset {pos}")
            return
        rec = data[pos:pos + 2 * n]
        w = struct.unpack(f">{n}h", rec)
        assert struct.unpack(">H", rec[-2:])[0] == n, f"record at {pos}: end size differs"
        box, kind = w[1:5], w[5]
        out = f"  {TYPES.get(kind, 'type %d' % kind)} box={box}"
        if kind == 5:  # text: words 6.., string from byte 40
            text = rec[38:-2].split(b"\0")[0].decode("cp437")
            out += f" at=({w[7]},{w[8]}) height={w[11]} text={text!r}"
        else:
            out += f" pattern={w[7]} linestyle={w[8]} width={w[9]} other={w[6:7] + w[10:15]}"
            geo = w[15:-1]
            if kind == 3 and len(geo) == 6:
                out += f" centre={geo[:2]} radii={geo[2:4]} from={geo[4] / 10} to={geo[5] / 10} deg"
            elif kind == 2:
                out += f" corners={geo}"
            else:
                out += " points=" + str([tuple(geo[i:i + 2]) for i in range(0, len(geo), 2)])
        print(out)
        pos += 2 * n


def drawing(data):
    """Ten 80-byte entries: folder (60 bytes), file name (20 bytes)."""
    for i in range(len(data) // 80):
        e = data[80 * i:80 * i + 80]
        folder = e[:60].split(b"\0")[0].decode("cp437")
        name = e[60:].split(b"\0")[0].decode("cp437")
        print(f"  entry {i + 1}: {folder!r} {name!r}")


for path in sys.argv[1:]:
    with open(path, "rb") as f:
        data = f.read()
    print(path)
    drawing(data) if path.upper().endswith(".ZNG") else layer(data)
