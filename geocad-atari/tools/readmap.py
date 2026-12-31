#!/usr/bin/env python3
"""Read the files that GeoCAD 1.0 (Atari ST) writes: .MAP settings and .IMG raster pictures.
usage: readmap.py FILE.MAP|FILE.IMG ...   (IMG: add -p to write FILE.png beside it)"""
import struct, sys, zlib

TYPES = ["?", "Mercator", "Plattkarte", "Zylinder flächentreu", "Azimutal mittelabstandstreu", "Azimutal flächentreu",
         "Stereograph. Proj.", "Zentralprojektion", "Parallelprojektion", "Kegel mittelabstandstreu",
         "Kegel flächentreu", "Konform (Lambert)", "Hammer", "Mercator-Sanson", "Winkel", "Stab-Werner"]
OBJECTS = """Ozean Kontinent Staat Bundesstaat Bundesland Bezirk Küste Insel Staatsgrenze Landesgrenze Regierungsbezirk
Verwaltungsbezirk See Fluß Kanal Quelle Stadt Hauptstadt Autobahn Bundesstraße Hauptstraße Nebenstraße Weg Eisenbahn
Nebenstrecke Brücke Berg Höhenlinie Kirche Kloster Ruine Aussichtspunkt Textobjekt""".split()
CONT = ["Europa", "Afrika", "Asien", "USA", "Pazif. Inseln", "Australien", "Grönland", "Antarktis"]  # bit 0..7
SYMBOLS = ["leer", "Kreis", "Dreieck", "Quadrat", "Raute", "Stern", "Ruine", "Kirche"]  # 1, 2, 5 seen
MODES = {1: "repl.", 2: "transp.", 3: "xor", 4: "invers"}
# the 18 words at the start of an object record
FIELDS = ("flags", "line", "width", "colour", "symbol", "symsize", "w6", "symfrom", "patcolour", "interior", "style",
          "w11", "patfrom", "mode", "textcolour", "textsize", "w16", "textfrom")


def read_map(d):
    if len(d) != 4216 or d[:2] != b"\x34\x56":
        raise ValueError("not a GeoCAD map")
    w = lambda o: struct.unpack(">h", d[o:o + 2])[0]
    u = lambda o: struct.unpack(">H", d[o:o + 2])[0]
    fx = lambda o: round(struct.unpack(">i", d[o:o + 4])[0] / 65536, 4)
    m = {"projection": w(2), "user": d[4:0x44].split(b"\0")[0].decode("latin1"), "stamp": d[0x44:0x4c].hex(),
         "continents": d[0x57], "filter": w(0x58), "centre": (fx(0x66), fx(0x6a)),
         "section": (fx(0x72), fx(0x76), fx(0x7e), fx(0x82)), "rotation": (w(0x8a), w(0x8c)),
         "lat": {"draw": w(0x8e), "auto": w(0x90), "step": (w(0x92), w(0x94))},
         "lon": {"draw": w(0x96), "auto": w(0x98), "step": (w(0x9a), w(0x9c))},
         "equator": w(0x9e), "polar": w(0xa0), "tropics": w(0xa2), "same_step": w(0xa4)}
    for n, o in (("grid_line", 0xa6), ("equator_line", 0xac), ("polar_line", 0xb2)):
        m[n] = {"line": u(o), "width": u(o + 2), "colour": u(o + 4)}
    m["objects"] = []
    for i in range(48):
        o = 0xb8 + 84 * i
        r = {k: u(o + 2 * j) for j, k in enumerate(FIELDS)}
        r["font"] = d[o + 36:o + 84].split(b"\0")[0].decode("latin1")
        m["objects"].append(r)
    return m


def show_map(m):
    t = m["projection"]
    print(f"  projection {t} {TYPES[t] if 0 < t < 16 else '?'}; user '{m['user']}'; save stamp {m['stamp']}")
    c = m["continents"]
    print("  continents:", "all" if c == 0xff else ", ".join(n for i, n in enumerate(CONT) if c >> i & 1) or "none")
    print(f"  filter {m['filter']}; rotation {m['rotation'][0]}° {m['rotation'][1]}'; centre {m['centre']};"
          f" section {m['section']}")
    for n in ("lat", "lon"):
        g = m[n]
        print(f"  {n} lines: draw {g['draw']}, automatic {g['auto']}, step {g['step'][0]}° {g['step'][1]}'")
    print(f"  equator {m['equator']}, tropics {m['tropics']}, polar circles {m['polar']}, lat/lon same step"
          f" {m['same_step']}")
    for n in ("grid_line", "equator_line", "polar_line"):
        s = m[n]
        print(f"  {n}: pattern {s['line']:04x}, width {s['width'] / 10} mm, colour {s['colour']}")
    shown = [i for i, r in enumerate(m["objects"]) if r["flags"] & 1]
    print("  objects shown:", " ".join(OBJECTS[i] if i < 33 else f"#{i}" for i in shown) or "none")
    for i in shown:
        r = m["objects"][i]
        f = r["flags"]
        sym = SYMBOLS[r["symbol"]] if r["symbol"] < 8 else r["symbol"]
        print(f"    {OBJECTS[i] if i < 33 else i}: flags {f:02x} (art {'Linie' if f & 2 else 'other'}, pattern {f >> 4 & 1},"
              f" text {f >> 5 & 1}, outline {f >> 6 & 1}); line {r['line']:04x} {r['width'] / 10} mm colour {r['colour']};"
              f" symbol {sym} {r['symsize'] / 10} mm from {r['symfrom']}; pattern colour {r['patcolour']} interior"
              f" {r['interior']} style {r['style']} from {r['patfrom']}; mode {MODES.get(r['mode'], r['mode'])};"
              f" text colour {r['textcolour']} {r['textsize']} pt from {r['textfrom']}, {r['font']}")


def read_img(d):
    """GEM raster: returns (planes, width, height, rows) with rows[y][plane] = bytes."""
    ver, hlen, planes, patlen, pw, ph, width, height = struct.unpack(">8H", d[:16])
    if ver != 1 or not 1 <= planes <= 8:
        raise ValueError("not a GEM IMG")
    line = (width + 7) // 8
    p, rows = hlen * 2, []
    while len(rows) < height and p < len(d):
        repeat = 1
        if d[p:p + 3] == b"\0\0\xff":
            repeat, p = d[p + 3], p + 4
        row = []
        for _ in range(planes):
            out = bytearray()
            while len(out) < line:
                c = d[p]
                p += 1
                if c == 0:                      # pattern run
                    n = d[p]
                    out += d[p + 1:p + 1 + patlen] * n
                    p += 1 + patlen
                elif c == 0x80:                 # literal bytes
                    n = d[p]
                    out += d[p + 1:p + 1 + n]
                    p += 1 + n
                else:                           # solid run
                    out += bytes([0xff if c & 0x80 else 0]) * (c & 0x7f)
            row.append(bytes(out[:line]))
        rows += [row] * repeat
    return planes, width, height, rows[:height]


def write_png(path, planes, width, height, rows):
    """Grey PNG; colour index 0 white, the highest index black (enough to see the drawing)."""
    top = (1 << planes) - 1
    raw = bytearray()
    for row in rows:
        raw.append(0)
        for x in range(width):
            v = sum((row[b][x >> 3] >> (7 - (x & 7)) & 1) << b for b in range(planes))
            raw.append(255 - 255 * v // top)
    chunk = lambda t, b: struct.pack(">I", len(b)) + t + b + struct.pack(">I", zlib.crc32(t + b))
    open(path, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0))
                           + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))


if __name__ == "__main__":
    png = "-p" in sys.argv
    for name in (a for a in sys.argv[1:] if a != "-p"):
        data = open(name, "rb").read()
        print(name)
        try:
            if name.upper().endswith(".IMG"):
                planes, width, height, rows = read_img(data)
                ink = sum(bin(b).count("1") for r in rows for pl in r for b in pl)
                print(f"  GEM IMG {width} x {height}, {planes} plane(s), {len(rows)} rows, {ink} bits set")
                if png:
                    write_png(name[:-4] + ".png", planes, width, height, rows)
            else:
                show_map(read_map(data))
        except (ValueError, IndexError) as e:
            print("  ", e)
