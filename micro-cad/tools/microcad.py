#!/usr/bin/env python3
"""Read MicroCAD 2.0 diagram files (DIAGRAM#.nnn).  usage: python3 -I microcad.py FILE...
Layout from section 8 of MICROCAD.DOC, checked against files made with the program."""
import struct, sys

TYPES = {0: "empty", 1: "point", 2: "line", 3: "ellipse", 4: "rectangle", 6: "text", 8: "box3d",
         0x1C: "colour", 0x1F: "fillpattern"}
LINETYPES = {0: "solid", 1: "dashed", 3: "hidden", 5: "center", 7: "phantom", 9: "dotted",
             0x0B: "dashdot", 0x0D: "border", 0x0F: "divide"}
SLICES = ["full", "top", "bottom", "right", "left", "upper-right", "lower-right", "lower-left",
          "upper-left"]


def read(data):
    vsize = struct.unpack_from("<H", data, 0)[0]
    if vsize != 46 or len(data) < vsize + 2:
        raise ValueError("not a MicroCAD 2.0 diagram (view segment size %d)" % vsize)
    v = struct.unpack_from("<23H", data, 0)
    s = lambda w: w - 65536 if w & 0x8000 else w
    view = dict(current=v[1], shift=(s(v[2]), s(v[3]), s(v[4])), units=v[5] >> 8, projection=v[5] & 255,
                date="%04d-%02d-%02d %02d:%02d" % (v[6], v[7] & 255, v[7] >> 8, v[8] & 255, v[8] >> 8),
                mixmode=v[9] >> 8, filetype=v[9] & 255, tilt=s(v[10]), spin=s(v[11]), roll=s(v[12]),
                distance=v[13] >> 8, zoom=s8(v[13] & 255), axis_lines=v[14] >> 8, axis_windows=v[14] & 255,
                palette=data[30:46])
    osize = struct.unpack_from("<H", data, vsize)[0]      # counts its own 2 bytes and the FF at the end
    objects = []
    pos, end = vsize + 2, vsize + osize
    tstart = end
    tsize = struct.unpack_from("<H", data, tstart)[0]     # counts its own 2 bytes
    pool = data[tstart + 2:tstart + tsize]
    while pos + 22 <= end:
        w = struct.unpack_from("<11H", data, pos)
        pos += 22
        code = w[0] & 255
        o = dict(group=w[0] >> 8, erased=bool(code & 0x80))
        o["type"] = TYPES.get(code & 0x7F, "type%02x" % code)
        if o["type"] == "colour":
            o.update(dac=w[1] & 63, rgb=(w[2] & 63, w[3] & 63, w[4] & 63))
        elif o["type"] == "fillpattern":
            o.update(pattern=w[1] & 255, rows=struct.pack("<4H", *w[2:6]).hex())
        else:
            y0, x0, z0, y1, x1, z1 = map(s, w[1:7])
            mm, sc = w[7] >> 8, w[7] & 255
            o.update(start=(x0, y0, z0), end=(x1, y1, z1), colour=sc & 15,
                     tilt=s(w[8]), roll=s(w[9]), spin=s(w[10]), mode=mm)
            sl = sc >> 4
            if o["type"] == "ellipse" and sl & 15 and sl < 9:
                o["slice"] = SLICES[sl]
            if sl == 8 and o["type"] != "ellipse":
                o["dimensions_off"] = True
            if o["type"] == "text":
                off = w[6]
                o["text"] = pool[off:pool.find(b"\0", off)].decode("cp437")
                o["end"] = (x1, y1, 0)
                o["font"] = "8x14" if mm & 1 else "5x7"
            elif o["type"] == "line":
                o["linetype"] = LINETYPES.get(mm & 0x0F, mm & 0x0F)
                o["arrows"] = [n for bit, n in ((0x40, "right/top"), (0x80, "left/bottom")) if mm & bit]
            elif o["type"] in ("rectangle", "ellipse", "box3d"):
                o["solid_or_reversed"] = bool(mm & 4)
                o["outline"] = bool(mm & 2)
                if mm & 0xF8:
                    o["pattern"] = mm & 0xF8
                if mm & 1:
                    o["linetype"] = "alternate"
        objects.append(o)
    return view, objects


def s8(b):
    return b - 256 if b & 0x80 else b


if __name__ == "__main__":
    for name in sys.argv[1:]:
        view, objects = read(open(name, "rb").read())
        pal = view.pop("palette")
        print("==", name.rsplit("/", 1)[-1], view, "palette=" + pal.hex())
        for o in objects:
            print("  ", o)
