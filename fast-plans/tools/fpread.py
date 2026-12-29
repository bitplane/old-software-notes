#!/usr/bin/env python3
"""Reader for Fast Plans 6.1 drawings (.DB0). Usage: python3 fpread.py FILE..."""
import re, sys
TYPES = {1: "line", 3: "arc", 4: "text", 5: "ellipse", 6: "circle", 7: "rectangle", 11: "door-leaf",
         34: "dimension-text", 35: "text-label", 36: "room-name", 37: "floor-title", 100: "wall-cut (door/window)",
         1000: "external-wall", 1500: "internal-wall", 25000: "arrow-head", 26100: "dimension-arrow",
         29000: "design-room", 29500: "finished-room", 32000: "floor-settings", 32001: "floor-settings",
         32002: "floor-settings", 32003: "floor-settings"}
FLOORS = {0: "none", 50: "ground", 51: "first", 52: "second", 53: "site"}

def read(path):
    lines = open(path, "rb").read().decode("cp1252").split("\r\n")
    head = [int(v) for v in lines[0].split()]
    starts = [i for i in range(1, len(lines) - 1)
              if re.fullmatch(r"[1-9]\d*", lines[i]) and re.match(lines[i] + r" (5[0-3]|0) ", lines[i + 1])]
    records = []
    for i, j in zip(starts, starts[1:] + [len(lines)]):
        body = [l for l in lines[i + 1:j] if l != ""]
        records.append({"type": int(lines[i]), "floor": int(body[0].split()[1]), "lines": body})
    return head, records

def describe(r):
    t, f, first = r["type"], r["lines"][0].split(), r["lines"][0]
    n = lambda *i: [int(f[k]) for k in i]
    if t in (1, 5, 6, 7, 3):
        x1, x2, y1, y2 = (n(4, 6, 8, 9) if t != 3 else n(4, 6, 7, 10))
        return f"x {x1}..{x2}  y {y1}, {y2}"
    if t == 1000:
        return f"length {f[3]}  outer ({f[5]},{f[7]})-({f[8]},{f[10]})"
    if t in (4, 34, 35, 36, 37):
        m = re.search(r"Arial(.*)$", first)
        return f"'{m.group(1)}'" if m else first
    return first[:90]

if __name__ == "__main__":
    for p in sys.argv[1:]:
        head, records = read(p)
        ok = "" if head[0] == len(records) else "  !! count mismatch"
        print(f"{p}: header {head}, {len(records)} records{ok}")
        for r in records:
            print(f"  {FLOORS[r['floor']]:6} {r['type']:5} {TYPES.get(r['type'], '?'):22} {describe(r)}")
