#!/usr/bin/env python3
"""Read a SolveSpace 2.0 .slvs file and list what is in it.  Usage: slvs.py [-v] FILE..."""
import sys, collections

MAGIC = b"\xb1\xb2\xb3SolveSpaceREVa"
REQUEST = {100: "workplane", 101: "datum point", 200: "line", 300: "cubic", 301: "periodic cubic",
           400: "circle", 500: "arc", 600: "ttf text"}
GROUP = {5000: "sketch in 3d", 5001: "sketch in workplane", 5100: "extrude", 5101: "lathe",
         5200: "step rotating", 5201: "step translating", 5300: "import"}
CONSTRAINT = {20: "points coincident", 30: "distance", 31: "pt-plane distance", 32: "pt-line distance",
              42: "pt on line", 50: "equal length", 70: "at midpoint", 80: "horizontal", 81: "vertical",
              90: "diameter", 100: "pt on circle", 120: "angle", 121: "parallel", 122: "perpendicular",
              123: "arc-line tangent", 1000: "comment", 51: "length ratio", 61: "symmetric (mirrored left-right)",
              130: "equal radius", 200: "lock point where dragged"}
END = {"AddGroup", "AddParam", "AddRequest", "AddEntity", "AddConstraint", "AddStyle"}

def read(path):
    data = open(path, "rb").read()
    if not data.startswith(MAGIC):
        raise ValueError("not a SolveSpace file")
    records, fields, other = collections.defaultdict(list), {}, collections.Counter()
    remap = False
    for line in data[len(MAGIC):].decode("latin-1").splitlines():
        line = line.strip()
        if remap:                                # Group.remap={ ... } is a block of lines
            remap = line != "}"
        elif line.endswith("={"):
            remap = True
        elif line in END:
            records[line[3:]].append(fields); fields = {}
        elif "=" in line and line.split(".")[0] in ("Group", "Param", "Request", "Entity", "Constraint", "Style"):
            k, v = line.split("=", 1); fields[k.split(".", 1)[1]] = v
        elif line.startswith(("Triangle ", "Surface ", "Curve ")):
            other[line.split()[0]] += 1   # the solid: mesh triangles, NURBS surfaces, curves
    return records, other

def describe(path, verbose=False):
    records, other = read(path)
    print(path.split("/")[-1])
    print("  groups:", "; ".join(f"{GROUP.get(int(g['type']), g['type'])} '{g.get('name','')}'" + (" (difference)" if g.get("meshCombine") == "1" else "") for g in records["Group"]))
    req = [r for r in records["Request"] if int(r["h.v"], 16) > 3]      # 1-3 are the XY, YZ, ZX planes
    print("  requests:", ", ".join(REQUEST.get(int(r["type"]), r["type"]) + (" (construction)" if int(r.get("construction", "0")) else "")
                                   + (f" style {r['style']}" if "style" in r else "") for r in req) or "none")
    if records["Constraint"]:
        print("  constraints:", ", ".join(CONSTRAINT.get(int(c["type"]), "type " + c["type"])
              + (f" {float(c['valA']):.2f}" if "valA" in c else "") + (" REF" if int(c.get("reference", "0")) else "")
              + (f" '{c['comment']}'" if "comment" in c else "") for c in records["Constraint"]))
    custom = [s for s in records["Style"] if int(s["h.v"], 16) >= 0x100]
    if custom:
        print("  custom styles:", ", ".join(s.get("name", "") for s in custom))
    if other:
        print("  solid:", ", ".join(f"{n} {k}" for k, n in other.items()))
    if verbose:
        for e in records["Entity"]:
            if "actPoint.x" in e or "actPoint.y" in e:
                print("  point", e["h.v"], [round(float(e.get("actPoint." + a, 0)), 2) for a in "xyz"])

if __name__ == "__main__":
    v = "-v" in sys.argv
    for p in sys.argv[1:]:
        if p != "-v":
            describe(p, v)
