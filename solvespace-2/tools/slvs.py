#!/usr/bin/env python3
"""Read a SolveSpace 2.0 .slvs file and list what is in it.  Usage: slvs.py [-v] FILE...
-v adds the points, radius, text, style settings and group settings."""
import sys, collections

MAGIC = b"\xb1\xb2\xb3SolveSpaceREVa"
REQUEST = {100: "workplane", 101: "datum point", 200: "line", 300: "cubic", 301: "closed (periodic) cubic",
           400: "circle", 500: "arc", 600: "ttf text"}
GROUP = {5000: "sketch in 3d", 5001: "sketch in workplane", 5100: "extrude", 5101: "lathe",
         5200: "step rotating", 5201: "step translating", 5300: "import"}
CONSTRAINT = {20: "points coincident", 30: "distance", 31: "pt-plane distance", 32: "pt-line distance",
              34: "projected distance", 54: "equal angle", 55: "line length = arc length", 62: "symmetric (top-bottom)",
              63: "symmetric about a line", 42: "pt on line", 50: "equal length", 70: "at midpoint", 80: "horizontal", 81: "vertical",
              90: "diameter", 100: "pt on circle", 120: "angle", 121: "parallel", 122: "perpendicular",
              123: "arc-line tangent", 1000: "comment", 51: "length ratio", 61: "symmetric (left-right)",
              130: "equal radius", 200: "lock point where dragged"}
END = {"AddGroup", "AddParam", "AddRequest", "AddEntity", "AddConstraint", "AddStyle"}
MESHCOMBINE = {"1": "difference", "2": "assemble"}      # left out = union

def read(path):
    data = open(path, "rb").read()
    if not data.startswith(MAGIC):
        raise ValueError("not a SolveSpace file")
    records, fields, other = collections.defaultdict(list), {}, collections.Counter()
    remap = False
    for line in data[len(MAGIC):].decode("cp1252", "replace").splitlines():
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

def num(o, k):                      # a field that is left out is zero
    return float(o.get(k, 0))

def geometry(records):
    """What each request made: {request number: (type, [point (x,y,z)], [distances], entity)}"""
    out = {}
    for r in records["Request"]:
        h = int(r["h.v"], 16)
        if h <= 3:
            continue
        own = sorted((int(e["h.v"], 16), e) for e in records["Entity"] if int(e["h.v"], 16) >> 16 == h)
        pts = [tuple(round(num(e, "actPoint." + a), 4) + 0.0 for a in "xyz") for _, e in own
               if 2000 <= int(e.get("type", 0)) < 2100]
        dist = [round(num(e, "actDistance"), 4) for _, e in own if 4000 <= int(e.get("type", 0)) < 4100]
        out[h] = (int(r["type"]), pts, dist, r)
    return out

def group_params(records, g):
    """The group's own unknowns (extrusion or step vector, angle, import position and quaternion)."""
    gi = 0x8000 | int(g["h.v"], 16)
    return [round(num(p, "val"), 4) for p in records["Param"]
            if int(p.get("h.v.", p.get("h.v", "0")), 16) >> 16 == gi]

def describe(path, verbose=False):
    records, other = read(path)
    print(path.split("/")[-1])
    print("  groups:", "; ".join(f"{GROUP.get(int(g['type']), g['type'])} '{g.get('name','')}'" + (f" ({MESHCOMBINE[g['meshCombine']]})" if g.get("meshCombine") in MESHCOMBINE else "")
                                   + (" hidden" if g.get("visible") == "0" else "") for g in records["Group"]))
    req = [r for r in records["Request"] if int(r["h.v"], 16) > 3]      # 1-3 are the XY, YZ, ZX planes
    print("  requests:", ", ".join(REQUEST.get(int(r["type"]), r["type"]) + (" (construction)" if int(r.get("construction", "0")) else "")
                                   + (f" style {r['style']}" if "style" in r else "") for r in req) or "none")
    if records["Constraint"]:
        print("  constraints:", ", ".join(CONSTRAINT.get(int(c["type"]), "type " + c["type"])
              + (f" {float(c['valA']):.3f}" if "valA" in c else "") + (" other angle" if c.get("other") == "1" else "") + (" REF" if int(c.get("reference", "0")) else "")
              + (f" '{c['comment']}'" if "comment" in c else "") for c in records["Constraint"]))
    custom = [s for s in records["Style"] if int(s["h.v"], 16) >= 0x100]
    if custom:
        print("  custom styles:", ", ".join(s.get("name", "") for s in custom))
    if verbose:
        for h, (t, pts, dist, r) in geometry(records).items():
            print(f"  r{h:03x} {REQUEST.get(t, t)}", " ".join("(%g, %g, %g)" % p for p in pts),
                  " ".join(f"radius {d:g}" for d in dist),
                  f"text {r.get('str', '')!r} font {r.get('font')}" if t == 600 else "")
        for g in records["Group"][2:] or []:
            show = {k: g[k] for k in ("subtype", "valA", "scale", "meshCombine", "suppress", "forceToMesh",
                                      "relaxConstraints", "allDimsReference", "visible", "color", "impFile") if k in g}
            print("  group", g.get("name"), show, "params", group_params(records, g))
        for s in custom:
            print("  style", {k: v for k, v in s.items() if k != "h.v"})
    if other:
        print("  solid:", ", ".join(f"{n} {k}" for k, n in other.items()))
if __name__ == "__main__":
    v = "-v" in sys.argv
    for p in sys.argv[1:]:
        if p != "-v":
            describe(p, v)
