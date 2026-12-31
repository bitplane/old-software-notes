#!/usr/bin/env python3
"""Read ARCADE 1.2 (Atari ST) layer files (.BID), drawing files (.ZNG) and symbol files (.SMD).
Usage: read_arcade.py FILE..."""
import struct
import sys

TYPES = {1: "line", 2: "rectangle", 3: "arc/ellipse", 4: "polygon", 5: "text", 10: "group"}
SHEETS = ["A4 portrait", "A4 landscape", "A3 portrait", "A3 landscape"]  # 0 and 3 seen


def record(data, pos):
    """One record at byte offset pos: a dict, or None if there is no record there."""
    if pos + 2 > len(data):
        return None
    n = struct.unpack(">H", data[pos:pos + 2])[0]
    end = pos + 2 * n
    if n < 7 or end > len(data) or data[end - 2:end] != data[pos:pos + 2]:
        return None
    w = struct.unpack(f">{n}h", data[pos:end])
    r = {"offset": pos, "words": n, "box": list(w[1:5]), "type": w[5], "kind": TYPES.get(w[5], f"type {w[5]}")}
    if w[5] == 10:
        r.update(group_words=w[7], members=w[8])
    elif w[5] == 5:
        r.update(member=w[6], x=w[7], y=w[8], angle=w[9], slant=w[10], height=w[11], w12=w[12], thickness=w[13],
                 text=data[pos + 38:end - 2].split(b"\0")[0].decode("atarist" if _has_atarist() else "cp437"))
    else:
        r.update(member=w[6], pattern=w[7] % 40, turn=w[7] // 40, linestyle=w[8], width=w[9], paint=w[11], mode=w[12],
                 geometry=list(w[15:-1]))
    return r


def _has_atarist():
    try:
        "".encode("atarist")
        return True
    except LookupError:
        return False


def records(data, pos):
    out = []
    while True:
        r = record(data, pos)
        if r is None:
            return out, pos
        out.append(r)
        pos += 2 * r["words"]


def layer(data):
    if data[6:14] != b"ACB 2.0\0":
        raise ValueError("no 'ACB 2.0' signature")
    words = struct.unpack(">I", data[:4])[0]
    if words * 2 != len(data):
        print(f"  warning: header says {words * 2} bytes, file has {len(data)}")
    a, b = struct.unpack(">HH", data[14:18])
    if a + b != 0x089A:
        print(f"  note: header words 14 and 16 add up to {a + b:#06x}, not 0x089a")
    out, end = records(data, 2 * struct.unpack(">H", data[4:6])[0])
    if end != len(data):
        print(f"  stopped at offset {end}")
    return out


def drawing(data):
    """Nine 80-byte entries (folder 60, file name 20) for B1-B6 and S1-S3, then 80 bytes of settings."""
    files = []
    for i in range(9):
        e = data[80 * i:80 * i + 80]
        files.append((e[:60].split(b"\0")[0].decode("cp437"), e[60:].split(b"\0")[0].decode("cp437")))
    s = struct.unpack(">40h", data[720:800])
    return {"files": files, "shown": [n for n in s[:6] if n], "nshown": s[6], "active": s[7], "w8": s[8],
            "sheet": s[11], "user_sheet": (s[12], s[13]), "inch": s[14], "w15_18": s[15:19], "rest": s[19:]}


def symbols(data):
    """Symbol file 'ACS 2.0': 40-byte header, then one entry per symbol (its length in words first)."""
    if data[6:14] != b"ACS 2.0\0":
        raise ValueError("no 'ACS 2.0' signature")
    out, pos = [], 2 * struct.unpack(">H", data[4:6])[0]
    while pos + 40 <= len(data):
        n = struct.unpack(">H", data[pos:pos + 2])[0]
        if n < 32 or pos + 2 * n > len(data):
            break
        frame = struct.unpack(">4h", data[pos + 2:pos + 10])
        page, number, scale = struct.unpack(">HHf", data[pos + 10:pos + 18])
        name = data[pos + 18:pos + 34].split(b"\0")[0]
        recs, _ = records(data[:pos + 2 * n], pos + 40)
        out.append({"name_bytes": name, "frame": frame, "page": page, "number": number, "scale": scale,
                    "group": recs[0] if recs else None, "members": recs[1:]})
        pos += 2 * n
    if pos != len(data):
        print(f"  stopped at offset {pos}")
    return out


def show(r, indent="  "):
    skip = {"offset", "words", "kind", "type", "box"}
    print(indent + r["kind"], "box=%s" % r["box"], " ".join(f"{k}={v!r}" for k, v in r.items() if k not in skip))


def main(paths):
    for path in paths:
        with open(path, "rb") as f:
            data = f.read()
        print(path)
        ext = path.upper()[-4:]
        if ext == ".ZNG":
            d = drawing(data)
            for i, (folder, name) in enumerate(d.pop("files")):
                if name:
                    print(f"  {'B%d' % (i + 1) if i < 6 else 'S%d' % (i - 5)}: {folder}{name}")
            print("  " + " ".join(f"{k}={v}" for k, v in d.items() if k != "rest"))
        elif ext == ".SMD":
            syms = symbols(data)
            print(f"  {len(syms)} symbols, header count {struct.unpack('>H', data[26:28])[0]}")
            for s in syms:
                print(f"  symbol {s['name_bytes']!r} page={s['page']} number={s['number']} frame={s['frame']}")
                for m in s["members"]:
                    show(m, "    ")
        else:
            for r in layer(data):
                show(r, "    " if r.get("member") else "  ")


if __name__ == "__main__":
    main(sys.argv[1:])
