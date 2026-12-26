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

def write_macro(path, commands):
    path.write_bytes(("\r\n".join(commands) + "\r\n\x1a").encode("ascii"))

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

if __name__ == "__main__":
    main()
