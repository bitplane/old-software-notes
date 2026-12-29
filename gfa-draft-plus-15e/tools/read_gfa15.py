#!/usr/bin/env python3
"""Read a GFA-DRAFT plus 1.5E level (.000) or symbol (.SYM) and print JSON."""
import json, struct, sys
from pathlib import Path

ORIGIN, PER_MM = 0x8440, 48          # level files, at input scale 1:1
SIZES = [1.25, 1.75, 2.5, 3.5, 5.0, 7.0, 10.0, 14.0]


def read(path):
    d = path.read_bytes()
    sym = path.suffix.lower() == ".sym"
    first, n, n2 = struct.unpack_from(">3H", d)
    if first != (0x0004 if sym else 0x0040):
        raise ValueError(f"unexpected first word {first:#06x}")
    if not sym and (n != n2 or n * 6 > len(d)):
        raise ValueError("bad record count")
    origin = 0 if sym else ORIGIN
    mm = lambda v: round((v - origin) / PER_MM, 3)
    out, last = [], None
    for i in range(1, len(d) // 6 if sym else n):
        w, x, y = struct.unpack_from(">3H", d, i * 6)
        if w == 0x0000:
            out.append({"kind": "group_end"})
            if sym:
                break
        elif w == 0x0004:
            out.append({"kind": "group_start", "words": [x, y]})
        elif w & 0xFF00 == 0 and w & 0xF in (1, 3, 5, 7):
            rec = {"kind": {1: "move", 5: "move", 3: "draw", 7: "draw"}[w & 0xF],
                   "mm": [mm(x), mm(y)], "width_mm": round(0.3 * ((w >> 4) & 0xF), 1),
                   "dashed": w & 0xF in (5, 7), "word": w}
            if not (w >> 4) & 0xF:
                rec["construction"] = True   # Options > Construction lines: width 0
            if rec["kind"] == "draw" and last:
                rec["from_mm"] = last
            last = rec["mm"]
            out.append(rec)
        elif w & 0x1F00 == 0 and w & 0xFF in (0x28, 0x38):
            out.append({"kind": "mark", "mm": [mm(x), mm(y)], "word": w})
        elif w & 0x1F00 == 0 and not w & 1 and 64 <= w & 0xFF:
            out.append({"kind": "glyph", "char": chr((w & 0xFF) >> 1), "size_mm": SIZES[w >> 13],
                        "mm": [mm(x), mm(y)], "word": w})
        else:
            out.append({"kind": "unknown", "words": [w, x, y]})
    return {"file": path.name, "kind": "symbol" if sym else "level", "records": out}


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(read(Path(p))))
