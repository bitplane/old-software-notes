#!/usr/bin/env python3
"""cadterns.py - small reader for the files of CADTERNS and of the AutoSketch 2 demo that came with it.

    cadterns.py FILE...                  print what is in each file
    cadterns.py --png OUT.png FILE       also draw it (.plt, .mcr, .dxf; needs Pillow)

.ctn  CADTERNS 5 sloper          .dxf  as CADTERNS writes it     .mcr  AutoSketch 2 macro
.plt  HPGL from the Windows 3.1 HP plotter driver                CADLAYER.DAT / CADMEAS.DAT
Notes on the formats: ../format.md.  Read-only; run with python3 -I on files you did not make.
"""
import math
import os
import re
import struct
import sys

# ---------------------------------------------------------------- .ctn
# order of the floats from 0x40; the ease for each is 0x110 bytes further on
CTN_FIELDS = ["height", "bust", "hip", "waist", "shoulder", "shoulder_elbow", "shoulder_wrist",
              "midshoulder_bustpoint", "back_waist", "waist_hip", "waist_knee", "waist_floor",
              "crotch_depth", None, "front_upper_bodice", "back_upper_bodice"]


def read_ctn(b):
    if len(b) != 544:
        raise ValueError("not a 544-byte sloper file")
    text = lambda a, n: b[a:a + n].decode("cp1252").rstrip()
    f = lambda a: struct.unpack_from("<f", b, a)[0]
    d = {"apparel": text(0, 5), "date": text(5, 8), "type_index": struct.unpack_from("<H", b, 0x0D)[0],
         "type": text(0x0F, 7), "ease_index": struct.unpack_from("<H", b, 0x16)[0], "ease": text(0x18, 7),
         "name": text(0x1F, 25), "unit_index": struct.unpack_from("<H", b, 0x38)[0], "unit": text(0x3A, 2),
         "cm_per_unit": round(f(0x3C), 4), "values": {}}
    for i, name in enumerate(CTN_FIELDS):
        if name:
            d["values"][name] = (round(f(0x40 + 4 * i), 4), round(f(0x150 + 4 * i), 4))
    return d


# ---------------------------------------------------------------- .dxf
def dxf_pairs(text):
    lines = text.splitlines()
    return [(int(lines[i]), lines[i + 1].strip()) for i in range(0, len(lines) - 1, 2) if lines[i].strip()]


def read_dxf(b):
    pairs = dxf_pairs(b.decode("cp1252", "replace"))
    header, layers, ents = {}, [], []
    section = table = None
    for i, (code, val) in enumerate(pairs):
        if code == 0 and val == "SECTION":
            section = pairs[i + 1][1]
        elif section == "HEADER" and code == 9:
            header[val] = pairs[i + 1][1]
        elif section == "TABLES" and code == 0:
            table = val
            if val == "LAYER":
                for c, v in pairs[i + 1:]:
                    if c == 0:
                        break
                    if c == 2:
                        layers.append(v)
        elif section == "ENTITIES" and code == 0 and val not in ("ENDSEC", "EOF", "SECTION"):
            e = {"kind": val}
            for c, v in pairs[i + 1:]:
                if c == 0:
                    break
                e[c] = v
            ents.append(e)
    return header, layers, ents


def bulge_points(a, c, bulge, n=16):
    if not bulge:
        return [c]
    ang = 4 * math.atan(bulge)
    dx, dy = c[0] - a[0], c[1] - a[1]
    k = 1 / (2 * math.tan(ang / 2))
    cx, cy = (a[0] + c[0]) / 2 - dy * k, (a[1] + c[1]) / 2 + dx * k
    r, s = math.hypot(a[0] - cx, a[1] - cy), math.atan2(a[1] - cy, a[0] - cx)
    return [(cx + r * math.cos(s + ang * i / n), cy + r * math.sin(s + ang * i / n)) for i in range(1, n + 1)]


def arc_points(cx, cy, r, a0, a1, n=48):
    """counter-clockwise from a0 to a1, radians"""
    sweep = (a1 - a0) % (2 * math.pi) or 2 * math.pi
    return [(cx + r * math.cos(a0 + sweep * i / n), cy + r * math.sin(a0 + sweep * i / n)) for i in range(n + 1)]


def dxf_shapes(ents):
    """-> (polylines, texts) with y up"""
    lines, texts, verts, closed = [], [], None, False
    g = lambda e, c, d=0.0: float(e.get(c, d))
    for e in ents:
        k = e["kind"]
        if k == "LINE":
            lines.append([(g(e, 10), g(e, 20)), (g(e, 11), g(e, 21))])
        elif k in ("CIRCLE", "ARC"):
            a0, a1 = (math.radians(g(e, 50)), math.radians(g(e, 51))) if k == "ARC" else (0, 2 * math.pi)
            lines.append(arc_points(g(e, 10), g(e, 20), g(e, 40), a0, a1))
        elif k == "POLYLINE":
            verts, closed = [], int(e.get(70, 0)) & 1
        elif k == "VERTEX" and verts is not None:
            verts.append(((g(e, 10), g(e, 20)), g(e, 42)))
        elif k == "SEQEND" and verts:
            pts = [verts[0][0]]
            seq = verts + ([verts[0]] if closed else [])
            for (a, bu), (c, _) in zip(seq, seq[1:]):
                pts += bulge_points(a, c, bu)
            lines.append(pts)
            verts = None
        elif k == "TEXT":
            texts.append((g(e, 10), g(e, 20), g(e, 40), g(e, 50), e.get(1, "")))
    return lines, texts


# ---------------------------------------------------------------- .mcr
def read_mcr(b):
    """-> list of (command, [arguments]); POINT and STRING lines belong to the command before them"""
    out = []
    for line in b.decode("cp1252").splitlines():
        if not line or line.startswith("REM"):
            continue
        word, _, rest = line.partition(" ")
        if word == "POINT" and out:
            out[-1][1].append(tuple(float(x) for x in rest.split(",")))
        elif word == "STRING" and out:
            out[-1][1].append(re.sub(r"\\(\d{3})", lambda m: chr(int(m.group(1))), rest))
        else:
            out.append((word, rest.split() if rest else []))
    return out


def mcr_objects(cmds):
    """Replay the commands seen in our test files. -> list of dicts kind/points/colour/linetype/layer"""
    objs, colour, ltype, layer = [], None, 0, None
    dist = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    for word, a in cmds:
        def add(kind, pts, **more):
            objs.append(dict(kind=kind, points=pts, colour=colour, linetype=ltype, layer=layer, **more))
        pts = [p for p in a if isinstance(p, tuple)]
        if word == "SET" and a[:1] == ["COLOR"]:
            colour = int(a[1])
        elif word == "SET" and a[:1] == ["LINETYPE"]:
            ltype = int(a[1])
        elif word == "CURRENTLAYER":
            layer = a[0]
        elif word == "DRAWLINE":
            for p, q in zip(pts[::2], pts[1::2]):
                add("line", [p, q])
        elif word == "DRAWBOX":
            for (x0, y0), (x1, y1) in zip(pts[::2], pts[1::2]):
                add("box", [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
        elif word == "DRAWCIRCLE":
            for c, p in zip(pts[::2], pts[1::2]):
                add("circle", arc_points(*c, dist(c, p), 0, 2 * math.pi))
        elif word == "DRAWARC":
            for p, q, r in zip(pts[::3], pts[1::3], pts[2::3]):
                d = 2 * (p[0] * (q[1] - r[1]) + q[0] * (r[1] - p[1]) + r[0] * (p[1] - q[1]))
                s = [x * x + y * y for x, y in (p, q, r)]
                cx = (s[0] * (q[1] - r[1]) + s[1] * (r[1] - p[1]) + s[2] * (p[1] - q[1])) / d
                cy = (s[0] * (r[0] - q[0]) + s[1] * (p[0] - r[0]) + s[2] * (q[0] - p[0])) / d
                a0, a1 = math.atan2(p[1] - cy, p[0] - cx), math.atan2(r[1] - cy, r[0] - cx)
                if d < 0:                                    # clockwise: swap the ends
                    a0, a1 = a1, a0
                add("arc", arc_points(cx, cy, dist((cx, cy), p), a0, a1))
        elif word == "DRAWPOLYLINE":                          # the last point twice ends it
            add("polyline", pts[:-1])
        elif word == "DRAWCURVE":
            add("curve (control points)", pts[:-1])
        elif word == "DRAWELLIPSE":
            for c, p, q in zip(pts[::3], pts[1::3], pts[2::3]):
                rx, ry = dist(c, p), dist(c, q)
                add("ellipse", [(c[0] + rx * math.cos(t / 24 * math.pi), c[1] + ry * math.sin(t / 24 * math.pi))
                                for t in range(49)])
        elif word == "DRAWPOLYGON":                           # centre and a corner; 6 sides in the template
            for c, p in zip(pts[::2], pts[1::2]):
                r, s = dist(c, p), math.atan2(p[1] - c[1], p[0] - c[0])
                add("polygon", [(c[0] + r * math.cos(s + i * math.pi / 3), c[1] + r * math.sin(s + i * math.pi / 3))
                                for i in range(7)])
        elif word == "DRAWPOINT":
            for p in pts:
                add("point", [p, p])
        elif word == "DRAWQUICKTEXT":
            add("text", [pts[0]], text="".join(x for x in a if isinstance(x, str)).rstrip("\r"))
        elif word == "DRAWHORIZONTALDIMENSION":
            p, q, at = pts[:3]
            add("dimension", [p, (p[0], at[1]), (q[0], at[1]), q], text="%g" % abs(q[0] - p[0]))
        elif word == "ROTATE":                                # window (two corners), centre, degrees in x
            (x0, y0), (x1, y1), (cx, cy), (deg,) = pts[:4]
            c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
            for o in objs:
                if all(x0 <= x <= x1 and y0 <= y <= y1 for x, y in o["points"]):
                    o["points"] = [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c)
                                   for x, y in o["points"]]
    return objs


# ---------------------------------------------------------------- .plt (HPGL)
def read_plt(b):
    """-> (polylines, texts, pens) in plotter units (1016 to the inch)"""
    s = b.decode("latin1")
    lines, texts, pens = [], [], set()
    pos, down, rel = (0.0, 0.0), False, False
    ip, sc, si = (0, 0, 10365, 7962), None, (0.19, 0.27)

    def user(x, y, relative=False):
        if not sc:
            return (pos[0] + x, pos[1] + y) if relative else (x, y)
        fx, fy = (ip[2] - ip[0]) / (sc[1] - sc[0]), (ip[3] - ip[1]) / (sc[3] - sc[2])
        if relative:
            return (pos[0] + x * fx, pos[1] + y * fy)
        return (ip[0] + (x - sc[0]) * fx, ip[1] + (y - sc[2]) * fy)

    i = 0
    while i < len(s):
        cmd = s[i:i + 2]
        if not (cmd.isalpha() and cmd.isupper()):
            i += 1
            continue
        i += 2
        if cmd == "LB":
            end = s.index("\x03", i)
            texts.append((pos, si, s[i:end]))
            i = end + 1
            continue
        m = re.compile(r"[-+0-9.,]*").match(s, i)
        i = m.end()
        n = [float(x) for x in m.group().split(",") if x not in ("", "-", ".")]
        if cmd in ("PA", "PR"):
            rel = cmd == "PR"
        if cmd in ("PU", "PD"):
            down = cmd == "PD"
        if cmd in ("PA", "PR", "PU", "PD"):
            run = [pos]
            for x, y in zip(n[::2], n[1::2]):
                pos = user(x, y, rel)
                run.append(pos)
            if down and len(run) > 1:
                lines.append(run)
        elif cmd == "SP" and n:
            pens.add(int(n[0]))
        elif cmd == "IP" and len(n) == 4:
            ip = tuple(n)
        elif cmd == "SC":
            sc = tuple(n) if len(n) == 4 else None
        elif cmd == "CP" and len(n) == 2:                  # step down half a line; text runs up the page (DI0,1)
            pos = (pos[0] - n[1] * 1.33 * si[1] / 2.54 * 1016, pos[1])
        elif cmd == "SI" and n:
            si = tuple(n[:2])
        elif cmd in ("CI", "AA"):
            if cmd == "CI":
                c, start, sweep = pos, (n[0], 0), 360
                pts = [user(start[0] * math.cos(t / 36 * math.pi), start[0] * math.sin(t / 36 * math.pi), True)
                       for t in range(73)]
                lines.append(pts)
            else:                                            # AA centre, degrees (user units)
                cu, deg = (n[0], n[1]), n[2]
                fx = (ip[2] - ip[0]) / (sc[1] - sc[0]) if sc else 1
                fy = (ip[3] - ip[1]) / (sc[3] - sc[2]) if sc else 1
                c = user(*cu)
                ux, uy = (pos[0] - c[0]) / fx, (pos[1] - c[1]) / fy
                pts = []
                for t in range(49):
                    a = math.radians(deg * t / 48)
                    pts.append((c[0] + fx * (ux * math.cos(a) - uy * math.sin(a)),
                                c[1] + fy * (ux * math.sin(a) + uy * math.cos(a))))
                if down:
                    lines.append(pts)
                pos = pts[-1]
    return lines, texts, pens


# ---------------------------------------------------------------- settings tables
def read_dat(b):
    rows = [[c.strip() for c in line.split(",")] for line in b.decode("cp1252").splitlines() if "," in line]
    return [[c for c in r if c] for r in rows]


# ---------------------------------------------------------------- drawing
def draw(out, lines, texts, scale=None):
    """lines: polylines, texts: (x, y, height, text); y up"""
    from PIL import Image, ImageDraw, ImageFont
    xs = [p[0] for l in lines for p in l] + [t[0] for t in texts]
    ys = [p[1] for l in lines for p in l] + [y for t in texts for y in (t[1] - t[2] / 4, t[1] + t[2])]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    scale = scale or 760 / max(x1 - x0, y1 - y0, 1e-6)
    img = Image.new("L", (int((x1 - x0) * scale) + 41, int((y1 - y0) * scale) + 41), 255)
    d = ImageDraw.Draw(img)
    at = lambda p: (20 + (p[0] - x0) * scale, 20 + (y1 - p[1]) * scale)
    for l in lines:
        d.line([at(p) for p in l], fill=0, width=1)
    for x, y, h, t in texts:
        d.text(at((x, y)), t, fill=0, font=ImageFont.load_default(max(8, h * scale)), anchor="ls")
    img.save(out)


def show(path, png=None):
    b = open(path, "rb").read()
    name = os.path.basename(path).lower()
    ext = name.rsplit(".", 1)[-1]
    print("==", os.path.basename(path), len(b), "bytes")
    if ext == "ctn":
        d = read_ctn(b)
        for k, v in d.items():
            if k != "values":
                print("  %-12s %r" % (k, v))
        print("  %-24s %9s %9s" % ("", "body", "ease"))
        for k, (v, e) in d["values"].items():
            print("  %-24s %9g %9g" % (k, v, e))
    elif ext == "dxf":
        header, layers, ents = read_dxf(b)
        count = {}
        for e in ents:
            key = (e["kind"], e.get(8, ""), e.get(6, ""), e.get(62, "").strip())
            count[key] = count.get(key, 0) + 1
        print("  version", header.get("$ACADVER"), "layers", layers)
        for (kind, layer, lt, col), n in sorted(count.items()):
            print("  %4d %-9s layer %-12s %-11s colour %s" % (n, kind, layer, lt, col))
        if png:
            lines, texts = dxf_shapes(ents)
            draw(png, lines, [(x, y, h, t) for x, y, h, _, t in texts])
    elif ext == "mcr":
        objs = mcr_objects(read_mcr(b))
        for o in objs:
            p = o["points"]
            print("  %-22s %s colour=%s linetype=%d layer=%s %s" % (
                o["kind"], " ".join("(%.4g,%.4g)" % q for q in (p if len(p) <= 5 else [p[0], p[-1]])),
                o["colour"], o["linetype"], o["layer"], repr(o.get("text", ""))))
        if png:
            draw(png, [o["points"] for o in objs if o["kind"] != "text"],
                 [(o["points"][0][0], o["points"][0][1], 0.5, o["text"]) for o in objs if o["kind"] == "text"] +
                 [(o["points"][1][0], o["points"][1][1], 0.2, o["text"]) for o in objs if o["kind"] == "dimension"])
    elif ext == "plt":
        lines, texts, pens = read_plt(b)
        print("  %d strokes, pens %s, device text %s" % (len(lines), sorted(pens), [t[2] for t in texts]))
        if png:                                               # the driver turns a portrait page a quarter turn
            turn = lambda p: (p[1], -p[0])
            draw(png, [[turn(p) for p in l] for l in lines],
                 [turn(pos) + (si[1] / 2.54 * 1016, t) for pos, si, t in texts], scale=60 / 1016)
    elif ext == "dat":
        for row in read_dat(b):
            print("  ", row)
    else:
        print("  (no reader)")


if __name__ == "__main__":
    args = sys.argv[1:]
    png = None
    if args[:1] == ["--png"]:
        png, args = args[1], args[2:]
    if not args:
        sys.exit(__doc__)
    for p in args:
        show(p, png)
