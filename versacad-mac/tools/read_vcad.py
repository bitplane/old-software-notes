#!/usr/bin/env python3
"""read_vcad.py FILE... : list what is in a VersaCAD Macintosh 2.1 drawing or 2D library (data fork, or a MacBinary wrapper)."""
import math
import struct
import sys

TYPES = {0x10: "line", 0x20: "rectangle", 0x40: "text", 0x50: "linear dimension",
         0x60: "bezier", 0x70: "point", 0x80: "symbol", 0x90: "angular dimension"}
UNITS = {1: "inch", 4: "foot", 5: "foot as inch", 8: "millimetre", 9: "metre", 10: "kilometre", 11: "centimetre"}
ANGLES = {0: "decimal degrees", 1: "degrees/minutes/seconds", 2: "bearing"}
DIMLINE = {0: "normal", 1: "broken", 2: "outside"}


def data_fork(b):
    if len(b) > 128 and b[0] == 0 and b[65:69] in (b"2D  ", b"2DL "):
        return b[128:128 + struct.unpack(">I", b[83:87])[0]]
    return b


def text0(b):
    return b.split(b"\0")[0].decode("mac_roman")


def is_library(d):
    return len(d) < 0x380 or d[0x80:0x82] != b"\0\2"      # a drawing numbers its header records


def header(d):
    if is_library(d):
        rows, columns, _, records, slots = struct.unpack(">5H", d[4:14])
        return {"kind": "library", "rows": rows, "columns": columns, "records": records, "slots": slots}
    records = struct.unpack(">H", d[6:8])[0]
    unit = struct.unpack(">H", d[0x14A:0x14C])[0]
    angle = struct.unpack(">H", d[0x148:0x14A])[0]
    mask = [struct.unpack(">H", d[p:p + 2])[0] for p in range(0x184, 0x1A4, 2)]
    show_all = bool(mask[0] & 1)
    hidden = [] if show_all else [16 * i + b for i, m in enumerate(mask) for b in range(16) if i + b and not m >> b & 1]
    return {"kind": "drawing", "records": records, "unit": UNITS.get(unit, unit), "angles": ANGLES.get(angle, angle),
            "linetype_scale": struct.unpack(">d", d[0x1C0:0x1C8])[0], "markers_shown": bool(d[0x183] & 1),
            "text_readable": bool(d[0x182] & 0x10), "hidden_levels": hidden}


def record(r):
    """One 128-byte object record (long text is added by the caller)."""
    f = lambda p: struct.unpack(">d", r[p:p + 8])[0]
    w = lambda p: struct.unpack(">H", r[p:p + 2])[0]
    t = r[0x4E]
    o = {"type": TYPES.get(t, "unknown 0x%02x" % t), "level": r[2], "density": r[3] >> 4, "width": r[4], "pen": r[5],
         "linetype": w(6), "colour": r[0x4F], "name": text0(r[0x44:0x4E]),
         "ztop": struct.unpack(">f", r[0x14:0x18])[0], "zbottom": struct.unpack(">f", r[0x18:0x1C])[0],
         "x": f(0x1C), "y": f(0x24), "a": f(0x50), "b": f(0x58), "rotation": f(0x3C)}
    for bit, key, at in ((4, "arrow", 3), (1, "marker", 3), (0x80, "template", 1)):
        if r[at] & bit:
            o[key] = True
    if t == 0x30:
        if w(0x72) == 1:
            o.update(type="polygon", sides=w(0x70))
        elif f(0x60) == f(0x68) == 0:
            o["type"] = "circle" if o["a"] == o["b"] else "ellipse"
        else:
            o.update(type="arc", angle1=f(0x60), angle2=f(0x68), clockwise=bool(w(0x72) & 2))
    elif t == 0x40:
        o["font"] = r[0x60]
        o["text"] = r[0x62:0x62 + (r[0x61] >> 1)].decode("mac_roman")
    elif t == 0x50:
        g = r[0x79]
        o.update(depth=f(0x60), line_style=g >> 2 & 3, line=DIMLINE.get(g >> 4 & 3, g >> 4 & 3), end_mark=(r[0x78] << 2) + (g >> 6))
    elif t == 0x60:
        o["control2"], o["end"] = (f(0x60), f(0x68)), (f(0x70), f(0x78))
    elif t == 0x80:
        o.update(library=text0(r[0x50:0x59]), cell=r[0x5A] + 1, a=f(0x5C), b=f(0x64), scale=(f(0x6C), f(0x74)), definition=w(0x7C))
    elif t == 0x90:
        s, k = struct.unpack(">f", r[0x70:0x74])[0], f(0x60)
        n = f(0x68)
        o.update(sweep=s, vertex=(o["x"] - n * math.cos(k), o["y"] - n * math.sin(k)))
    return o


def objects(d):
    """The objects of the drawing, then those inside each symbol definition ("in_symbol": its name)."""
    blocks, count = struct.unpack(">HH", d[4:8])
    rec = lambda i: d[128 * i:128 * i + 128]
    defs = set()

    def run(i, n, extra):
        end = i + n
        while i < end and len(rec(i)) == 128:
            r, at = rec(i), i
            o = record(r)
            if r[0x4E] == 0x40 and r[0x61] & 1:      # more than 29 characters: they fill the next record
                i += 1
                long = rec(i)
                o["text"] = long[2:2 + struct.unpack(">H", long[:2])[0]].decode("mac_roman")
            if r[0x4E] == 0x80:
                defs.add(o["definition"])
            yield {"offset": 128 * at, **o, **extra}
            i += 1

    if not is_library(d):
        yield from run(blocks, count, {})
    else:                                             # a library: a row of definition slots from 0x200 on, some may be empty
        for i in range(4, 4 + struct.unpack(">H", d[12:14])[0]):
            if rec(i)[:2] == b"\0\x0b":
                defs.add(i)
    todo = sorted(defs)
    seen = set()
    while todo:
        k = todo.pop(0)
        r = rec(k)
        if k in seen or len(r) < 128:
            continue
        seen.add(k)
        first, n = struct.unpack(">HH", r[0x16:0x1A])
        name = text0(r[0x0B:0x14])
        yield {"offset": 128 * k, "type": "symbol definition", "library": text0(r[2:0x0B]), "name": name,
               "cell": struct.unpack(">H", r[0x14:0x16])[0] + 1, "objects": n}
        before = set(defs)
        yield from run(first, n, {"in_symbol": name})
        todo += sorted(defs - before)


if __name__ == "__main__":
    for p in sys.argv[1:]:
        d = data_fork(open(p, "rb").read())
        print(p, len(d), "bytes", header(d))
        for o in objects(d):
            print("  ", " ".join(f"{k}={v!r}" for k, v in o.items()))
