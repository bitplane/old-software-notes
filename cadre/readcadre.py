#!/usr/bin/env python3
"""readcadre.py FILE... - read CADRE 1.02 files (.FEM model, .DTA results, .SIC flexibility table) and print them as JSON."""
import sys, re, json, csv

def lines_of(path):
    return open(path, "rb").read().decode("cp1252", "replace").split("\r\n")

def rows(block):
    return [next(csv.reader([l], skipinitialspace=True)) for l in block if l.strip()]

def read_fem(path):
    L = lines_of(path)
    if not L[0].startswith("[CADRE"):
        raise ValueError("not a CADRE model")
    sec, cur = {}, None
    quoted = False                     # a title may hold line breaks
    for l in L:
        if not quoted and re.fullmatch(r"\[\w+\]", l):
            cur = l[1:-1]; sec[cur] = []; continue
        if cur == "Title" and l.count('"') % 2:
            quoted = not quoted
        sec.setdefault(cur, []).append(l)
    m = {"version": L[0][1:-1], "header": L[1]}
    m["title"] = "\r\n".join(sec["Title"]).rstrip("\r\n")[1:-1]
    m["operation"] = int(sec["Operation"][0])
    size = [int(v) for v in sec["Size"][0].split(",")]
    m["size"] = size
    m["reserved"] = sec["Size"][1:]
    m["definitions"] = [{"name": r[0], "type": int(r[1]), "values": [float(v) for v in r[2:] if v != ""]}
                        for r in rows(sec.get("Definitions", []))]
    m["nodes"] = [{"pos": [float(v) for v in r[:3]], "id": float(r[3]), "unjoined": r[4] == "1"}
                  for r in rows(sec["Nodes"])]
    el, E = [], [l for l in sec["Elements"] if l.strip()]
    for a, b in zip(E[::2], E[1::2]):
        f = a.split(",")
        el.append({"name": f[0], "type": int(f[1]), "origin": float(f[2]), "axis": float(f[3]), "ref": float(f[4]),
                   "library": int(f[5]), "unknown": f[6:8], "index": [int(v) for v in f[8:11]],
                   "values": [float(v) for v in b.split(",")]})
    m["elements"] = el
    m["bounds"] = [{"index": int(r[0]), "values": [float(v) for v in r[1:7]], "node": float(r[7])}
                   for r in rows(sec.get("Bounds", []))]
    m["loads"] = [{"index": int(r[0]), "values": [float(v) for v in r[1:7]], "node": float(r[7])}
                  for r in rows(sec.get("Loads", []))]
    if "SIC" in sec:
        m["sic"] = rows(sec["SIC"])[0][0]
    if "Inertia" in sec:
        m["masses"] = [{"node": float(r[0]), "mass": float(r[1]), "inertia": [float(v) for v in r[2:5]],
                        "centre": [float(v) for v in r[5:8]]} for r in rows(sec["Inertia"])]
    m["other_sections"] = sorted(set(sec) - {"Title", "Operation", "Size", "Definitions", "Nodes", "Elements",
                                             "Bounds", "Loads", "SIC", "Inertia", None, "CADRE102"})
    return m

def numbers(path):
    return [float(v) for l in lines_of(path) for v in l.split(",") if v.strip()]

def read_dta(path):
    v = numbers(path)
    n, kind, v = int(v[0]), int(v[1]), v[2:]
    if kind == 1:
        if len(v) != n:
            raise ValueError("wrong number of values")
        return {"kind": "static", "movements": [v[i:i + 6] for i in range(0, n, 6)]}
    modes, marked, masses, floating = (int(x) for x in v[:4])
    v = v[4:]
    freq, shapes = [], []
    for k in range(modes):
        freq.append(v[0]); shapes.append(v[1:1 + marked]); v = v[1 + marked:]
    table = [v[i:i + modes] for i in range(0, len(v), modes)]
    if len(table) != n:
        raise ValueError("wrong number of rows: %d for %d" % (len(table), n))
    return {"kind": "vibration", "modes": modes, "directions": marked, "masses": masses, "floating": floating,
            "frequencies": freq, "marked_shapes": shapes, "node_shapes": table}

def read_sic(path):
    v = numbers(path)
    n, v = int(v[0]), v[1:]
    if len(v) != n * (n + 1) // 2:
        raise ValueError("wrong number of values")
    return {"directions": n, "upper_half": v}

def read(path):
    return {"fem": read_fem, "dta": read_dta, "sic": read_sic}[path.rsplit(".", 1)[-1].lower()](path)

if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, json.dumps(read(p)))
