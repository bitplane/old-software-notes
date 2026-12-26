"""Exact bCAD input for the rehearsal and take, in narration order."""

EXIT = ["E", "E"]
ENTER = ["k:Return"]
DEFAULT_DIMENSION = ENTER * 3

def points(*values):
    return [f"l:{value}" for value in values]

def start_hatch(spacing=None):
    commands = ["T:p,7"]
    if spacing is not None:
        commands += ["P:6,2,2", "w:.35"] + ["k:BackSpace"] * 5 + points(spacing)
    return commands + ["P:6,2,3"]

def fill_at(point):
    return points(point) + ["k:Escape", "w:.5", "k:y", "w:.65"] + EXIT

def dimension(kind, first, second, place):
    return [f"T:m,{kind}"] + points(first, second) + DEFAULT_DIMENSION + points(place) + EXIT

def label(point, word):
    return ["T:p,6", f"q:{point}"] + points(word) + EXIT

ACTIONS = {
    "a1": [],
    "a2": [],
    "b1": ["31,92", "w:.6", "L", "w:.8", "463,133", "w:.5"],
    "b2": ["T:v,1"] + points("14 12", "390 225") + EXIT,
    "c1": ["T:p,5"] + points("28 48", "45 184"),
    "c2": points("45 48", "55 172") + EXIT,
    "c3": ["T:p,4"] + points("55 78", "196 78", "196 127"),
    "c31": ["k:F1", "w:4", "k:Escape", "w:1"],
    "c4": points("184 127", "184 90", "115 90", "115 104"),
    "c41": points("103 104", "103 90", "55 90", "55 78") + EXIT,
    "c5": ["T:p,5", "C:4"],
    "c6": points("115 90", "160 144") + ["C:14"] + EXIT,
    "d1": ["T:p,7", "k:F10", "w:3", "k:Escape", "w:.5"],
    "d2": ["P:6,2,2", "w:.35"] + ["k:BackSpace"] * 5 + points("6") + ["P:6,2,3"] + fill_at("28 110"),
    "d3": start_hatch(4) + fill_at("50 172"),
    "d4": start_hatch() + fill_at("135 78"),
    "e1": ["T:p,5"] + points("270 48", "350 172") + EXIT,
    "e2": ["T:p,2", "P:5,1,1"] + points("310 64", "5") + EXIT,
    "e3": ["T:h,1"] + points("315 64") + EXIT,
    "e4": ["T:h,5"] + points("310 64", "310 152") + ["w:.4", "k:y"] + EXIT,
    "e5": ["T:h,2"] + EXIT + ["T:p,1", "P:4,1,1", "Y:3"],
    "e51": points(
        "310 53", "310 163", "299 64", "321 64", "299 152", "321 152"
    ) + ["Y:1"] + EXIT,
    "f1": ["T:m,1"] + points("45 184", "115 144"),
    "f2": DEFAULT_DIMENSION + points("80 198") + EXIT,
    "f3": dimension(1, "55 172", "115 144", "85 160"),
    "f4": dimension(1, "45 48", "196 78", "100 30"),
    "f5": dimension(2, "310 64", "310 152", "369 107"),
    "f51": ["T:m,7"] + points("315 152") + DEFAULT_DIMENSION + points("337 187") + EXIT,
    "f6": dimension(1, "270 48", "350 48", "310 30") + dimension(2, "270 48", "270 172", "253 108"),
    "f7": ["T:p,6", "P:4,1,1"] + ["k:BackSpace"] * 6 + points("4 6") + ["q:141,150", "l:SIDE"] + EXIT
          + label("474,150", "PLATE") + label("211,300", "RAIL"),
    "g1": ["T:v,1"] + points("15 -16", "383 231") + EXIT,
    "g2": ["14,139", "w:1"],
    "g3": [],
}

SAVE = ["31,157", "w:.6", "k:End", "w:.25", "k:Return", "w:.35", "l:bracket", "w:1"] + EXIT
