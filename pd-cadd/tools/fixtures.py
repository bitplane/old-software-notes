"""Write original DI command inputs. PD CADD creates all saved drawings."""
from pathlib import Path

DRAWINGS = {
    "BASE": ["LI;17.25,23.5,93.75,51.25"],
    "ENDX": ["LI;17.25,23.5,111.5,51.25"],
    "DASH": ["LT;1", "LI;17.25,23.5,93.75,51.25"],
    "COLOR": ["LC;4", "LI;17.25,23.5,93.75,51.25"],
    "LAYER": ["LI;17.25,23.5,93.75,51.25"],
    
    "MM": ["LI;17.25,23.5,93.75,51.25"],
    "TWO": ["LI;17.25,23.5,93.75,51.25", "LI;93.75,51.25,74,112"],
    "ROUND": ["LI;17.25,23.5,93.75,51.25", "CI;144,83,26.5"],
    "ROUND2": ["LI;17.25,23.5,93.75,51.25", "CI;144,83,31.25"],
    "TWOROUND": ["LI;17.25,23.5,93.75,51.25", "CI;144,83,26.5", "CI;222,129,13"],
    "WORDS": ["LI;17.25,23.5,93.75,51.25", "TZ;9", "TP;110,70,1", "TAB LEFT"],
    "WORD2": ["LI;17.25,23.5,93.75,51.25", "TZ;9", "TP;110,70,1", "TAB LIFT"],
    "TURN": ["LI;17.25,23.5,93.75,51.25", "TZ;9", "TA;30", "TP;110,70,1", "TAB LEFT"],
    "MULTI": ["LI;17.25,23.5,93.75,51.25", "TZ;9", "TP;110,90,2", "TAB", "LEFT"],
    "BOX": ["LI;17.25,23.5,93.75,51.25", "RE;105,49,42,27"],
    "POLY": ["LI;17.25,23.5,93.75,51.25", "PO;147,83,27,5"],
    "TAB": [
        "LI;22,22,154,22", "LI;154,22,154,64", "LI;154,64,115,64",
        "LI;115,64,115,103", "LI;115,103,22,103", "LI;22,103,22,22",
        "CI;45,76,8", "CI;90,76,8", "CI;132,42,5",
    ],
}

if __name__ == "__main__":
    pdc = Path(__file__).resolve().parent.parent / "dos" / "PDC"
    for name, commands in DRAWINGS.items():
        lines = ["OR;0,0", "LC;7", "LT;0", "TA;0", *commands]
        (pdc / f"{name}.DI").write_bytes(("\r\n".join(lines) + "\r\n").encode("ascii"))
