#!/usr/bin/python3 -I
"""read4d.py FILE.4d : list the lights and polygons of a simple Draw4D-Pro 1.0 drawing (see ../format.md).
Only tried on drawings with one space, at most one light and no paths, textures or animation."""
import struct, sys

def read(path):
    d = open(path, "rb").read()
    if d[:4] != b"APRO":
        raise ValueError("not a Draw4D-Pro drawing")
    nlight = struct.unpack_from(">H", d, 0x1c3)[0]
    npoly = struct.unpack_from(">H", d, 0x1c7)[0]
    out, off = [], 0x1d1
    first = struct.unpack_from(">H", d, off)[0]
    if first == 0 and nlight + npoly or first > 4000:   # one path: 171 bytes of settings, count, points
        n = struct.unpack_from(">H", d, 0x27c)[0]
        out.append({"offset": 0x27a, "kind": "path", "rgb": None, "ref": None,
                    "points": [struct.unpack_from(">3i", d, 0x27e + 12 * j) for j in range(n)]})
        off = 0x27e + 12 * n + 4
    for i in range(nlight + npoly):          # lights come first
        n = struct.unpack_from(">H", d, off)[0]
        ref, r, g, b, trn, hrd = d[off + 6:off + 12]
        pts = [struct.unpack_from(">3i", d, off + 15 + 12 * j) for j in range(n)]
        q = {"offset": off, "kind": "light" if i < nlight else "poly",
             "rgb": (r, g, b), "ref": ref, "points": pts}
        off += 15 + 12 * n
        if i < nlight:                       # 38 bytes of light data
            x = d[off:off + 38]
            q["light"] = {"start_rgb": tuple(x[8:11]), "end_rgb": tuple(x[11:14]),
                          "strength": struct.unpack_from(">2f", x, 18),
                          "range": struct.unpack_from(">I", x, 32)[0]}
            off += 38
        out.append(q)
        off += 4
    return out

if __name__ == "__main__":
    for f in sys.argv[1:]:
        p = read(f)
        print(f, sum(q["kind"] == "light" for q in p), "lights,", sum(q["kind"] == "poly" for q in p), "polygons")
        for i, q in enumerate(p, 1):
            print(" ", i, hex(q["offset"]), q["kind"], "rgb", q["rgb"], "ref", q["ref"], len(q["points"]), "points",
                  q["points"][:4], "..." if len(q["points"]) > 4 else "", q.get("light", ""))
