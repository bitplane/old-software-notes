#!/usr/bin/env python3
"""python3 sheets.py FILE.fcw ... - print the print assemblies and view sets of FastCAD 32 5.x drawings.
Offsets are explained in sheets.md."""
import math, struct, sys

def U(fmt, b, o):
    return struct.unpack_from("<" + fmt, b, o)

def cstr(b):
    return b.split(b"\0")[0].decode("cp1252")

def records(b):
    o = 128
    while o + 5 <= len(b):
        n, kind = U("IB", b, o)
        if n < 5 or o + n > len(b):
            break
        yield kind, b[o:o + n]
        o += n

def assembly(r):
    a = {"name": cstr(r[26:58]),
         "orientation": U("H", r, 62)[0], "paper": U("H", r, 64)[0],
         "paper_length_mm": U("H", r, 66)[0] / 10, "paper_width_mm": U("H", r, 68)[0] / 10,
         "form": cstr(r[88:118]), "area_mm": U("II", r, 118), "views": []}
    o = 129
    for _ in range(U("H", r, 127)[0]):
        n = U("I", r, o)[0]
        v = r[o:o + n]
        flags = U("H", v, 36)[0]
        a["views"].append({
            "box_mm": tuple(round(x, 2) for x in U("4f", v, 4)),
            "shows": {0: "everything", 1: "named view", 2: "active window"}.get(U("I", v, 20)[0], U("I", v, 20)[0]),
            "scaling": {0: "fit", 1: "scale"}.get(U("I", v, 24)[0], U("I", v, 24)[0]),
            "paper_distance": round(U("f", v, 28)[0], 5), "drawing_distance": round(U("f", v, 32)[0], 5),
            "frame": bool(flags & 1), "all_black": bool(flags & 2),
            "view_name": cstr(v[38:70]), "file": cstr(v[70:])})
        o += n
    return a

def view_sets(r):
    count, active = U("HH", r, 14)
    sets, o = [], 18
    for _ in range(count):
        n = U("I", r, o)[0]
        e = r[o:o + n]
        w, h, x, y, z, xy, yz, zx = U("8f", e, 40)
        sets.append({"set": cstr(e[4:36]), "windows": U("I", e, 36)[0], "width": round(w, 4), "height": round(h, 4),
                     "centre": (round(x, 4), round(y, 4), round(z, 4)),
                     "turn_deg": tuple(round(math.degrees(t), 3) for t in (xy, yz, zx)),
                     "window_name": cstr(e[92:])})
        o += n
    return active, sets

def read(path):
    b = open(path, "rb").read()
    if b[:3] != b"FCW":
        raise ValueError("not an FCW file")
    out = {"assemblies": [], "view_sets": None}
    for kind, r in records(b):
        if kind == 128:
            out["assemblies"].append(assembly(r))
        elif kind == 0 and r[5] == 2:
            out["view_sets"] = view_sets(r)
    return out

if __name__ == "__main__":
    for p in sys.argv[1:]:
        d = read(p)
        print("==", p.rsplit("/", 1)[-1])
        for a in d["assemblies"]:
            print(" assembly", {k: v for k, v in a.items() if k != "views"})
            for v in a["views"]:
                print("   view", v)
        active, sets = d["view_sets"]
        for i, s in enumerate(sets):
            print(" view set" + (" (current)" if i == active else ""), s)
