#!/usr/bin/env python3
"""read_vcad.py FILE... : list the objects in a VersaCAD Macintosh 2.1 drawing (data fork, or a .macbin wrapper)."""
import struct, sys
TYPES = {0x10: "line", 0x20: "rectangle", 0x30: "circle/ellipse/arc/polygon", 0x40: "text", 0x50: "linear dimension",
         0x60: "bezier", 0x70: "point", 0x80: "symbol", 0x90: "angular dimension"}
def data_fork(b):
    if len(b) > 128 and b[0] == 0 and b[65:69] in (b"2D  ", b"2DL "):
        return b[128:128 + struct.unpack(">I", b[83:87])[0]]
    return b
def first_object(d):
    """Drawings: seven header blocks. Libraries: 0x200 bytes, one 128-byte name record per cell (count at 0x0c), then objects."""
    cells = struct.unpack(">H", d[12:14])[0]
    at = 0x200 + 128 * cells
    return at if cells and at <= len(d) and d[0x201] & 15 == 11 and d[at + 1] & 15 == 12 else 7 * 128
def objects(d):
    """One 128-byte record per object; a symbol has a second record with its library and symbol names."""
    start = first_object(d)
    offsets = list(range(start, len(d) - 127, 128))
    if start != 7 * 128:
        offsets = [o for o in range(0x200, start, 128) if any(d[o:o + 128])] + offsets
    for off in offsets:
        r = d[off:off + 128]
        if not any(r):
            continue
        f = lambda p: struct.unpack(">d", r[p:p + 8])[0]
        w = lambda p: struct.unpack(">H", r[p:p + 2])[0]
        name = lambda p, n: r[p:p + n].split(b"\0")[0].decode("mac_roman").strip()
        if r[1] & 15 == 11:
            yield {"offset": off, "type": "symbol name", "library": name(2, 9), "symbol": name(11, 9)}
            continue
        t = r[0x4e]
        kind = TYPES.get(t, "unknown 0x%02x" % t)
        o = {"offset": off, "type": kind, "level": r[2], "width": r[4], "pen": r[5], "linetype": w(6), "colour": r[0x4f],
             "z_top": struct.unpack(">f", r[0x14:0x18])[0], "z_bottom": struct.unpack(">f", r[0x18:0x1c])[0],
             "x": f(0x1c), "y": f(0x24), "a": f(0x50), "b": f(0x58), "rotation": f(0x3c),
             "name": r[0x44:0x4e].split(b"\0")[0].decode("mac_roman")}
        if t == 0x30:
            o["type"] = {1: "polygon", 2: "circle/ellipse", 0: "arc"}.get(w(0x72), kind)
            if w(0x72) == 1:
                o["sides"] = w(0x70)
            if w(0x72) == 2 and (f(0x60) or f(0x68)):
                o["type"] = "arc"                    # a fillet is written this way
            if o["type"] == "arc":
                o["angle1"], o["angle2"] = f(0x60), f(0x68)
        if t == 0x80:
            o = {"offset": off, "type": "symbol", "x": f(0x1c), "y": f(0x24)}
        if t == 0x60:
            o["control2"], o["end"] = (f(0x60), f(0x68)), (f(0x70), f(0x78))
        if t == 0x50:
            o["depth"] = f(0x60)
        if t == 0x40:
            o["text"] = r[0x62:0x62 + r[0x61] // 2].decode("mac_roman")
        yield o
if __name__ == "__main__":
    for p in sys.argv[1:]:
        d = data_fork(open(p, "rb").read())
        print(p, len(d), "bytes")
        for o in objects(d):
            print("  ", " ".join(f"{k}={v!r}" for k, v in o.items()))
