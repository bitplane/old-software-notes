#!/usr/bin/env python3
"""Reader for Fast Plans 6.1 drawings (.DB0) and library symbols (.MSM, .MSI, .FUM ...).
Usage: python3 fpread.py FILE..."""
import re, sys
TYPES = {1: "line", 3: "arc", 4: "text-centred", 5: "ellipse", 6: "circle", 7: "rectangle", 8: "round-rect",
         11: "door-leaf", 24: "text-from-cursor", 34: "wall-dimension-text", 35: "text-label", 36: "room-name",
         37: "floor-title", 100: "wall-cut", 1000: "external-wall", 1500: "internal-wall", 25000: "arrow-head",
         26100: "dimension-arrow", 29000: "design-room", 29500: "finished-room", 32000: "floor-settings",
         32001: "floor-settings", 32002: "floor-settings", 32003: "floor-settings"}
FLOORS = {0: "none", 50: "ground", 51: "first", 52: "second", 53: "site"}
STYLES = {0: "solid", 1: "dashed", 2: "dotted", 3: "dotdash"}
TEXT = (4, 24, 34, 35, 36, 37)

def read(path):
    lines = open(path, "rb").read().decode("cp1252").split("\r\n")
    head = [int(v) for v in lines[0].split()]
    starts = [i for i in range(1, len(lines) - 1)
              if re.fullmatch(r"[1-9]\d*", lines[i]) and re.match(lines[i] + r" (5[0-3]|0) ", lines[i + 1])]
    records = []
    for i, j in zip(starts, starts[1:] + [len(lines)]):
        body = [l for l in lines[i + 1:j] if l != ""]
        records.append(decode(int(lines[i]), body))
    return head, records

def decode(t, body):
    f = body[0].split()
    n = lambda i: int(f[i])
    r = {"type": t, "floor": n(1), "lines": body}
    if t == 1:
        r.update(length=n(3), x1=n(4), x2=n(6), y1=n(8), y2=n(9), colour=n(12), weight=n(13), style=n(14))
    elif t in (5, 6, 7):
        r.update(x1=n(4), x2=n(6), y1=n(8), y2=n(9), colour=n(10), weight=n(11), style=n(12))
    elif t == 8:
        r.update(x1=n(4), x2=n(6), y1=n(8), y2=n(9), radius=n(10), colour=n(11), weight=n(12), style=n(13))
    elif t == 3:  # box x1..x2, y from n(7)/n(10); the two points after are the ends
        r.update(x1=n(4), x2=n(6), y1=n(7), p1=(n(8), n(9)), p2=(n(10), n(11)), colour=n(12), weight=n(13), style=n(14))
    elif t in TEXT:
        # ... x y angle(0.1 deg, dimension labels) ... colour LENGTH angle align family points weight fontTEXT
        m = re.match(r"(?:-?\d+ )+", body[0])
        nums = [int(v) for v in m.group().split()]
        tail = body[0][m.end():]
        count, angle, align, family, points, weight = nums[-6:]
        r.update(x=nums[4], y=nums[5], colour=nums[-7], angle=angle if t in (4, 24) else nums[6],
                 align=align, points=points, weight=weight,
                 font=tail[:-count] if count else tail, text=tail[-count:] if count else "")
    elif t == 1000:
        g = " ".join(body[1:3]).split()
        r.update(wall=n(2), length=n(3), x1=n(5), y1=n(7), x2=n(8), y2=n(10),
                 more=[int(v) for v in f[11:]])
        for l in body[1:]:
            v = l.split()
            if len(v) >= 6:  # ends: gap1 gap2 gap3 1 1 direction (2-line wall: width 0 0)
                gaps = [int(x) for x in v[-6:-3]]
                r.update(gaps=gaps, width=sum(gaps), direction=int(v[-1]))
                break
    elif t == 1500:
        r.update(x1=n(5), y1=n(7), x2=n(8), y2=n(10), width=n(16), direction=n(21))
    elif t == 26100:
        r.update(points=[(n(i), n(i + 1)) for i in (4, 6, 8, 10)], angle=n(12))
    return r

def describe(r):
    keys = [k for k in r if k not in ("type", "floor", "lines")]
    if not keys:
        return r["lines"][0][:90]
    return " ".join(f"{k}={r[k]!r}" for k in keys)

if __name__ == "__main__":
    for p in sys.argv[1:]:
        head, records = read(p)
        ok = "" if head[0] == len(records) else "  !! count mismatch"
        units = {1: "mm", 0: "1/24 inch", 2: "library item"}.get(head[4], "?")
        print(f"{p}: header {head} ({units}), {len(records)} records{ok}")
        for r in records:
            print(f"  {FLOORS[r['floor']]:6} {r['type']:5} {TYPES.get(r['type'], '?'):20} {describe(r)}")
