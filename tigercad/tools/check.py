"""check.py FOLDER : read every .tgc with tgcread.py and compare its lines, arcs and circles with TigerCad's own DXF beside it."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tgcread
def dxf(p):
    v = [l.strip() for l in open(p, encoding="cp1252")]; out = []; cur = None
    for c, x in zip(v[::2], v[1::2]):
        if c == "0":
            cur = [x, {}]; out.append(cur)
        elif cur: cur[1][c] = x
    r = []
    for t, g in out:
        f = lambda *k: tuple(float(g[i]) for i in k)
        if t == "LINE": r.append(("line",) + f("10","20","11","21"))
        elif t == "CIRCLE": r.append(("circle",) + f("10","20","40"))
        elif t == "ARC": r.append(("arc",) + f("10","20","40","50","51"))
    return r
def native(p):
    r = []
    for e in tgcread.read(p)["elements"]:
        if e["type"] == "line": r.append(("line", *e["line"]))
        elif e["type"] == "arc":
            if abs(abs(e["sweep_deg"]) - 360) < 1e-6: r.append(("circle", *e["centre"], e["radius"]))
            else: r.append(("arc", *e["centre"], e["radius"], e["from_deg"], e["from_deg"] + e["sweep_deg"]))
    return r
def same(a, b):
    if a[0] != b[0]: return False
    for i, (x, y) in enumerate(zip(a[1:], b[1:])):
        d = abs(x - y)
        if a[0] == "arc" and i > 2: d = abs((x - y + 180) % 360 - 180)
        if d > 1e-3 + 1e-6 * abs(x): return False
    return True
if __name__ == "__main__":
    bad = n = 0
    for f in sorted(os.listdir(sys.argv[1])):
        if not f.endswith(".tgc"): continue
        n += 1; p = os.path.join(sys.argv[1], f)
        try:
            rank = lambda e: ("line", "arc", "circle").index(e[0])      # the DXF has all arcs before all circles
            a, b = sorted(native(p), key=rank), sorted(dxf(p[:-3] + "dxf"), key=rank)
            if len(a) != len(b) or not all(map(same, a, b)):
                bad += 1; print("DIFFERS", f, len(a), len(b), [x for x in zip(a, b) if not same(*x)][:2])
        except Exception as e: bad += 1; print("ERROR", f, e)
    print(n, "drawings,", bad, "differ")
