#!/usr/bin/env python3
"""read_mc.py FILE... : list the elements of Micro CADAM 1.3C drawings (MC0nnnnn.XXX). See format.md."""
import math, struct, sys
STYLE = {1: "solid, light", 2: "solid, heavy", 3: "dash", 4: "dash, heavy", 5: "centre line", 6: "phantom", 7: "NC", 8: "break line"}
FILL = {1: ", filled", 2: ", hatched 45", 3: ", hatched 135"}           # style byte of a ditto or symbol
END = {1: "arrow", 3: "dot", 5: "gap", 9: "45 degree arrow", 11: "60 degree arrow", 13: "slash", 14: "dot, line goes on"}                                           # what is at an end of a line or arc of a dimension or arrow
JUST = {1: ", centred", 2: ", right-hand", 3: ", filled"}
DIM = {1: "horizontal", 2: "vertical", 3: "aligned", 5: "radius", 6: "diameter", 7: "angle", 8: "along a curve"}
SYMBOL = {1: "arrow", 2: "balloon", 3: "delta"}
g = lambda *v: ",".join("%g" % (round(x, 4) + 0.0) for x in v)
deg = lambda c, s: g(math.degrees(math.atan2(s, c)))

def read(d):
    """Yields (ref, flags, kind, style, colour, ends, owner, attribute, record without its 4-byte head)."""
    base = 0x100 + 4 * struct.unpack_from("<H", d, 0x100)[0]
    for ref in range(1, base + 1, 6):
        o = 0x108 + 4 * (ref - 1)
        if o + 24 > base + 4: break
        flags, kind, style, colour, ends, owner, _, _, at, _, attr = struct.unpack_from("<HHBBHHHHHHH", d, o)
        if at:                                              # 0: a free place in the table
            n, back = struct.unpack_from("<HH", d, base + 4 * at)
            if back != ref: raise ValueError("record of %d names %d" % (ref, back))
            yield ref, flags, kind, style, colour, ends, owner, attr, d[base + 4 * at + 4:base + 4 * (at + n)]

def curve(b, flags):
    """Points, and whether it has weights. Point, slope, 2 weights, [slope, point, slope, 2 weights] ..., slope, point. A linear spline has points only."""
    n = int(struct.unpack_from("<f", b, 8)[0])
    if flags >> 8 & 7 == 3: v = struct.unpack_from("<%df" % (n * 2 + 2), b, 16); return list(zip(v[::2], v[1::2])), False
    v = struct.unpack_from("<%df" % (n * 10 + 2), b, 16)
    p = list(zip(v[::2], v[1::2])); return [p[5 * i] for i in range(n + 1)], (p[2][0] != 1 or p[2][1] != 0)

def text(b):
    """0x21 is drawn as a degree sign; 0xff stands on both sides of the measured figure in a dimension."""
    return "".join("\u00b0" if c == 0x21 else chr(c) if c < 127 else "" if c == 255 else "\\x%02x" % c for c in b[36:] if c >= 32).rstrip()

def note(b):
    """x, y of the lower left corner of the first line, height, angle in degrees, text.
    What x, y of the record is, is in the flags: 0x00 left edge, 0x10 centre of the first character, 0x20 centre of the whole text; and 0 the text stands above it, 2 or 3 it is halfway up."""
    h, x, y, w = (struct.unpack_from("<f", b, o)[0] for o in (0, 8, 12, 16)); gap = struct.unpack_from("<f", b, 24)[0]
    a = struct.unpack_from("<h", b, 4)[0] / 10; how = b[6]; t = text(b); wide = lambda t: len(t) * (w + gap) - gap
    two = False; size = wide(t)
    if b[36] == 255:                                        # a dimension: "$" starts a second line, [a$b] is a tolerance at half the height
        main, _, tol = t.partition("["); lines = main.split("$"); two = len(lines) > 1
        size = max(map(wide, lines)) + (max(map(len, tol[:-1].split("$"))) * (w + gap) / 2 + gap / 2 if tol else 0)
    u = {0: 0, 1: w / 2, 2: size / 2}.get(how >> 4, 0); v = -h / 4 if two or not how & 15 else h / 2
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return x - u * c + v * s, y - u * s - v * c, h, a, t

def line(f):                                                # unit normal (a,b), ax+by=c, range along (b,-a)
    a, bb, c, t1, t2 = f[:5]; p = lambda t: (a * c + bb * t, bb * c - a * t)
    return "%s - %s" % (g(*p(t1)), g(*p(t2)))

def ends(e):
    n = lambda c: END.get(c, "end %d" % c)
    return "".join("  [%s at %s]" % (n(c), w) for c, w in ((e >> 8, "start"), (e & 255, "end")) if c)

def refs(b): return [r for r in struct.unpack("<%dH" % (len(b) // 2), b)[1:] if r]

def plot(d):
    """The plot data in the header, None if the drawing has none."""
    if not struct.unpack_from("<H", d, 0xAA)[0]: return None
    turn, x, y, scale, _, notes, high, wide = struct.unpack_from("<8f", d, 0xAE)
    return "plot data: lower right corner %s, %s wide, %s high, turned %s, scale %s, note scale %s" % (g(x, y), g(wide), g(high), g(math.degrees(turn)), g(scale), g(notes))

def listing(d):
    items = list(read(d)); own = {}
    for ref, fl, kind, st, col, e, owner, attr, b in items:          # names of views and details
        if kind == 3002:
            for i in range(0, len(b), 4): own[struct.unpack_from("<H", b, i + 2)[0]] = "view " + b[i:i+2].decode("latin1").strip()
    k = 0
    for r in items:
        if r[2] == 3007: k += 1; own[r[0]] = "detail %d" % k
    k = 0
    for r in items:
        if r[2] == 3099: k += 1; own[r[0]] = "symbol %d" % k
    for ref, fl, kind, st, col, e, owner, attr, b in items:
        f = struct.unpack("<%df" % (len(b) // 4), b[:len(b) // 4 * 4]); tail = ""; shown = fl & 0x2000; h = lambda o: struct.unpack_from("<H", b, o)[0]
        if kind == 1: t = "point  " + g(*f[:2])
        elif kind == 2: t = "line   " + line(f); tail = ends(e)
        elif kind == 3: t = "circle %s r %s  %s..%s deg" % (g(*f[:2]), g(f[2]), g(math.degrees(f[3])), g(math.degrees(f[4]))); tail = ends(e)
        elif kind == 15:
            p, bent = curve(b, fl); t = {1: "ellipse", 3: "polyline", 4: "conic"}.get(fl >> 8 & 7, "spline") + " through " + " ".join(g(*q) for q in p)
        elif kind == 21: n = int(f[0]); t = "multiline " + " ".join(g(f[1 + 2 * i], f[2 + 2 * i]) for i in range(n))
        elif kind == 1000:
            just = h(6) >> 8 & 7
            x, y, h_, a, s = note(b)
            t = "text   %s h %s angle %s  %r%s" % (g(x, y), g(h_), g(a), s, JUST.get(just, ""))
            if h(6) & 0x800: t += ", not scaled"
            if h(20): t += ", slant %s" % g(struct.unpack_from('<h', b, 20)[0] / 10)
        elif kind == 2000: t = "origin %s turned %s scale %s" % (g(*f[:2]), deg(f[2], f[3]), g(f[4])); shown = 1
        elif kind == 2001: t = "ditto  of %s at %s turned %s scale %s%s" % (own.get(h(22), "?"), g(*f[:2]), deg(f[2], f[3]), g(f[4]), FILL.get(st, "")); st = 0
        elif kind == 2002:                                  # symbols: which one is in the flags
            w = fl >> 8 & 15
            if w == 0: t = "symbol %s at %s turned %s scale %s%s" % (h(22), g(*f[:2]), deg(f[2], f[3]), g(f[4]), {1: ", mirrored in X"}.get(h(20), ", flip %d" % h(20) if h(20) else ""))
            elif w == 2: t = "delta at %s turned %s size %s" % (g(*f[:2]), deg(f[2], f[3]), g(f[4]))
            elif w == 3: t = "rivet at %s turned %s type %s" % (g(*f[:2]), deg(f[2], f[3]), g(f[4]))
            elif w == 4: t = "triangle at %s turned %s width %s" % (g(*f[:2]), deg(f[2], f[3]), g(f[4]))
            elif w == 5: t = "dot at %s r %s  %s..%s deg" % (g(*f[:2]), g(f[2]), g(math.degrees(f[3])), g(math.degrees(f[4])))
            elif w == 6: t = "rectangle " + " ".join(g(f[1 + 2 * i], f[2 + 2 * i]) for i in range(5))
            elif w == 7: t = "section arrow " + line(f); tail = ends(e)
            else: t = "symbol kind %d, %d bytes" % (w, len(b))
            t += FILL.get(st, ""); st = 0
        elif kind == 3001:
            if abs(f[4] - 1) < 1e-6: continue
            t = "%s units to the inch" % g(f[4]); shown = 1
        elif kind == 2004: t = "point grid at %s spacing %s" % (g(*f[2:4]), g(*f[6:8]))
        elif kind == 3008: t = "attribute %d %r" % (h(0), b[4:].decode("latin1").strip()); shown = 1
        elif kind == 3009:
            if any(r[2] == 3012 and ref in refs(r[8]) for r in items): t = "set name %r" % b[:20].decode("latin1").strip()
            else: t = "dimension value %s%s" % (g(abs(f[0])), ", out of scale" if f[0] < 0 else "")
            shown = 1
        elif kind == 3012: t = "set of elements " + " ".join(str(r) for r in refs(b)[1:]); shown = 1
        elif kind in (3015, 3016): t = "%sdimension, %s, of elements %s" % ("ISO " if kind == 3015 else "", DIM.get(fl >> 8 & 15, "type %d" % (fl >> 8 & 15)), " ".join(str(r) for r in refs(b))); shown = 1
        elif kind == 3018: t = "symbol, %s, of elements %s" % (SYMBOL.get(fl >> 8 & 15, "type %d" % (fl >> 8 & 15)), " ".join(str(r) for r in refs(b))); shown = 1
        elif 3000 <= kind <= 3100: continue                 # headers and view tables
        else: t = "kind %d, %d bytes" % (kind, len(b))
        yield "%-5d %-10s %s%s%s%s%s%s" % (ref, own.get(owner, owner), t, "" if not st else "  [%s]" % STYLE.get(st, "style %d" % st), tail,
                                  "" if not col or col == 127 else "  [colour %d]" % col, "" if shown else "  [hidden]", "  [attribute]" if attr and kind != 3008 else "")

if __name__ == "__main__":
    for name in sys.argv[1:]:
        with open(name, "rb") as h: d = h.read()
        print("##", name.split("/")[-1], d[0x18:0x2C].decode("latin1").strip())
        if d[0x3C:0x76].strip(): print("title", d[0x3C:0x76].decode("latin1").strip())
        if plot(d): print(plot(d))
        for line_ in listing(d): print(line_)
