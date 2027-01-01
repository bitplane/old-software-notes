# compare each drawing with the copy the program saved after reopening it: same elements, whatever their order
import sys, re, collections, pathlib
R = pathlib.Path(sys.argv[1])
def elements(p):
    row = lev = None; out = collections.Counter(); inpat = False
    for l in p.read_text("latin1").split("\n"):
        m = re.fullmatch(r"([NVC])(\d+)", l)
        if l == "END": break
        if inpat:
            out["def:" + l] += 1; inpat = l != "Q"; continue
        if l.startswith("P") and len(l) > 1: inpat = True; out["def:" + l] += 1; continue
        if m:
            if m[1] == "N": row = int(m[2])
            if m[1] == "V": lev = int(m[2])
            continue
        if l: out[(row, lev, l)] += 1
    return out
for n in sys.argv[2:]:
    a, b = R / f"{n}.drw", R / "back" / f"{n}.drw"
    if not b.exists(): print("MISSING", n); continue
    A, B = elements(a), elements(b)
    if A != B: print("DIFF", n, "only original:", list((A - B))[:4], "only resaved:", list((B - A))[:4])
print("compared", len(sys.argv) - 2)
