#!/usr/bin/python3 -I
"""read4d.py FILE.4d : list the spaces, lights and polygons of a Draw4D-Pro 1.0 drawing (see ../format.md).
Handles several spaces, lights and textured polygons; of paths only the one-path files in ../../testdata."""
import struct, sys

def trailer(d, p, n):
    """a textured polygon has 1 flag byte and n (u, v) float pairs after its points; the first pair is (0, 0)"""
    return (p + 1 + 8 * n <= len(d) and d[p] in (0, 4) and d[p + 1:p + 9] == bytes(8)
            and n > 1 and 0 < struct.unpack_from(">f", d, p + 9)[0] < 65536)

def read(path):
    d = open(path, "rb").read()
    if d[:4] != b"APRO":
        raise ValueError("not a Draw4D-Pro drawing")
    out, o, space = [], d.find(b"NWSP"), 0
    while o >= 0:                                   # one block per space, each starts "NWSP"
        space += 1
        view = struct.unpack_from(">3i", d, o + 12)
        nlight, npoly = struct.unpack_from(">H", d, o + 0x3c)[0], struct.unpack_from(">H", d, o + 0x40)[0]
        off = o + 0x4a
        if nlight + npoly:
            first = struct.unpack_from(">H", d, off)[0]
            if first == 0 or first > 4000:          # one path: 171 bytes of settings, count, points
                p = off + 171
                n = struct.unpack_from(">H", d, p)[0]
                out.append({"space": space, "view": view, "offset": off, "kind": "path", "rgb": None, "flags": d[off - 4],
                            "points": [struct.unpack_from(">3i", d, p + 2 + 12 * j) for j in range(n)]})
                off = p + 2 + 12 * n + 4
        for i in range(nlight + npoly):             # lights come first
            n = struct.unpack_from(">H", d, off)[0]
            ref, r, g, b, trn = d[off + 6:off + 11]
            hrd = d[off + 13]
            pts = [struct.unpack_from(">3i", d, off + 15 + 12 * j) for j in range(n)]
            f = d[off - 4]                          # the record starts 4 bytes before its point count
            q = {"space": space, "view": view, "offset": off, "kind": "light" if i < nlight else "poly",
                 "flags": f, "hidden": not f & 1, "selected": bool(f & 2),
                 "path": struct.unpack_from(">I", d, off + 2)[0], "ref": ref, "rgb": (r, g, b),
                 "trn": trn, "hrd": hrd, "points": pts}
            off += 15 + 12 * n
            if i < nlight:                          # 38 bytes of light data
                x = d[off:off + 38]
                q["light"] = {"start_rgb": tuple(x[8:11]), "end_rgb": tuple(x[11:14]),
                              "strength": struct.unpack_from(">2f", x, 18),
                              "range": struct.unpack_from(">I", x, 32)[0]}
                off += 38
            elif f & 0x40 and trailer(d, off, n):        # flag 0x40: textured
                q["texflags"] = d[off]
                q["uv"] = [struct.unpack_from(">2f", d, off + 1 + 8 * j) for j in range(n)]
                off += 1 + 8 * n
            out.append(q)
            off += 4
        o = d.find(b"NWSP", o + 4)
    return out

def textures(path):
    """the texture table: (slot, drawer, name) for each loaded texture (only the first slot is read)"""
    d = open(path, "rb").read()
    i = d.find(b"Disk2:")
    if i < 8:
        return []
    slot, n = struct.unpack_from(">H", d, i - 6)[0], struct.unpack_from(">I", d, i - 4)[0]
    drawer = d[i:i + n].decode("latin-1")
    m = struct.unpack_from(">H", d, i + n)[0]
    return [(slot, drawer, d[i + n + 2:i + n + 2 + m].decode("latin-1"))]

if __name__ == "__main__":
    for f in sys.argv[1:]:
        p = read(f)
        print(f, sum(q["kind"] == "light" for q in p), "lights,", sum(q["kind"] == "poly" for q in p), "polygons",
              textures(f) or "")
        for i, q in enumerate(p, 1):
            print(" ", i, "space %d view %s" % (q["space"], q["view"]), hex(q["offset"]), q["kind"], "rgb", q["rgb"],
                  "ref/trn/hrd", (q.get("ref"), q.get("trn"), q.get("hrd")), len(q["points"]), "points", "flags %02x" % q.get("flags", 0),
                 q["points"][:4], "..." if len(q["points"]) > 4 else "", q.get("light", ""), q.get("uv", "")[:4])
