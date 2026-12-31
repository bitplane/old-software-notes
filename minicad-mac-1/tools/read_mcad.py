#!/usr/bin/env python3
"""read_mcad.py FILE.mcd|FILE.bin ... : list the layers and objects in a MiniCad+ 1.0 drawing (data fork or MacBinary).
Lengths are in the drawing's own unit (inches, mm ...), X right, Y up, from the page centre. See format.md."""
import struct, sys
TYPES = {2: "line", 3: "rect", 4: "oval", 5: "polygon", 7: "dimension text", 8: "freehand", 10: "text", 11: "group",
         12: "quarter arc", 13: "round rect", 15: "symbol placed", 16: "symbol", 18: "worksheet", 24: "extrusion",
         31: "layer", 33: "class list", 34: "sweep", 42: "mesh"}

def data_fork(b):
    if len(b) > 128 and b[0] == 0 and b[65:69] == b"CAD+":
        return b[128:128 + struct.unpack(">I", b[83:87])[0]]
    return b

def ext(b):                              # 80-bit Mac extended
    e, m = struct.unpack(">HQ", b[:10])
    return (-1 if e & 0x8000 else 1) * m * 2.0 ** ((e & 0x7FFF) - 16446) if m else 0.0

def pstr(b):
    return b[1:1 + b[0]].decode("mac_roman")

def start(d):
    """Offset of the first layer record, the one named Symbol Layer."""
    i = d.find(b"\x0cSymbol Layer")       # loose copies of the name can come first
    while i >= 0:
        if i >= 54 and struct.unpack(">IIIH", d[i-54:i-40])[::3] == (196, 31): return i - 54
        i = d.find(b"\x0cSymbol Layer", i + 1)
    raise ValueError("no Symbol Layer record")

def cells(r):
    cols, rows = struct.unpack(">HH", r[46:50]); first = struct.unpack(">I", r[50:54])[0]
    ends = struct.unpack(">%dI" % ((first - 50) // 4), r[50:first])
    for i in range(1, len(ends)):
        c = r[ends[i-1]:ends[i]]
        if len(c) >= 42:                 # +28: 1 formula, 2 number; +30: not 0 when the formula gave an error
            yield "%s%d" % (chr(65 + i % cols), i // cols - 3), ("error" if c[30] else ext(c[32:])), {1: "formula", 2: "number"}.get(c[28], c[28])

def objects(d):
    pos, per, unit = start(d), 4096.0, ext(d[460:470])
    while pos + 14 <= len(d):
        n = struct.unpack(">I", d[pos:pos+4])[0]; r = d[pos:pos+n]
        if n < 22 or len(r) != n: raise ValueError("bad record at %d" % pos)
        typ = struct.unpack(">H", r[12:14])[0]; extra = 0
        if n == 22 and typ == 0:
            yield {"at": pos, "type": "end of list"}
        elif typ == 31:
            scale, point = ext(r[104:]), ext(r[146:]); per = point * 72 / scale / unit      # stored steps for one unit
            yield {"at": pos, "type": "layer", "name": pstr(r[54:]), "visible": r[76:78] != b"\xff\xff", "scale": scale, "units_per_inch": unit}
        elif n < 42:
            yield {"at": pos, "type": TYPES.get(typ, "type %d" % typ), "bytes": n}
        else:
            penpat, penw = r[18:20]; fill = struct.unpack(">H", r[24:26])[0]
            q = lambda a, k: [round(x / per, 4) for x in struct.unpack(">%di" % k, r[a:a+4*k])]
            o = {"at": pos, "type": TYPES.get(typ, "type %d" % typ), "penpat": penpat, "pen": penw, "fill": fill}
            box = q(26, 4)
            if typ == 2: o["from_xy"], o["to_xy"] = (box[1], box[0]), (box[3], box[2])
            elif typ not in (33, 42): o["top_left_bottom_right"] = tuple(box)
            if typ in (5, 8):
                v = q(46, 2 * struct.unpack(">H", r[44:46])[0]); o["xy"] = list(zip(v[1::2], v[::2]))
            if typ == 15: o["insert_xy"] = tuple(q(86, 2))
            if typ == 16: o["name"] = pstr(r[56:])
            if typ == 34: o["segment_angle"], o["start_angle"], o["arc_angle"] = ext(r[136:]), ext(r[146:]), ext(r[156:])
            if typ == 24: o["depth"] = q(58, 1)[0]
            if typ == 13: o["corner_h_w"] = tuple(q(42, 2))
            if typ == 18: o["cells"] = list(cells(r))
            if typ in (7, 10):           # the string follows the record, padded to even length
                ln = struct.unpack(">H", r[46:48])[0]; extra = ln + (ln & 1)
                o["text"] = d[pos+n:pos+n+ln].decode("mac_roman")
            yield o
        pos += n + extra

if __name__ == "__main__":
    for f in sys.argv[1:]:
        with open(f, "rb") as h: d = data_fork(h.read())
        print(f.split("/")[-1], len(d), "bytes")
        try:
            for o in objects(d): print("  ", o)
        except ValueError as e: print("   stopped:", e)
