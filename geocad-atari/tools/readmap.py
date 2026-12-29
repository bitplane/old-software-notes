#!/usr/bin/env python3
"""Print the settings in a GeoCAD 1.0 .MAP file.  usage: readmap.py FILE.MAP ..."""
import struct, sys

TYPES = ["?", "Mercator", "Plattkarte", "Zylinder flächentreu", "Azimutal mittelabstandstreu", "Azimutal flächentreu",
         "Stereograph. Proj.", "Zentralprojektion", "Parallelprojektion", "Kegel mittelabstandstreu", "Kegel flächentreu",
         "Konform (Lambert)", "Hammer", "Mercator-Sanson", "Winkel", "Stab-Werner"]   # 1-4, 8-11 confirmed by saved maps; others = dialog order
OBJECTS = """Ozean Kontinent Staat Bundesstaat Bundesland Bezirk Küste Insel Staatsgrenze Landesgrenze Regierungsbezirk
Verwaltungsbezirk See Fluß Kanal Quelle Stadt Hauptstadt Autobahn Bundesstraße Hauptstraße Nebenstraße Weg Eisenbahn
Nebenstrecke Brücke Berg Höhenlinie Kirche Kloster Ruine Aussichtspunkt Textobjekt""".split()
CONT = ["Europa", "Afrika", "Asien", "USA", "Pazif. Inseln", "Grönland", "Australien", "Antarktis"]  # only bit 0 confirmed

for name in sys.argv[1:]:
    d = open(name, "rb").read()
    if len(d) != 4216 or d[:2] != b"\x34\x56":
        print(name, ": not a GeoCAD map"); continue
    w = lambda o: struct.unpack(">h", d[o:o + 2])[0]
    fx = lambda o: round(struct.unpack(">i", d[o:o + 4])[0] / 65536, 4)
    t = w(2)
    mask = d[0x57]
    print(f"{name}: projection {t} {TYPES[t] if 0 < t < 16 else '?'}")
    print("  continents:", "all" if mask == 0xff else ", ".join(c for i, c in enumerate(CONT) if mask >> i & 1) or "none")
    print(f"  filter {w(0x58)}  rotation {w(0x8a)}° {w(0x8c)}'")
    for label, o in (("latitude lines", 0x8e), ("longitude lines", 0x96)):
        print(f"  {label}: {'on' if w(o) else 'off'}, {'automatic' if w(o + 2) else 'fixed'}, {w(o + 4)}° {w(o + 6)}'")
    print("  equator %s, tropics %s, polar circles %s" % tuple("on" if w(o) else "off" for o in (0x9e, 0xa0, 0xa2)))
    print(f"  section corners (16.16): ({fx(0x72)}, {fx(0x76)}) - ({fx(0x7e)}, {fx(0x82)})")
    on = [n for i, n in enumerate(OBJECTS) if w(0xb8 + 84 * i) & 1]
    print("  objects on:", " ".join(on) or "none")
