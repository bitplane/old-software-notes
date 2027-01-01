#!/usr/bin/python3 -I
"""Reader for AGeo-CAD 0.78b files.  taq.py FILE.Taq   or   taq.py FILE.bin COLS ROWS  (exported binary array)"""
import struct, sys

# header line number (from 0) -> name. Lines 4, 5, 12, 16, 23 are not identified.
LINES = (("flag", 1), ("image", 2), ("scale", 3), ("place", 6), ("survey_by", 7), ("comment", 8), ("units", 9),
         ("show", 10), ("max_points", 11), ("points", 13), ("rows", 14), ("cols", 15), ("max_height", 17),
         ("min_height", 18), ("begin_x", 19), ("dist_x", 20), ("begin_y", 21), ("dist_y", 22))
TEXT = {"image", "scale", "place", "survey_by", "comment"}

def _text(b):
    return b.split(b"\0")[0].decode("latin-1")

def read_log(d, o):
    """A drill hole's log at offset o: 58 bytes, then 126 bytes for each sample. Returns (log, next offset)."""
    h = d[o:o + 58]
    # ground height (Cota): signed whole part at 0, thousandths at 4
    log = {"ground": struct.unpack(">h", h[:2])[0] + struct.unpack(">H", h[4:6])[0] / 1000,
           "name": _text(h[26:58]).rstrip(), "samples": []}
    o += 58
    more = h[10:14] != bytes(4)                 # address of the first sample, 0 if there is none
    while more and o + 126 <= len(d):
        s = d[o:o + 126]
        log["samples"].append({"depth_cm": struct.unpack(">H", s[:2])[0], "description": _text(s[2:63]).rstrip()})
        more = s[122:126] != bytes(4)           # address of the next sample
        o += 126
    return log, o

def read_taq(path):
    """Returns (header dict, list of (x, y, z)). info["extra"] lists what is not a plain point."""
    d = open(path, "rb").read()
    head = d.split(b"\n", 24)
    if len(head) < 25:
        raise ValueError("not a .Taq: fewer than 24 header lines")
    body = head[24]
    head = [h.decode("latin-1") for h in head[:24]]
    info = {"version": head[0].strip()}
    for key, i in LINES:
        info[key] = head[i] if key in TEXT else int(head[i])
    pts, extra, o = [], [], 0
    for n in range(info["points"]):             # a file with 0 records still carries 44 bytes: ignore them
        if o + 44 > len(body):
            raise ValueError("file ends inside record %d" % n)
        r = body[o:o + 44]
        xyz = tuple(v / 65536 for v in struct.unpack(">3i", r[2:14]))   # relative to Begin X / Begin Y
        o += 44                                 # bytes 36..43 are memory addresses
        if r[0] == 0:                           # marker: 16 bytes of name and 18 zero bytes follow
            extra.append((n, "marker", _text(body[o:o + 16])))
            o += 34
        elif r[24:28] != bytes(4):              # drill hole: its log follows
            log, o = read_log(body, o)
            extra.append((n, "drill hole", log))
        pts.append(xyz)
    info["extra"] = extra
    info["unread"] = len(body) - o if info["points"] else 0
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
