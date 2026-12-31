#!/usr/bin/env python3
"""read_mcad.py [--export] FILE.mcd|FILE.bin ... : list what is in a MiniCad+ 1.0 drawing (data fork or MacBinary).
Lengths are in the drawing's own unit (inches, mm ...), X right, Y up, from the page centre. See format.md.
With --export it checks each drawing against NAME-export.txt beside it (the program's own Export > Text)."""
import struct, sys, re, os
TYPES = {2: "line", 3: "rect", 4: "oval", 5: "polygon", 6: "arc", 7: "dimension text", 8: "freehand", 10: "text", 11: "group",
         12: "quarter arc", 13: "round rect", 15: "symbol placed", 16: "symbol", 17: "locus", 18: "worksheet", 24: "extrusion", 25: "3D polygon",
         22: "picture", 31: "layer", 33: "name list", 34: "sweep", 35: "class list", 38: "multiple extrusion", 40: "mesh", 41: "mesh face", 42: "wire frame", 43: "saved view"}
FACES = ((1, "bold"), (2, "italic"), (4, "underline"), (8, "outline"), (16, "shadow"))
# worksheet formulas: one byte a token
TOKENS = {0x0C: " ", 0x17: "+", 0x18: "-", 0x19: "*", 0x1A: "/", 0x1B: "\u00f7", 0x1C: "div", 0x1D: "mod", 0x1E: "**", 0x1F: "^", 0x20: "=", 0x21: "\u2260", 0x22: "<",
          0x23: "\u2264", 0x24: "<=", 0x25: ">", 0x26: "\u2265", 0x27: ">=", 0x28: "and", 0x29: "&", 0x2A: "or", 0x2B: "|", 0x2C: "not", 0x2D: "\u00ac", 0x2E: "(", 0x2F: ")",
          0x30: ",", 0x31: ".", 0x32: ":", 0x33: "'", 0x34: "true", 0x35: "false", 0x36: "pi", 0x37: "\u03c0", 0x38: "e", 0x39: "sin", 0x3A: "cos", 0x3B: "tan",
          0x3C: "asin", 0x3D: "acos", 0x3E: "atan", 0x3F: "log", 0x40: "ln", 0x41: "exp", 0x42: "sqrt", 0x43: "\u221a", 0x44: "sum", 0x45: "average", 0x46: "int",
          0x47: "round", 0x48: "d2r", 0x49: "r2d", 0x4A: "min", 0x4B: "max"}
OBJECT_FUNCTIONS = " width height depth xcenter ycenter topbound leftbound botbound rightbound area perim length angle volume srfcarea count".split(" ")
CRITERIA = " class name foreColor backColor fPattern layerName lineWeight lineStyle kind symName symField1 symField2 symField3 symField4".split(" ")

def data_fork(b):
    if len(b) > 128 and b[0] == 0 and b[65:69] == b"CAD+":
        return b[128:128 + struct.unpack(">I", b[83:87])[0]]
    return b

def ext(b):                              # 80-bit Mac extended
    e, m = struct.unpack(">HQ", b[:10])
    if e & 0x7FFF == 0x7FFF: return float("nan")
    return (-1 if e & 0x8000 else 1) * m * 2.0 ** ((e & 0x7FFF) - 16446) if m else 0.0

def u16(b, a): return struct.unpack(">H", b[a:a+2])[0]
def i16(b, a): return struct.unpack(">h", b[a:a+2])[0]
def i32(b, a, k=1): return struct.unpack(">%di" % k, b[a:a+4*k])
def pstr(b): return b[1:1 + b[0]].decode("mac_roman")

def colour(i):
    """Index into the Macintosh's own 256 colours, as (red, green, blue) 0-255."""
    if i == 255: return (0, 0, 0)
    if i < 215: return tuple(255 - 51 * k for k in (i // 36, i // 6 % 6, i % 6))
    v = (0xEE, 0xDD, 0xBB, 0xAA, 0x88, 0x77, 0x55, 0x44, 0x22, 0x11)[(i - 215) % 10]
    return ((v, 0, 0), (0, v, 0), (0, 0, v), (v, v, v))[(i - 215) // 10]

def header(d):
    y, x = i32(d, 566, 2); step = i32(d, 454)[0]
    return {"unit": pstr(d[470:]), "steps_per_unit": step, "units_per_inch": ext(d[460:470]), "accuracy": i32(d, 560)[0],
            "origin_xy": (x / step, y / step), "pages_across_down": (u16(d, 292), u16(d, 294)), "page_left_top_right_bottom_pt": tuple(struct.unpack(">4h", d[60:68])[k] for k in (1, 0, 3, 2)), "snaps": tuple(d[148:153]), "view": [round(x / 2**30, 5) for x in i32(d, 642, 12)], "pen_grid": i32(d, 574)[0] / step}

def start(d):
    """Offset of the first record, the class list."""
    for i in (2072, *range(2000, 2300, 2)):
        if i + 14 <= len(d) and u16(d, i + 12) == 35 and i32(d, i)[0] == 20 + 22 * (u16(d, i + 18) + 1): return i
    raise ValueError("no class list")

def digits(b):                           # number in a formula: one byte a digit, 31 = decimal point
    return "".join("." if c == 0x31 else "-" if c == 0x18 else str(c) for c in b)

def formula(t, row, col):
    """Tokens of a worksheet formula as text; row and col of its own cell, because references are stored as distances."""
    o, i = "", 0
    while i < len(t):
        c = t[i]; i += 1
        if c in TOKENS: o += TOKENS[c]
        elif c == 0x10: dc, dr = i16(t, i), i16(t, i + 2); i += 4; o += "%s%d" % (chr(65 + col + dc), row + dr + 1)
        elif c == 0x14: o += OBJECT_FUNCTIONS[t[i]]; i += 1
        elif c == 0x15: o += CRITERIA[t[i]]; i += 1
        elif c in (0x0E, 0x0F): j = t.index(0x0B, i); o += digits(t[i:j]); i = j + 1
        elif c == 0x16: j = t.index(0x0B, i); o += t[i:j].decode("mac_roman"); i = j + 1
        else: o += "<%02x>" % c
    return o

def cells(r):
    """Yields (cell, dict). Column headings come first (width in 1/72 inch), then row headings, then the cells row by row."""
    cols, rows = struct.unpack(">HH", r[46:50]); first = i32(r, 50)[0]; ends = i32(r, 50, (first - 50) // 4)
    for i in range(1 + cols + rows, len(ends)):
        c = r[ends[i-1]:ends[i]]; row, col = divmod(i - 1 - cols - rows, cols)
        if len(c) < 32: continue
        v = {"font": u16(c, 2), "size": u16(c, 4), "face": c[6], "borders": [w for b, w in ((1, "top"), (2, "left"), (4, "bottom"), (8, "right")) if c[7] & b], "format": c[10], "decimals": c[11], "align": c[0], "head_tail": (pstr(c[12:20]), pstr(c[20:28]))}
        if c[28] == 0: v["text"] = pstr(c[32:])
        else:
            if c[30] == 1: v["value"] = bool(c[31])
            elif c[30] == 0: v["value"] = ext(c[32:])
            else: v["error"] = c[31]
            t = c[43:43 + c[42]]; v["typed"] = ("=" + formula(t, row, col)) if c[28] == 1 else formula(t, row, col)
        yield "%s%d" % (chr(65 + col), row + 1), v

def objects(d):
    pos, per, unit = start(d), float(i32(d, 454)[0]), ext(d[460:470]); names, classes, last = {}, {}, None; flat = lambda p: sorted(p)
    while pos + 14 <= len(d):
        n = i32(d, pos)[0]; r = d[pos:pos+n]
        if n < 22 or len(r) != n: raise ValueError("bad record at %d" % pos)
        typ = u16(r, 12); extra = 0; o = {"at": pos, "type": TYPES.get(typ, "type %d" % typ)}
        q = lambda a, k=1: [round(x / per, 4) for x in i32(r, a, k)]
        if n == 22 and typ == 0: o["type"] = "end of list"
        elif typ == 35:
            classes = {i: pstr(r[20 + 22 * i:]) for i in range(u16(r, 18) + 1)}; o["names"] = list(classes.values()); o["shown"] = {v: {0: "yes", 1: "without fill", 255: "hidden"}.get(d[1806 + i], d[1806 + i]) for i, v in classes.items()}
        elif typ == 33:
            names = {i: pstr(r[24 + 26 * i:]) for i in range(u16(r, 18) + 1)}; o["names"] = [v for i, v in names.items() if i]
        elif typ == 31:
            o.update(name=pstr(r[54:]), visible=u16(r, 76) != 0xFFFF, grey=u16(r, 76) == 2, mode=u16(r, 86), scale=ext(r[104:]), units_per_inch=unit)
        elif typ == 43: o["name"] = pstr(r[26:]) if n > 26 else None
        elif n < 42 and typ != 17: o["bytes"] = n
        else:
            o["name"] = names.get(u16(r, 14)) if u16(r, 14) else None; o["class"] = classes.get(r[16], r[16])
            if r[17] & 0x80: o["locked"] = True
            pat = struct.unpack("b", r[18:19])[0]; o["pen"] = r[19]; o["penpat" if pat >= 0 else "dash"] = abs(pat); o["fill"] = u16(r, 24)
            o["fill_fore"], o["fill_back"], o["pen_fore"], o["pen_back"] = map(colour, r[20:24])
            if typ == 17: o["at_xy"] = tuple(q(26, 2)[::-1])
            elif typ == 2: y1, x1, y2, x2 = q(26, 4); o["from_xy"], o["to_xy"] = (x1, y1), (x2, y2)
            elif typ != 42: t, l, b, rt = q(26, 4); o["left_top_right_bottom"] = (l, t, rt, b)
            if typ == 2: o["arrow"] = r[43]
            if typ in (5, 8):
                f = r[43]; v = q(46, 2 * u16(r, 44)); o["closed"] = bool(f & 1); o["smooth"] = {0x80: "bezier", 0xC0: "cubic"}.get(f & 0xC0); o["xy"] = list(zip(v[1::2], v[::2]))
            if typ == 6:                 # stored clockwise from 12 o'clock, whole degrees
                a, s = u16(r, 44), u16(r, 46); o["start_angle"], o["arc_angle"] = (90 - a - s) % 360, s
            if typ == 12:                # start and sweep as the text export has them; the box holds the quarter itself
                k = u16(r, 44); o["start_angle"], o["arc_angle"] = 90 * (k - 1), 90; w, h = rt - l, t - b
                o["full_oval_box"] = [(l - w, t, rt, b - h), (l, t, rt + w, b - h), (l, t + h, rt + w, b), (l - w, t + h, rt, b)][(k - 1) % 4]
            if typ == 13: o["corner_h_w"] = tuple(q(42, 2))
            if typ in (7, 10):           # the string follows the record, padded to even length
                ln = u16(r, 46); extra = ln + (ln & 1)
                o.update(size=r[42], font=r[43], face=[w for b, w in FACES if r[44] & b], just=r[48], flip=r[49], angle=u16(r, 50), space=r[52], text=d[pos+n:pos+n+ln].decode("mac_roman"))
            if typ == 15: o["symbol"], o["insert_xyz"], o["matrix"] = names.get(u16(r, 44)), tuple(q(86, 3)), [round(x / 2**30, 5) for x in i32(r, 50, 9)]
            if typ == 16: o["name"] = pstr(r[56:])
            if typ == 18: o["cols_rows"] = (u16(r, 46), u16(r, 48)); o["cells"] = dict(cells(r))
            if typ in (24, 34, 38, 40): o["max_xyz"], o["min_xyz"] = tuple(q(50, 3)), tuple(q(62, 3))
            if typ in (24, 34, 38): o["matrix"], o["move"] = [round(x / 2**30, 5) for x in i32(r, 74, 9)], tuple(q(110, 3))
            if typ in (24, 38): o["from_z"], o["to_z"] = q(124, 2)
            if typ == 34: o["pitch"] = q(132)[0]; o["segment_angle"], o["start_angle"], o["arc_angle"] = ext(r[136:]), ext(r[146:]), ext(r[156:])
            if typ == 25: v = q(74, 3 * u16(r, 44)); o["xyz"] = list(zip(v[::3], v[1::3], v[2::3]))
            if typ == 40: o["xyz"] = [tuple(q(76 + 14 * k, 3)) for k in range(u16(r, 74))]
            if typ == 41: o["points"] = [u16(r, 74 + 2 * k) for k in range(u16(r, 44))]
            if typ == 42:                # one row of points for each corner of the profile
                a, b = u16(r, 28), u16(r, 30); v = q(32, 3 * a * b); p = list(zip(v[::3], v[1::3], v[2::3])); o = {"at": pos, "type": o["type"], "rows": [p[k*b:k*b+b] for k in range(a)]}
        if typ == 5 and last and last["type"] == "rect" and flat(o["xy"]) == flat([(last["left_top_right_bottom"][i], last["left_top_right_bottom"][j]) for i, j in ((0, 1), (2, 1), (2, 3), (0, 3))]) and "in_symbol" in names:
            o["type"] = "outline of the rect before"        # kept in a symbol that is placed turned or mirrored
        if typ == 16: names["in_symbol"] = True
        if n == 22 and typ == 0: names.pop("in_symbol", None)
        yield o
        last = o; pos += n + extra

def length(s, unit):
    """A length as the text export writes it: -2 825/2048", 1'-6", 25.4000mm."""
    m = re.match(r"^(-?[\d.]+)[a-zA-Z]+$", s)
    if m: return float(m[1])
    s = s.strip(); neg = s.startswith("-"); s = s.lstrip("-"); t = 0.0
    if "'" in s: f, s = s.split("'", 1); t = 12 * sum(float(eval(p, {})) for p in f.split()); s = s.lstrip("- ")
    s = s.rstrip('"'); t += sum(float(eval(p, {})) for p in s.split())
    return -t if neg else t

def check(f):
    """Compare shapes, lines and cells with the program's own text export. Returns a list of differences."""
    with open(f, "rb") as h: d = data_fork(h.read())
    with open(f[:-4] + "-export.txt", "rb") as h: t = h.read().decode("mac_roman").replace("\r", "\n")
    ob = list(objects(d)); bad = []; unit = 1
    num = lambda s: [length(p, unit) for p in s.split(",")]
    def cmp(what, a, b, tol=.002):
        if len(a) != len(b) or any(abs(x - y) > tol + abs(y) * 1e-4 for p, q in zip(sorted(a), sorted(b)) for x, y in zip(p, q)): bad.append("%s: file %s, export %s" % (what, a[:3], b[:3]))
    # worksheets in 'mm' and so on export lengths with the unit mark
    rects = [num(m) for m in re.findall(r"^Rect\((.*)\);", t, re.M)]
    if "BeginMXtrd" in t: rects = []     # a multiple extrusion keeps its outlines only as the points of its wire frame
    cmp("Rect", [list(o["left_top_right_bottom"]) for o in ob if o["type"] == "rect"], rects)
    cmp("Oval", [list(o["left_top_right_bottom"]) for o in ob if o["type"] == "oval"], [num(m) for m in re.findall(r"^Oval\((.*)\);", t, re.M)])
    a = [m.split(",#") for m in re.findall(r"^Arc\((.*)\);", t, re.M)]; deg = lambda s: float(re.match(r"-?\d+", s)[0])
    cmp("Arc", [list(o["left_top_right_bottom"]) + [o["start_angle"], o["arc_angle"]] for o in ob if o["type"] == "arc"] + [list(o["full_oval_box"]) + [o["start_angle"], 90] for o in ob if o["type"] == "quarter arc"], [num(x[0]) + [deg(x[1]) % 360, deg(x[2])] for x in a])
    ln = re.findall(r"^MoveTo\((.*)\);\nLineTo\((.*)\);", t, re.M)
    cmp("Line", [sorted([o["from_xy"], o["to_xy"]]) and list(min(o["from_xy"], o["to_xy"]) + max(o["from_xy"], o["to_xy"])) for o in ob if o["type"] == "line"],
        [list(min(tuple(num(a)), tuple(num(b))) + max(tuple(num(a)), tuple(num(b)))) for a, b in ln])
    po = [[num(l.rstrip(",")) for l in m.strip().split("\n")] for m in re.findall(r"^Poly\(\n(.*?)\);", t, re.M | re.S)]
    cmp("Poly", [[c for p in o["xy"] for c in p] for o in ob if o["type"] in ("polygon", "freehand")], [[c for p in x for c in p] for x in po])
    cmp("Extrude", [[o["from_z"], o["to_z"]] for o in ob if "from_z" in o], [num(m) for m in re.findall(r"^BeginM?Xtrd\((.*)\);", t, re.M)])
    tx = [m.replace("''", "'") for m in re.findall(r"^BeginText;\n'(.*?)'\nEndText;", t, re.M | re.S)]; mine = [o["text"].replace("\r", "\n") for o in ob if o["type"] == "text"]
    if sorted(tx) != sorted(mine): bad.append("Text: file %r, export %r" % (mine, tx))
    ce = {"%s%s" % (chr(64 + int(c)), r): v.replace("''", "'") for r, c, v in re.findall(r"^LoadCell\((\d+),(\d+),'(.*)'\);", t, re.M) if v}
    if ce:
        my = {}
        for o in ob: my.update({k: v.get("text", v.get("typed")) for k, v in o.get("cells", {}).items()})
        for k in sorted(set(ce) | set(my)):
            if (ce.get(k) or "").lower() != (my.get(k) or "").lower(): bad.append("Cell %s: file %r, export %r" % (k, my.get(k), ce.get(k)))
    for rgb, key in (("FillFore", "fill_fore"), ("PenFore", "pen_fore"), ("FillBack", "fill_back"), ("PenBack", "pen_back")):
        e = {tuple(round(int(v) / 257) for v in m) for m in re.findall(r"^%s\((\d+),(\d+),(\d+)\);" % rgb, t, re.M)}; m = {o[key] for o in ob if key in o and o["type"] not in ("group", "symbol")}
        if m - e: bad.append("%s: file %s, export %s" % (rgb, m, e))
    return bad

if __name__ == "__main__":
    a = sys.argv[1:]; n = 0
    if a[:1] == ["--export"]:
        for f in a[1:]:
            try: b = check(f)
            except Exception as e: b = ["%s: %s" % (type(e).__name__, e)]
            n += bool(b)
            if b: print(os.path.basename(f), *b, sep="\n   ")
        print("%d drawings, %d differ from the program's own export" % (len(a) - 1, n)); sys.exit(bool(n))
    for f in a:
        with open(f, "rb") as h: d = data_fork(h.read())
        print(os.path.basename(f), len(d), "bytes", header(d))
        try:
            for o in objects(d): print("  ", o)
        except ValueError as e: print("   stopped:", e)
