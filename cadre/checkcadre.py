#!/usr/bin/env python3
"""checkcadre.py FOLDER - compare each model NAME.FEM with the program's own text reports NAME*.TXT and NAME-R*.TXT,
and each static NAME.DTA with the displacements printed in NAME-R*.TXT."""
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
from readcadre import read, lines_of

NUM = r"-?\d+(?:\.\d*)?(?:[Ee][+-]?\d+)?"

def near(a, b, tol):
    return abs(a - b) <= tol * max(abs(a), abs(b)) + 1e-12

def section(L, start, stop):
    out, on = [], False
    for l in L:
        if l.startswith(start): on = True; continue
        if on and stop and l.startswith(stop): break
        if on: out.append(l)
    return out

def values(line):
    return [float(v) for v in re.findall(NUM, line.replace("->", " "))]

def main(folder):
    n_in = n_res = 0
    bad = []
    for f in sorted(glob.glob(os.path.join(folder, "*.FEM"))):
        name = os.path.basename(f)[:-4]
        m = read(f)
        for txt in sorted(glob.glob(os.path.join(folder, name + "*.TXT"))):
            tail = os.path.basename(txt)[len(name):]
            L = lines_of(txt)
            if re.fullmatch(r"(-s\d)?\.TXT", tail):        # the model printed out
                rows = [values(l) for l in section(L, "Nodal Coordinates", "Element Definition") if values(l)]
                if len(rows) != len(m["nodes"]):
                    bad.append((txt, "nodes: %d, model has %d" % (len(rows), len(m["nodes"])))); continue
                for r, node in zip(rows, m["nodes"]):       # printed to 4 decimals, short of room for big numbers
                    if len(r) == 4 and not all(abs(a - b) <= 6e-5 for a, b in zip(r[1:], node["pos"])):
                        bad.append((txt, "node %s: printed %s, file %s" % (node["id"], r[1:], node["pos"])))
                n_in += 1
            elif re.fullmatch(r"-R(-s\d)?\.TXT", tail):     # the results
                dta = f[:-4] + ".DTA"
                if not os.path.exists(dta): continue
                d = read(dta)
                if d["kind"] == "static":
                    rows = [values(l) for l in section(L, "Nodal Displacements", "Element Nodal Forces")]
                    rows = [r for r in rows if len(r) == 7]
                    want = d["movements"][:len(rows)]
                    if not rows or len(rows) != len([x for x in m["nodes"] if not x["unjoined"]]):
                        bad.append((txt, "%d rows of movements" % len(rows))); continue
                    big = max([abs(v) for r in want for v in r] + [0])
                    for r, w in zip(rows, want):
                        if not all(near(a, b, 2e-3) or abs(a - b) <= 1e-6 * big for a, b in zip(r[1:], w)):
                            bad.append((txt, "node %s: printed %s, DTA %s" % (r[0], r[1:], w)))
                else:
                    text = " ".join(L)
                    for fq in d["frequencies"]:
                        found = [float(v) for v in re.findall(NUM, text)]
                        if not any(near(v, fq, 2e-3) for v in found):
                            bad.append((txt, "frequency %r not printed" % fq))
                n_res += 1
    for b in bad:
        print(os.path.basename(b[0]), b[1])
    print(n_in, "model reports and", n_res, "result reports compared,", len(bad), "differences")

main(sys.argv[1])
