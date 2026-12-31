#!/usr/bin/env python3
"""Check readmap.py over testdata/fine against what was set in the dialogs, and write the README table.
usage: checkfine.py FINE_DIR [--table]"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from readmap import read_map

fine = sys.argv[1]
load = lambda n: read_map(open(os.path.join(fine, n + ".MAP"), "rb").read())
K = 6                                   # object record of Küste


def obj(**kv):
    return {("objects", K, k): v for k, v in kv.items()}


# file: (base, what was set, {field path: expected value})
T = {
    "W0": (None, "new map: Mercator, all continents, graticule automatic, only Küste and Insel ticked", {
        ("projection",): 1, ("continents",): 0xff, ("rotation",): (0, 0), ("filter",): 0}),
    "W0COPY": ("W0", "W0 loaded and saved again, nothing changed", {}),
}
for num, name in ((2, "PLAT"), (3, "ZYFL"), (4, "AZMA"), (5, "AZFL"), (6, "STER"), (7, "ZENT"), (8, "PARA"),
                  (9, "KEGM"), (10, "KEGF"), (11, "LAMB"), (12, "HAMM"), (13, "SANS"), (14, "WINK"), (15, "STAB")):
    names = {2: "Plattkarte", 3: "Zylinder flächentreu", 4: "Azimutal mittelabstandstreu", 5: "Azimutal flächentreu",
             6: "Stereographische", 7: "Zentralprojektion", 8: "Parallelprojektion", 9: "Kegel mittelabstandstreu",
             10: "Kegel flächentreu", 11: "Konform (Lambert)", 12: "Hammer", 13: "Mercator-Sanson", 14: "Winkel",
             15: "Stab-Werner"}
    T[f"PR{num:02d}{name}"] = ("W0", f"Typ: {names[num]}", {("projection",): num})
for name, bit, label in (("KOEUROP", 0, "Europa"), ("KOAFRIK", 1, "Afrika"), ("KOASIEN", 2, "Asien"), ("KOUSA", 3, "USA"),
                         ("KOPAZIF", 4, "Pazif. Inseln"), ("KOAUSTR", 5, "Australien"), ("KOGROEN", 6, "Grönland"),
                         ("KOANTAR", 7, "Antarktis")):
    T[name] = ("W0", f"Kontinente: only {label}", {("continents",): 1 << bit})
T["KOEUAF"] = ("W0", "Kontinente: Europa and Afrika", {("continents",): 3})
T["ROT4500"] = ("W0", "Drehung 45° 00'", {("rotation",): (45, 0)})
T["ROT4530"] = ("W0", "Drehung 45° 30'", {("rotation",): (45, 30)})
T["ROT5935"] = ("W0", "Drehung: 359 Tab 59 typed; the two-digit fields took it as 59° 35'", {("rotation",): (59, 35)})
T.update({
    "GRBAUS": ("W0", "Breitengrade 'zeichnen' off", {("lat", "draw"): 0}),
    "GRLAUS": ("W0", "Längengrade 'zeichnen' off", {("lon", "draw"): 0}),
    "GRB1000": ("W0", "Breitengrade fest 10° 00'", {("lat", "auto"): 0, ("lat", "step"): (10, 0)}),
    "GRB1030": ("W0", "Breitengrade fest 10° 30'", {("lat", "auto"): 0, ("lat", "step"): (10, 30)}),
    "GRL2000": ("W0", "Längengrade fest 20° 00'", {("lon", "auto"): 0, ("lon", "step"): (20, 0)}),
    "GRGLEICH": ("W0", "'Längen/Breiten gleich' on", {("same_step",): 1}),
    "GROAEQU": ("W0", "Äquator off", {("equator",): 0}),
    "GROWEND": ("W0", "Wendekreise (tropics) off", {("tropics",): 0}),
    "GROPOL": ("W0", "Polarkreise off", {("polar",): 0}),
    "GRSHEET": ("W0", "sheet size set to another fixed size before saving: not stored in the file", {}),
    "NLTYP": ("W0", "Netzlinien Typ: dashed", {("grid_line", "line"): 0x0f0f}),
    "NLFARB1": ("W0", "Netzlinien Farbe: pop-up column 2, row 1", {("grid_line", "colour"): 8}),
    "NLFARB2": ("W0", "Netzlinien Farbe: pop-up column 1, row 2", {("grid_line", "colour"): 1}),
    "NLDICK": ("W0", "Netzlinien Dicke 0,5 mm", {("grid_line", "width"): 5}),
    "AETYP": ("W0", "Äquator Typ: dashed", {("equator_line", "line"): 0x0f0f}),
    "PWTYP": ("W0", "Polar_/Wendekr. Typ: dashed", {("polar_line", "line"): 0x0f0f}),
    "I0": (None, "coasts and islands, a section round the British Isles (testdata/INSELN.MAP saved again)", {
        ("projection",): 1}),
    "KULINIE": ("I0", "Küste Linie: dashed", obj(line=0x0f0f)),
    "KUFARB1": ("I0", "Küste line Farbe: pop-up column 2, row 1", obj(colour=8)),
    "KUFARB2": ("I0", "Küste line Farbe: pop-up column 1, row 2", obj(colour=1)),
    "KUDICK": ("I0", "Küste Dicke 0,7 mm", obj(width=7)),
    "KUTRANS": ("I0", "Küste Modus: transp.", obj(mode=2)),
    "KUXOR": ("I0", "Küste Modus: xor", obj(mode=3)),
    "KUINVERS": ("I0", "Küste Modus: invers", obj(mode=4)),
    "KUUMRAND": ("I0", "Küste 'Umrandung ein'", obj(flags=0x43)),
    "KUART": ("I0", "Küste Art: Symbol", obj(flags=0x01)),
    "KUTEXT": ("I0", "Küste 'Text ein'", obj(flags=0x23)),
    "KUKREIS": ("I0", "Küste Symbol: Kreis", obj(symbol=1)),
    "KUSTERN": ("I0", "Küste Symbol: Stern", obj(symbol=5)),
    "KUMUSTER": ("I0", "Küste Muster: a fill pattern from the pop-up", obj(flags=0x13, interior=2, style=1)),
    "KUSYMAB": ("I0", "Küste Symbol 'ab Größe' 5", obj(symfrom=5)),
    "KUTXTAB": ("I0", "Küste Text 'ab Größe' 7", obj(textfrom=7)),
    "KUMUSAB": ("I0", "Küste Muster 'ab Größe' 9", obj(patfrom=9)),
    "KUTXTF": ("I0", "Küste Text Farbe: pop-up column 1, row 2", obj(textcolour=1)),
    "KUSYMMM": ("I0", "Küste symbol 'Größe' 3,5 mm", obj(symsize=35)),
    "KUTXTGR": ("I0", "Küste text 'Größe' 12 Punkt", obj(textsize=12)),
    "KUMUFARB": ("I0", "Küste Muster Farbe: pop-up column 2, row 3", obj(patcolour=10)),
    "HPAZIM1": ("PR04AZMA", "Hauptpunkt moved by a press on the sheet (first place)", {
        ("centre",): (-2.5682, -0.0323), ("lat", "step"): (18, 0)}),
    "HPAZIM2": ("PR04AZMA", "Hauptpunkt moved by a press on the sheet (second place)", {
        ("centre",): (-1.9038, -0.0388), ("lat", "step"): (18, 0)}),
    "OBJALL": ("W0", "Objekte: ALLE (every named kind ticked but Ozean, which stayed off)", {("objects", 0, "flags"): 0}),
    "OBJNONE": ("W0", "Objekte: KEINE ticked", {("objects", 6, "flags"): 2, ("objects", 7, "flags"): 2}),
    "MIXALL": ("PR08PARA", "Parallelprojektion, Europa and Afrika, Drehung 15° 30', Breitengrade fest 10°, grid line"
               " 0,3 mm, Küste 0,5 mm", {("continents",): 3, ("rotation",): (15, 30), ("lat", "auto"): 0,
                                          ("lat", "step"): (10, 0), ("grid_line", "width"): 3, ("objects", 6, "width"): 5}),
})


def get(m, path):
    for p in path:
        m = m[p]
    return m


def diffs(a, b, path=()):
    if isinstance(a, dict):
        return [x for k in a if k != "stamp" for x in diffs(a[k], b[k], path + (k,))]
    if isinstance(a, list):
        return [x for i in range(len(a)) for x in diffs(a[i], b[i], path + (i,))]
    return [] if a == b else [path]


bad = 0
have = sorted(f[:-4] for f in os.listdir(fine) if f.endswith(".MAP"))
for n in sorted(set(have) ^ set(T)):
    print("not in both list and folder:", n)
    bad += 1
for n in have:
    if n not in T:
        continue
    base, what, exp = T[n]
    m = load(n)
    for path, v in exp.items():
        if get(m, path) != v:
            print(n, path, "expected", v, "read", get(m, path))
            bad += 1
    if base:
        extra = [p for p in diffs(load(base), m) if p not in exp]
        if n == "OBJALL":
            off = [i for i in range(1, 33) if not m["objects"][i]["flags"] & 1]
            extra = [p for p in extra if p[0] != "objects" or p[2] != "flags"] + [("still off", i) for i in off]
        if extra:
            print(n, "unexpected differences from", base, extra[:6])
            bad += 1
print(len(have), "maps checked,", bad, "problems")

if "--table" in sys.argv:
    print("| File | What is in it | Pair of (differs only in that) | Picture | Opened again |\n|---|---|---|---|---|")
    for n in have:
        base, what, _ = T[n]
        pic = f"pictures/{n}.png"
        ok = os.path.exists(os.path.join(fine, pic))
        print(f"| {n}.MAP | {what} | {base or ''} | {pic if ok else ''} | {'yes' if ok else 'no'} |")
