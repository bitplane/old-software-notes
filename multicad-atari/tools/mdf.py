#!/usr/bin/env python3
"""Read a MultiCAD (Atari ST) .MDF drawing:  python3 -I mdf.py FILE.MDF ...   See ../format.md."""
import struct, sys

NAMES = {0: "line", 1: "circle", 2: "arc", 3: "bitmap text", 4: "rectangle",
         5: "polygon", 6: "ellipse", 8: "polyline", 9: "vector text"}

def f(d, o, n):
    return [round(v, 4) for v in struct.unpack_from(">%df" % n, d, o)]

def text(d, o):
    e = d.index(b"\0", o)
    s = d[o:e].decode("latin1")
    e += 1
    return s, e + (e & 1)              # records start on even offsets

def read(d):
    if not d.startswith(b"MULTICAD"):
        raise ValueError("not an MDF file")
    units, w, h, sa, sb, ipu, _ = struct.unpack_from(">HffIIfH", d, 40)
    head = dict(version=d[24:27].decode(), inf=d[28:40].split(b"\0")[0].decode("latin1"),
                units=units, page_mm=(w, h), scale=(sa, sb), inches_per_unit=round(ipu, 6))
    o, items = 64, []
    while o + 2 <= len(d):
        level, kind = d[o] + 1, d[o + 1]
        p = o + 2
        r = dict(level=level, kind=NAMES.get(kind, kind))
        if kind in (0, 4, 6):          # x y + (x y | width height | radii)
            r.update(values=f(d, p, 4), attr=d[p+16:p+22].hex()); o = p + 22
        elif kind == 1:
            r.update(values=f(d, p, 3), attr=d[p+12:p+18].hex()); o = p + 18
        elif kind == 2:                # x y r start end
            r.update(values=f(d, p, 5), attr=d[p+20:p+26].hex()); o = p + 26
        elif kind == 5:                # 4 attribute bytes, 1 byte, count, points
            n = d[p+5]
            r.update(points=[f(d, p+6+8*i, 2) for i in range(n)], attr=d[p:p+4].hex()); o = p + 6 + 8*n
        elif kind == 8:                # 6 attribute bytes, 1 byte, count, points
            n = d[p+7]
            r.update(points=[f(d, p+8+8*i, 2) for i in range(n)], attr=d[p:p+6].hex()); o = p + 8 + 8*n
        elif kind == 3:
            s, o = text(d, p + 14)
            r.update(values=f(d, p, 2), attr=d[p+8:p+14].hex(), text=s)
        elif kind == 9:                # x y angle size
            s, o = text(d, p + 24)
            r.update(values=f(d, p, 4), attr=d[p+16:p+24].hex(), text=s)
        else:
            r.update(note="unknown record type, stopped", offset=o); items.append(r); break
        items.append(r)
    return head, items

if __name__ == "__main__":
    for path in sys.argv[1:]:
        head, items = read(open(path, "rb").read())
        print(path.rsplit("/", 1)[-1], head, "records:", len(items))
        for r in items[:4]:
            print("   ", r)
