#!/usr/bin/env python3
"""Build original PC-CAD input macros. PC-CAD itself writes every drawing."""
from pathlib import Path
import sys

WINDOW = ("GOFF", "SETWINDOW", "-7 -8", "43 30")
LINE = ("ELEMENT 5", "LAYER 1", "WIDTH 0", "LTYPE 0")
POINTS = "TEMPORARY 1.125 -2.25 11.5 7.75"
BOUNDARY = ("ELEMENT 4", "LAYER 4", "TEMPORARY -2 2 11 2 7 12 -2 2", "PUT")
RECT = ("ELEMENT 3", "LAYER 2", "TEMPORARY 2 3 15 8", "PUT")
STYLES = ("RED 2", "DASH 2", "LFILL 2", "STEP 100", "REDISPLAY")
TEXT = ("ELEMENT 2", "LAYER 3", "TEXTSTRING", "TAG", "MAGNIFY 3", "ANGLE 30",
        "TEMPORARY 3 4", "PUT")
PIN = ("NCELL", "PIN", "ELEMENT 4", "LAYER 4",
       "TEMPORARY 0 0 8 0 2 4 0 0", "PUT",
       "ELEMENT 3", "LAYER 2", "TEMPORARY 1 5 4 7", "PUT")
LINK = ("ELEMENT 1", "BASENAME PIN", "REFLECTION 1", "MAGNIFY 1.5", "ANGLE 90")
ARRAY = ("ELEMENT 0", "BASENAME PIN", "REFLECTION 0", "MAGNIFY 1", "ANGLE 0",
         "APARAM 3 2 9 11", "TEMPORARY 1 2", "PUT")
ARC = ("ELEMENT 5", "WIDTH 0", "LTYPE 0", "LAYER 5", "SETARC 0 0 12",
       "ARC", "15 5", "5 5", "5 15", "PUT")
ELLIPSE = ("ELEMENT 5", "WIDTH 0", "LTYPE 0", "LAYER 5", "SETARC 1 0 12",
           "ARC", "15 5", "5 5", "5 10", "PUT")
PRACTICE = (
    "ELEMENT 4", "LAYER 1", "TEMPORARY 0 0 32 0 32 7 26 7 26 18 0 18 0 0", "PUT",
    "ELEMENT 3", "LAYER 4", "TEMPORARY 3 4 13 13", "PUT", "TEMPORARY 18 4 23 13", "PUT",
    "ELEMENT 5", "LAYER 6", "WIDTH 2", "LTYPE 0",
    "TEMPORARY 8 5 8 10 20 10 20 5", "PUT",
    "ELEMENT 2", "LAYER 3", "TEXTSTRING", "IN", "ANGLE 0", "MAGNIFY 1.5",
    "TEMPORARY 3 14", "PUT",
)
FAMILIES = {
    "ZERO": (),
    "BLANK": ("NCELL", "TOP", *WINDOW),
    "LNBASE": (*LINE, POINTS, "PUT"),
    "LNX": (*LINE, "TEMPORARY 1.125 -2.25 12.5 7.75", "PUT"),
    "LNY": (*LINE, "TEMPORARY 1.125 -2.25 11.5 8.75", "PUT"),
    "LNLAYER": ("ELEMENT 5", "LAYER 7", "WIDTH 0", "LTYPE 0", POINTS, "PUT"),
    "LNWIDE": (*LINE, "WIDTH 2.5", POINTS, "PUT"),
    "LNEXT": (*LINE, "WIDTH 2.5", "LTYPE 1", POINTS, "PUT"),
    "BENT": (*LINE, "WIDTH 1.5", "TEMPORARY 1 2 12 2 12 9 21 12", "PUT"),
    "RECT": RECT,
    "STYLE": (*RECT, *STYLES),
    "NAMED": (*RECT, "LNAME 2 MASK_MASK_MASK_MASK_"),
    "POLY": BOUNDARY,
    "ARC": ARC,
    "ELLIPSE": ELLIPSE,
    "TEXT": TEXT,
    "TXTSTR": (*TEXT[:3], "TAB", *TEXT[4:]),
    "TXTANG": (*TEXT[:5], "ANGLE 0", *TEXT[6:]),
    "REF": (*PIN, "NCELL", "TOP", *LINK, "TEMPORARY 5 4", "PUT"),
    "ARRAY": (*PIN, "NCELL", "TOP", *ARRAY),
    "NEST": (*PIN, "NCELL", "MID", *LINK, "TEMPORARY 5 4", "PUT",
             "NCELL", "TOP", "ELEMENT 1", "BASENAME MID", "REFLECTION 0",
             "MAGNIFY 1", "ANGLE 0", "TEMPORARY 19 8", "PUT",
             "TEMPORARY 30 5", "PUT"),
    "PANEL": PRACTICE,
}

BOOLEAN_INPUT = (
    "ELEMENT 4", "LAYER 2", "TEMPORARY 2 2 16 2 16 12 2 12 2 2", "PUT",
    "LAYER 4", "TEMPORARY 11 8 23 8 23 18 11 18 11 8",
)
EDIT_WINDOW = ("GOFF", "FMOLD 0", "SETWINDOW", "-5 -5", "45 34")
EDIT_FIXTURES = {
    "EDIT": (
        "LAYER 1", "ELEMENT 5", "WIDTH 0", "LTYPE 0",
        "TEMPORARY 1 2 12 2 12 9", "PUT", "GET", "5 2",
        "MOVE 3", "12 9", "16 11", "PUT", "GET", "5 2", "UNGET",
    ),
    "GLYPHS": (
        "LAYER 3", "MOJI 8 10 P", "A", "4 17",
        "LAYER 4", "MOJI 8 10 N", "L", "4 3",
    ),
    "JBASE": (*BOOLEAN_INPUT, "PUT"),
    "JUNION": (*BOOLEAN_INPUT, "JOINT +", "8 2", "CLEAR"),
    "JCUT": (*BOOLEAN_INPUT, "JOINT -", "8 2", "CLEAR"),
    "JAND": (*BOOLEAN_INPUT, "JOINT *", "8 2", "CLEAR"),
    "JXOR": (*BOOLEAN_INPUT, "JOINT #", "8 2", "CLEAR"),
    "PATHAREA": (
        "ELEMENT 5", "WIDTH 2", "LTYPE 1", "LAYER 5",
        "TEMPORARY 2 3 10 3 16 12", "CHANGE", "PUT",
    ),
    "PATHTEST": (
        "ELEMENT 5", "WIDTH 0", "LTYPE 1", "LAYER 3",
        "TEMPORARY 1 3 12 3 16 11", "PUT", "GET", "5 3",
        "STRETCH", "5 3", "5 5", "TCOPY", "MOVE 1", "0 8", "PUT",
    ),
    "TESTINS": (
        "ELEMENT 5", "WIDTH 0", "LTYPE 0", "LAYER 3", "TEMPORARY 2 4 20 4", "PUT",
        "TEMPORARY 7 7 10 9", "INSERT", "11 4", "PUT",
    ),
    "VARY": (
        "ELEMENT 4", "LAYER 2", "TEMPORARY 2 2 10 2 4 6 2 2", "PUT",
        "LAYER 3", "TEMPORARY 2 2 10 2 4 6 2 2", "VARIATION 0", "0 0", "20 0",
        "MOVE 1", "15 9", "PUT",
        "LAYER 4", "TEMPORARY 2 2 10 2 4 6 2 2", "VARIATION 1", "90", "0 0",
        "VARIATION 2", "2", "0 0", "MOVE 1", "31 1", "REVERSE", "PUT",
        "LAYER 5", "TEMPORARY 2 2 10 2 4 6 2 2", "VARIATION 3", "1",
        "MOVE 1", "1 13", "PUT",
        "ELEMENT 5", "LAYER 6", "WIDTH 0", "LTYPE 0", "TLOCK 3", "TEMPORARY",
        "2 2", "12 7", "14 10", "", "TLOCK 0", "MOVE 1", "20 18", "PUT",
    ),
}
CELL_FIXTURES = {
    "ARRFLAT": (
        "NCELL", "PIN", "ELEMENT 3", "LAYER 2", "TEMPORARY 0 0 4 2", "PUT",
        "NCELL", "TOP", *EDIT_WINDOW, "ELEMENT 0", "BASENAME PIN",
        "REFLECTION 0", "ANGLE 0", "MAGNIFY 1", "APARAM 2 3 8 6",
        "TEMPORARY 3 4", "CHANGE", "PUT",
    ),
    "JPNTXT": (
        "NCELL", "文字", *EDIT_WINDOW, "ELEMENT 2", "LAYER 3", "TEXTSTRING", "図面 A",
        "ANGLE 0", "MAGNIFY 3", "TEMPORARY 2 4", "PUT",
        "NCELL", "TOP", "ELEMENT 1", "BASENAME 文字", "REFLECTION 0",
        "ANGLE 0", "MAGNIFY 1", "TEMPORARY 5 6", "PUT",
    ),
    "TOCOPY": (
        "NCELL", "SIDE", "NCELL", "TOP", *EDIT_WINDOW,
        "ELEMENT 5", "WIDTH 0", "LTYPE 0", "LAYER 3", "ABSMOLD 1",
        "TEMPORARY", "3 4", "7 3", "6 -2", "", "ABSMOLD 0", "TOCELL SIDE", "PUT",
        "NCELL", "TAIL",
    ),
}

def write_macro(path, commands):
    path.write_bytes(("\r\n".join(commands) + "\r\n\x1a").encode("cp932"))

def main():
    guest = Path(sys.argv[1])
    for i, (name, commands) in enumerate(FAMILIES.items()):
        build = ["NEWFILE", name]
        if name in {"ZERO", "BLANK"}:
            build.extend(commands)
        elif name in {"REF", "ARRAY", "NEST"}:
            build.extend((*commands, *WINDOW))
        else:
            build.extend(("NCELL", "TOP", *WINDOW, *commands, "NCELL", "SIDE"))
        build.extend(("CLOSEFILE", "OPENFILE", name))
        if name != "ZERO":
            build.extend(("OCELL", "TOP"))
        build.extend((f"STROUT {name}", "CLOSEFILE"))
        write_macro(guest / f"MAKE{i:02}.MAC", build)
    write_macro(guest / "MAKEALL.MAC", (f"RUN MAKE{i:02}" for i in range(len(FAMILIES))))
    for name, commands in EDIT_FIXTURES.items():
        tail = () if name == "EDIT" else ("NCELL", "SIDE")
        write_macro(guest / f"{name}.MAC",
                    ("NEWFILE", name, "NCELL", "TOP", *EDIT_WINDOW, *commands, *tail, "CLOSEFILE"))
    for name, commands in CELL_FIXTURES.items():
        write_macro(guest / f"{name}.MAC", ("NEWFILE", name, *commands, "CLOSEFILE"))
    write_macro(guest / "R12.MAC", ("DXFIN R12", "NCELL", "SIDE", "CLOSEFILE"))

if __name__ == "__main__":
    main()
