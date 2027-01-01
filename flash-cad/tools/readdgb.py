#!/usr/bin/env python3
"""Reader for FLASH! CAD .DGB drawings.  Usage: python3 -I readdgb.py [--svg OUTDIR] FILE.DGB...
Prints the header and every group: lines, text, 3D settings and view points. See ../format.md."""

import math
import os
import struct
import sys

COLOURS = ["green", "red", "gold", "blue", "darkcyan", "magenta"]


def records(b, o=86):
    while o + 2 <= len(b):
        n = struct.unpack_from("<H", b, o)[0]
        if o + 2 + n > len(b):
            raise ValueError("record at %d runs past the end" % o)
        yield b[o + 2 : o + 2 + n]
        o += 2 + n
    if o != len(b):
        raise ValueError("odd byte at the end")


def fixed(w):
    """A 15-bit signed number, 8192 = 1.0."""
    w &= 0x7FFF
    return (w - 0x8000 if w & 0x4000 else w) / 8192


def definition(rec, i):
    """The lines or text that start at definition record i."""
    zero, level, a, b = struct.unpack("<4H", rec[i])
    if zero:  # a font number in the high byte: text
        _, align, info, n = struct.unpack("<4H", rec[i + 1])
        raw = b"".join(rec[i + 2 : i + n])
        text = raw[4 : 4 + (info >> 8)].decode("cp437")
        return {
            "level": (level & 255) + 1,
            "font": zero >> 8,
            "width": a,
            "height": b,
            "centred": align == 0x2000,
            "colour": (info >> 5) & 7,
            "text": text,
        }
    ends = (a, b) + struct.unpack("<4H", rec[i + 1])
    lines, k = [], 2
    for colour, end in enumerate(ends):
        while k < end:
            lines.append((colour + 1,) + struct.unpack("<4h", rec[i + k]))
            k += 1
    return {"level": level + 1, "lines": lines}


def read(path):
    with open(path, "rb") as f:
        b = f.read()
    if b[:8] != bytes.fromhex("0400010001004e00"):
        raise ValueError("not a FLASH! drawing")
    r = list(records(b))
    out = {"description": r[3].decode("cp437"), "operator": r[5].decode("cp437")}
    out["saved"] = "%04d-%02d-%02d %02d:%02d:%02d" % struct.unpack("<6H", r[6])
    out["unit"] = r[9][:1].decode()
    out["resolution"] = float(r[9][4:])
    nfonts = struct.unpack("<H", r[10])[0]
    out["fonts"] = [x.decode("cp437") for x in r[11 : 11 + nfonts]]
    p = 11 + nfonts
    _, _, ngroups, ndefs = struct.unpack("<4H", r[p])
    out["extents"] = struct.unpack("<4h", r[p + 1][:8])
    placed = r[p + 2 : p + 2 + ngroups]
    defs = r[p + 2 + ngroups :]
    if len(defs) != ndefs:
        out["warning"] = "%d definition records, header says %d" % (len(defs), ndefs)
    # where the middle of the drawing is on the board; group positions count from here
    out["origin"] = struct.unpack("<2h", r[p + 1][8:12])
    out["groups"] = []
    for g in placed:
        _, first, _, _, x0, y0, x1, y1, x, y, sin, cos = struct.unpack("<4H6h2H", g[:24])
        d = dict(definition(defs, first), box=(x0, y0, x1, y1), position=(x, y))
        # mirrored left to right first, then turned anticlockwise
        d["mirrored"] = bool(sin & 0x8000)
        d["angle"] = round(math.degrees(math.atan2(fixed(sin), fixed(cos))), 1)
        if len(g) == 36 and "lines" in d:
            tag, base, high = struct.unpack("<Hhh", g[24:30])
            if tag >> 8 == 0x01:
                d["view_point"] = {"height": base, "rotation": high}
            elif tag >> 8 == 0x05:
                d["block"] = {
                    "base": base,
                    "height": high,
                    "top": bool(tag & 1),
                    "bottom": bool(tag & 2),
                    "see_through": bool(tag & 8),
                }
        out["groups"].append(d)
    return out


def svg(d):
    x0, y0, x1, y1 = d["extents"]
    m = max(x1 - x0, y1 - y0) // 20 + 2
    o = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%d %d %d %d" width="800" fill="none" stroke-width="2">'
        % (x0 - m, -y1 - m, x1 - x0 + 2 * m, y1 - y0 + 2 * m)
    ]
    for g in d["groups"]:
        turn = "rotate(%s)%s" % (-g["angle"], " scale(-1 1)" if g["mirrored"] else "")
        o.append('<g transform="translate(%d %d) %s">' % (g["position"][0], -g["position"][1], turn))
        for c, xa, ya, xb, yb in g.get("lines", []):
            o.append('<path stroke="%s" d="M%d %dL%d %d"/>' % (COLOURS[c - 1], xa, -ya, xb, -yb))
        if "text" in g:
            t = g["text"].replace("&", "&amp;").replace("<", "&lt;")
            o.append(
                '<text fill="%s" font-family="monospace" font-size="%d" text-anchor="%s">%s</text>'
                % (COLOURS[(g["colour"] or 1) - 1], g["height"], "middle" if g["centred"] else "start", t)
            )
        o.append("</g>")
    return "\n".join(o + ["</svg>\n"])


def main(args):
    out = None
    if args[:1] == ["--svg"]:
        out, args = args[1], args[2:]
    for f in args:
        d = read(f)
        groups = d.pop("groups")
        print(f, d)
        for g in groups:
            lines = g.pop("lines", None)
            print("   ", g)
            for n in lines or []:
                print("       %s %s" % (COLOURS[n[0] - 1], n[1:]))
        if out:
            with open(os.path.join(out, os.path.basename(f) + ".svg"), "w") as h:
                h.write(svg(read(f)))


if __name__ == "__main__":
    main(sys.argv[1:])
