#!/usr/bin/python3 -I
"""Reader for AGeo-CAD 0.78b files.  taq.py FILE.Taq   or   taq.py FILE.bin COLS ROWS  (exported binary array)"""
import struct, sys

def read_taq(path):
    d = open(path, "rb").read()
    start = d.find(b"\xff\x00")                     # first point record
    head = d[:start if start >= 0 else len(d)].decode("latin-1").split("\n")
    info = {"version": head[0].strip(), "image": head[2], "place": head[6], "survey_by": head[7], "comment": head[8]}
    for key, i in (("max_points", 11), ("points", 13), ("rows", 14), ("cols", 15), ("max_height", 17), ("dist_x", 20), ("dist_y", 22)):
        info[key] = int(head[i])
    pts, extra = [], []
    o = start
    for n in range(info["points"]):
        if o < 0 or o + 44 > len(d):
            break
        r = d[o:o + 44]
        xyz = tuple(v / 65536 for v in struct.unpack(">3i", r[2:14]))
        o += 44                                     # bytes 36..43 are memory pointers
        if r[0] == 0:                               # marker: 34 bytes of name follow
            extra.append((n, "marker", d[o:o + 34].split(b"\0")[0].decode("latin-1")))
            o += 34
        elif r[24:28] != bytes(4):                  # drill hole: a log follows (read for ONE sample only)
            g = d[o:o + 184]
            extra.append((n, "drill hole", {"name": g[26:60].split(b"\0")[0].decode("latin-1").strip(),
                          "depth_cm": int.from_bytes(g[56:60], "big"),
                          "description": g[60:].split(b"\0")[0].decode("latin-1")}))
            o += 184
        pts.append(xyz)
    info["extra"] = extra                           # (record number, kind, data) for what is not a plain point
    return info, pts

def read_bin(path, cols, rows):
    v = struct.unpack(f">{cols * rows}i", open(path, "rb").read())
    return [list(v[r * cols:(r + 1) * cols]) for r in range(rows)]   # row 0 is y = 0

if __name__ == "__main__":
    if len(sys.argv) == 4:
        for row in read_bin(sys.argv[1], int(sys.argv[2]), int(sys.argv[3])):
            print(*row)
    else:
        info, pts = read_taq(sys.argv[1])
        print(info)
        for n, p in enumerate(pts):
            print(n, *p)
