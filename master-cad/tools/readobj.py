#!/usr/bin/env python3
"""Read a Master CAD 1.00 (Atari ST) .OBJ file.

Usage: python3 -I readobj.py [-p] FILE.OBJ ...       (-p prints every element)

All fields are big-endian signed 32-bit.
  0: npoints   4: nelements
  8: npoints * (x, y, z), 12 bytes each, in 1/2000 of a drawing unit (metre)
  8 + 12*npoints: nelements * (first_point, point_count, kind, shade, object), 20 bytes each
The file is exactly 8 + 12*npoints + 20*nelements bytes."""
import struct
import sys

# The second number after point_count: the shade chosen with Process > Texture.
SHADES = {0: "none set", -9: "white", -2: "shade 2", -3: "shade 3", -4: "shade 4",
          -5: "shade 5", -6: "shade 6", -7: "shade 7", -1: "black", 1: "MASTER SHADE"}


def read(path):
    with open(path, "rb") as f:
        d = f.read()
    if len(d) < 8:
        raise ValueError("shorter than the header")
    np, ne = struct.unpack_from(">2i", d)
    if np < 0 or ne < 0 or len(d) != 8 + np * 12 + ne * 20:
        raise ValueError(f"size {len(d)} does not fit {np} points and {ne} elements")
    pts = [tuple(v / 2000 for v in struct.unpack_from(">3i", d, 8 + 12 * i)) for i in range(np)]
    els = [struct.unpack_from(">5i", d, 8 + 12 * np + 20 * i) for i in range(ne)]
    for first, n, *_ in els:
        if first < 0 or n < 1 or first + n > np:
            raise ValueError("element refers to points outside the list")
    return pts, els


def summary(pts, els):
    """Counts and bounds as plain data."""
    out = {"points": len(pts), "elements": len(els)}
    if pts:
        out["box"] = [(min(c), max(c)) for c in zip(*pts)]
    out["sizes"] = sorted({e[1] for e in els})
    out["kinds"] = sorted({e[2] for e in els})
    out["shades"] = sorted({e[3] for e in els})
    out["objects"] = sorted({e[4] for e in els})
    return out




def read_prf(path):
    """A MasterCAD print file (File > Save Screen): (zoom, [(x1, y1, x2, y2), ...]) in page units.
    Big-endian 32-bit: 1, zoom, then four numbers per segment, ended by -222 -222 -222 -222.
    With the zoom at 100 and the page frame placed by a click at the screen centre (as in
    testdata/fine): page_x = 32750 - 2500 * X, page_y = 25000 - 2500 * Y."""
    with open(path, "rb") as f:
        d = f.read()
    if len(d) < 24 or (len(d) - 8) % 16:
        raise ValueError("not a print file: wrong size")
    one, zoom = struct.unpack_from(">2i", d)
    segs = [struct.unpack_from(">4i", d, o) for o in range(8, len(d), 16)]
    if one != 1 or segs[-1] != (-222,) * 4:
        raise ValueError("not a print file: header or end mark")
    return zoom, segs[:-1]


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "-p"]
    for path in args:
        if path.upper().endswith(".PRF"):
            zoom, segs = read_prf(path)
            print(f"{path.rsplit('/', 1)[-1]}: print file, zoom {zoom}, {len(segs)} segments")
            if "-p" in sys.argv:
                for seg in segs:
                    print(" ", seg)
            continue
        pts, els = read(path)
        s = summary(pts, els)
        box = " ".join(f"{a} {lo:g}..{hi:g}" for a, (lo, hi) in zip("xyz", s.get("box", [])))
        print(f"{path.rsplit('/', 1)[-1]}: {s['points']} points, {s['elements']} elements; {box}; "
              f"points per element {s['sizes']}, kind {s['kinds']}, "
              f"shade {[SHADES.get(v, v) for v in s['shades']]}, objects {s['objects']}")
        if "-p" in sys.argv:
            for first, n, kind, shade, obj in els:
                print(f"  first {first} n {n} kind {kind} shade {shade} object {obj}", pts[first:first + n])
