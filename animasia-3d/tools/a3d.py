#!/usr/bin/env python3
"""Reader for Animasia 3-D project files (ProDOS type $C5, aux $C008).
Usage: python3 -I a3d.py [-v] FILE...
Prints every object with its points, edges, surfaces and attributes; -v prints them all. See ../format.md."""

import re
import struct
import sys

KINDS = {0: "position", 1: "orientation", 2: "size", 3: "body colour", 4: "visible"}


def one(v):
    return round(v / 65536, 4)


def obj(d, o):
    """The object whose name ends at offset o, or None when what follows is not one."""
    if o + 24 > len(d):
        return None
    ns, np, ne, na, a, b = struct.unpack_from("<6I", d, o)
    if a or b or not 0 < np < 65536 or ns > 65536 or ne > 65536 or not 0 < na < 256:
        return None
    o += 24
    points, edges, surfaces, attrs = [], [], [], []
    for _ in range(np):
        flag, x, y, z = struct.unpack_from("<I3i", d, o)
        points.append((one(x), one(y), one(z)))
        o += 16
    for _ in range(ne):
        edges.append(struct.unpack_from("<4I", d, o + 2))
        o += 18
    for _ in range(ns):
        flag, kind, ident, typ, r, g, b, n = struct.unpack_from("<3H4IH", d, o)
        o += 24
        ring = [struct.unpack_from("<2I", d, o + 8 * i) for i in range(n)]
        o += 8 * n
        surfaces.append({"colour": (one(r), one(g), one(b)), "points": [p for p, _ in ring], "edges": [e for _, e in ring]})
    for _ in range(na):
        flag, kind, ident, state, time, x, y, z = struct.unpack_from("<4HI3i", d, o)
        o += 24
        val = (x, y, z) if kind == 4 else (one(x), one(y), one(z))
        attrs.append({"id": ident, "kind": KINDS.get(kind, kind), "time": one(time), "value": val})
    return {"points": points, "edges": edges, "surfaces": surfaces, "attributes": attrs, "end": o}


def read(path):
    with open(path, "rb") as f:
        d = f.read()
    if d[:8] != b"Anmsa3D\0":
        raise ValueError("not an Animasia 3-D project")
    out, o = [], 0x34
    for m in re.finditer(rb"(?=([\x01-\x40])\x00[ -~])", d):
        n, s = m.group(1)[0], m.start()
        name = d[s + 2 : s + 2 + n]
        if s < o or not re.fullmatch(rb"[ -~]{%d}" % n, name):
            continue
        try:
            x = obj(d, s + 2 + n)
        except struct.error:
            continue
        if x:
            x["name"] = name.decode()
            out.append(x)
            o = x["end"]
    return d, out


if __name__ == "__main__":
    args = sys.argv[1:]
    verbose = args[:1] == ["-v"]
    for path in args[verbose:]:
        d, objects = read(path)
        print("%s: %d bytes" % (path, len(d)))
        for x in objects:
            print("  %-14s %3d points %3d edges %3d surfaces" % (x["name"], len(x["points"]) - 1, len(x["edges"]), len(x["surfaces"])))
            for a in x["attributes"]:
                if a["kind"] in ("position", "orientation", "size", "body colour"):
                    print("      %-12s at %.2f s: %s" % (a["kind"], a["time"], a["value"]))
            if verbose:
                for k in ("points", "edges", "surfaces"):
                    for v in x[k]:
                        print("      ", k[:-1], v)
