#!/usr/bin/env python3
"""read_mc.py FILE... : list the elements of Micro CADAM 1.3C drawings (MC0nnnnn.XXX). See format.md."""
import math, struct, sys
STYLE = {0: "solid", 1: "solid, light", 2: "solid, heavy", 4: "dash", 5: "centre line, light"}
g = lambda *v: ",".join("%g" % (round(x, 4) + 0.0) for x in v)

def read(d):
    """Yields (ref, flags, kind, style, colour, owner, record without its 4-byte head)."""
    base = struct.unpack_from("<H", d, 0x100)[0]
    base = 0x100 + 4 * base
    for ref in range(1, base + 1, 6):
        o = 0x108 + 4 * (ref - 1)
        if o + 24 > base + 4: break
        flags, kind, style, colour, _, owner, _, _, at = struct.unpack_from("<HHBBHHHHH", d, o)
        if at:                                              # 0: a free place in the table
            n, back = struct.unpack_from("<HH", d, base + 4 * at)
            if back != ref: raise ValueError("record of %d names %d" % (ref, back))
            yield ref, flags, kind, style, colour, owner, d[base + 4 * at + 4:base + 4 * (at + n)]

def curve(b):
    """Points and slopes: point, slope, 2 weights, [slope, point, slope, 2 weights] ..., slope, point."""
    n = int(struct.unpack_from("<f", b, 8)[0]); v = struct.unpack_from("<%df" % (n * 10 + 2), b, 16)
    p = list(zip(v[::2], v[1::2])); return [p[5 * i] for i in range(n + 1)], (p[2][0] != 1 or p[2][1] != 0)

def text(b):
    return "".join(chr(c) for c in b[36:] if 32 <= c < 127).rstrip()

def listing(d):
    items = list(read(d)); own = {}
    for ref, fl, kind, st, col, owner, b in items:          # names of views and details
        if kind == 3002:
            for i in range(0, len(b), 4): own[struct.unpack_from("<H", b, i + 2)[0]] = "view " + b[i:i+2].decode("latin1").strip()
    k = 0
    for r in items:
        if r[2] == 3007: k += 1; own[r[0]] = "detail %d" % k
    for ref, fl, kind, st, col, owner, b in items:
        f = struct.unpack("<%df" % (len(b) // 4), b[:len(b) // 4 * 4])
        if kind == 1: t = "point  " + g(*f[:2])
        elif kind == 2:                                     # unit normal (a,b), ax+by=c, range along (b,-a)
            a, bb, c, t1, t2 = f[:5]; p = lambda t: (a * c + bb * t, bb * c - a * t)
            t = "line   %s - %s" % (g(*p(t1)), g(*p(t2)))
        elif kind == 3: t = "circle %s r %s  %s..%s deg" % (g(*f[:2]), g(f[2]), g(math.degrees(f[3])), g(math.degrees(f[4])))
        elif kind == 15:
            p, bent = curve(b); t = ("curve with weights" if bent else "spline") + " through " + " ".join(g(*q) for q in p)
        elif kind == 1000: t = "text   %s h %s angle %s  %r" % (g(f[2] - f[4] / 2, f[3] - f[0] / 2), g(f[0]), g(math.degrees(f[5])), text(b))
        elif kind == 2000: t = "origin %s turned %s scale %s" % (g(*f[:2]), g(math.degrees(math.atan2(f[3], f[2]))), g(f[4]))
        elif kind == 2001: t = "ditto  of %s at %s turned %s scale %s%s" % (own.get(struct.unpack_from("<H", b, 22)[0], "?"), g(*f[:2]), g(math.degrees(math.atan2(f[3], f[2]))), g(f[4]), {2: ", hatched 45", 3: ", hatched 135"}.get(st, "")); st = 0
        elif kind == 3009: t = "dimension value %s" % g(f[0])
        elif 3000 <= kind <= 3100: continue                 # headers, view tables, lists of a dimension's parts
        else: t = "kind %d, %d bytes" % (kind, len(b))
        yield "%-10s %s%s%s%s" % (own.get(owner, owner), t, "" if not st else "  [%s]" % STYLE.get(st, "style %d" % st),
                                  "" if not col else "  [colour %d]" % col, "" if fl & 0x2000 or kind in (2000, 3009) else "  [hidden]")

if __name__ == "__main__":
    for name in sys.argv[1:]:
        with open(name, "rb") as h: d = h.read()
        print("##", name.split("/")[-1], d[0x18:0x2C].decode("latin1").strip())
        for line in listing(d): print(line)
