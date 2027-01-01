#!/usr/bin/env python3
"""Read a GFA-DRAFT plus 1.5E level (.000) or symbol (.sym) and print JSON."""
import json, struct, sys
from pathlib import Path

ORIGIN, PER_MM = 0x8440, 48          # level files; symbol files use origin 0
STYLES = ["solid", "short dashes", "long dashes", "dash-dot"]
SIZES = [1.25, 1.75, 2.5, 3.5, 5.0, 7.0, 10.0, 14.0]
# bits 9-11 of a text word (character set and rotation share them)
TURN = {0: "set 1, upright", 1: "set 2", 2: "set 3, or turned 270", 4: "turned 180", 6: "turned 90"}
GROUPS = {2: "circle", 4: "dimension figure", 5: "entry"}


def read(path):
    d = path.read_bytes()
    sym = path.suffix.lower() == ".sym"
    first, n, n2 = struct.unpack_from(">3H", d)
    if first != (0x0004 if sym else 0x0040):
        raise ValueError(f"unexpected first word {first:#06x}")
    if not sym and (n * 6 > len(d) or n2 < n):
        raise ValueError("bad record count")
    origin = 0 if sym else ORIGIN
    mm = lambda v: round((v - origin) / PER_MM, 3)
    out, last, stack = [], None, []
    for i in range(0 if sym else 1, len(d) // 6 if sym else n):
        w, x, y = struct.unpack_from(">3H", d, i * 6)
        payload = d[i * 6 + 2:i * 6 + 6]
        if w == 0x0000:
            g = stack.pop() if stack else None
            rec = {"kind": "group_end"}
            if g:
                if g["type"] < 0x20:
                    g["rest"] = payload.decode("latin-1").rstrip()
                else:   # a symbol: 4 + 4 bytes are its file name
                    g["name"] = (g.pop("head") + payload.decode("latin-1")).rstrip()
            out.append(rec)
            if sym and not stack:
                break
        elif w == 0x0004:
            g = {"kind": "group_start", "type": payload[0]}
            if payload[0] < 0x20:
                g["of"] = GROUPS.get(payload[0], "?")
                if payload[0] == 2:
                    g["sides"] = payload[1]
                if payload[0] == 4:
                    g["label"] = payload[1:].decode("latin-1")
            else:
                g["of"] = "symbol"
                g["head"] = payload.decode("latin-1")
            stack.append(g)
            out.append(g)
        elif w & 1 and not w & 0x0F00:
            # point record: bit 1 draw, bits 2-3 line style, bits 4-7 width, bits 12-14 linecode, bit 15 guide line
            draw = bool(w & 2)
            rec = {"kind": ("guide_" if w & 0x8000 else "") + ("draw" if draw else "move"), "mm": [mm(x), mm(y)],
                   "width_mm": round(0.3 * ((w >> 4) & 0xF), 1), "style": STYLES[(w >> 2) & 3],
                   "linecode": ((w >> 12) & 7) + 1, "word": w}
            if w & 0x8000:
                rec["raw"] = [x, y]        # the far end of a guide line is written without the zero point
            elif draw:
                if not (w >> 4) & 0xF:
                    rec["construction"] = True   # width 0
                if last:
                    rec["from_mm"] = last
            last = rec["mm"]
            out.append(rec)
        elif w & 1 == 0 and w & 0x1FF:
            code = (w & 0x1FF) >> 1
            rec = {"kind": "glyph", "code": code, "char": chr(code) if 32 <= code < 127 else None,
                   "size_mm": SIZES[w >> 13], "reflected": bool(w & 0x1000),
                   "set_turn": TURN.get((w >> 9) & 7, (w >> 9) & 7), "mm": [mm(x), mm(y)], "word": w}
            if code == 20:
                rec["kind"] = "end_of_text"
            elif code == 28:
                rec["kind"] = "centre_mark"
            out.append(rec)
        else:
            out.append({"kind": "unknown", "words": [w, x, y]})
    return {"file": path.name, "kind": "symbol" if sym else "level", "records_in_header": n,
            "header_third_word": n2, "records": out}


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(read(Path(p))))
