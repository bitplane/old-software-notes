# check.py FINE_DIR [REOPENED_DIR] : compare the reader's values with the typed numbers, and what Imagine re-saved
import os, re, struct, sys
here = os.path.dirname(os.path.abspath(__file__)); exec(open(here + "/table.py").read())
fine = sys.argv[1]; again = sys.argv[2] if len(sys.argv) > 2 else None
def fx(b): return tuple(v/65536 for v in struct.unpack(f">{len(b)//4}i", b))
def parse(path):
    d = open(path, "rb").read(); objs = []; tree = []
    def walk(o, end):
        while o + 8 <= end:
            c, n = d[o:o+4].decode("latin-1"), struct.unpack(">I", d[o+4:o+8])[0]; b = d[o+8:o+8+n]
            if c == "FORM": walk(o+12, o+8+n)
            elif c == "OBJ ": walk(o+8, o+8+n)
            elif c == "DESC": objs.append({"np":0,"ne":0,"nf":0,"tex":[]}); tree.append("<"); walk(o+8, o+8+n)
            elif c == "TOBJ": tree.append(">")
            elif objs:
                x = objs[-1]
                if c == "NAME": x["name"] = b.split(b"\0")[0].decode("latin-1"); tree.append(x["name"])
                elif c in ("POSI", "SIZE", "AXIS", "BBOX"): x[{"POSI":"posi","SIZE":"size","AXIS":"axis","BBOX":"bbox"}[c]] = fx(b)
                elif c == "PNTS": v = fx(b[2:]); x["pnts"] = [v[i:i+3] for i in range(0, len(v), 3)]; x["np"] = len(x["pnts"])
                elif c == "EDGE": x["ne"] = struct.unpack(">H", b[:2])[0]; x["edges"] = b
                elif c == "FACE": x["nf"] = struct.unpack(">H", b[:2])[0]; x["faces"] = b
                elif c == "TXT4": x["tex"].append((b[178:196].split(b"\0")[0].decode(), fx(b[196:200])[0]) + fx(b[62:70]))
                elif c == "FGR3": k = struct.unpack(">H", b[:2])[0]; x[c] = (b[2:20].split(b"\0")[0].decode(), list(struct.unpack(f">{k}H", b[20:20+2*k])))
                else: x[c] = b.hex()
            o += 8 + n + (n & 1)
    walk(0, len(d)); return objs, " ".join(t for t in tree)
def near(a, b, tol=0.002):
    if isinstance(a, (int, float)): return abs(a-b) <= tol
    if isinstance(a, (tuple, list)): return len(a) == len(b) and all(near(p, q, tol) for p, q in zip(a, b))
    return a == b
bad = 0
for f, _, _, _, exp in T:
    objs, tree = parse(f"{fine}/{f}"); x = objs[0]
    for k, v in exp.items():
        if k == "tree": got = tree; ok = tree == v
        elif k == "pt": got = {i: x["pnts"][i] for i in v}; ok = all(near(v[i], x["pnts"][i]) for i in v)
        elif k == "clst_differs": got = x.get("CLST"); ok = got != "0002ffffffffffff"
        else: got = x.get(k, "" if k == "name" else None); ok = got is not None and near(v, got)
        if not ok: bad += 1; print("BAD", f, k, "want", v, "got", got)
    for o in objs:   # BBOX is min and max of the points in the object's own axes
        if "pnts" in o and "bbox" in o:
            ax = [o["axis"][i:i+3] for i in (0, 3, 6)]
            loc = [[sum((p[j]-o["posi"][j])*a[j] for j in range(3)) for a in ax] for p in o["pnts"]]
            bb = [min(l[i] for l in loc) for i in range(3)] + [max(l[i] for l in loc) for i in range(3)]
            if not near(bb, o["bbox"], 0.05): print("BBOX differs", f, [round(v,2) for v in bb], [round(v,2) for v in o["bbox"]])
def dxf(path):
    l = open(path).read().replace("\r", "").split("\n"); return [(l[i].strip(), l[i+1].strip()) for i in range(0, len(l)-1, 2)]
for f, _, src, ent, layers, cols in D:
    p = dxf(f"{fine}/{f}"); objs, _ = parse(f"{fine}/{src}")
    kinds = [v for c, v in p if c == "0"]; L = {v for c, v in p if c == "8"}; C = {v for c, v in p if c == "62"}
    pts = []; cur = None
    for c, v in p:
        if c == "0": cur = {"k": v}; pts.append(cur)
        elif cur is not None: cur[c] = v
    if ent == "3DFACE": got = [tuple(float(e[str(a)]) for a in (10+i, 20+i, 30+i)) for e in pts if e["k"] == "3DFACE" for i in range(3)]
    else: got = [(float(e["10"]), float(e["20"]), float(e["30"])) for e in pts if e["k"] == "VERTEX" and int(e.get("70", 0)) & 64]
    want = [q for o in objs for q in o.get("pnts", [])]
    ok = ent in kinds and L == layers and C == cols and all(any(near(g, w, 0.002) for w in want) for g in got) and all(any(near(g, w, 0.002) for g in got) for w in want)
    if not ok: bad += 1; print("BAD", f, ent in kinds, L, C, len(got), len(want))
print("values checked:", len(T), "iob,", len(D), "dxf; wrong:", bad)
if again:
    n = same = 0
    for f in [t[0] for t in T] + [d[0] for d in D]:
        out = f if f.endswith(".iob") else f + ".iob"
        if not os.path.exists(f"{again}/{out}"): print("NOT REOPENED", f); continue
        n += 1
        if not f.endswith(".iob"):
            o, t = parse(f"{again}/{out}"); print("dxf-in", f, t, [(x["np"], x["ne"], x["nf"]) for x in o]); continue
        (a, ta), (b, tb) = parse(f"{fine}/{f}"), parse(f"{again}/{out}")
        diff = [k for x, y in zip(a, b) for k in set(x) | set(y) if k not in x or k not in y or not near(x[k], y[k], 0.001)]
        if ta == tb and len(a) == len(b) and not diff: same += 1
        else: print("CHANGED on re-save", f, ta, "|", tb, sorted(set(diff)))
    print("reopened", n, "; iob re-saved with the same values", same)
