#!/usr/bin/python3 -I
# hpgl2svg.py FILE.PFL [OUT.svg] : draw the PU/PD/SP moves of a DynaCADD HP 7580 plot file, print the pens and extents.
import re, sys
text = open(sys.argv[1], encoding="latin-1").read()
pen, pos, paths, used = 0, (0, 0), [], {}
for cmd, args in re.findall(r"(PU|PD|SP|LT)([-0-9,]*)", text):
    n = [int(v) for v in args.split(",") if v not in ("", "-")]
    if cmd == "SP": pen = n[0] if n else 0
    elif cmd in ("PU", "PD"):
        for p in zip(n[::2], n[1::2]):
            if cmd == "PD": paths.append((pen, pos, p)); used[pen] = used.get(pen, 0) + 1
            pos = p
xs = [v[0] for p in paths for v in p[1:]]; ys = [v[1] for p in paths for v in p[1:]]
print("segments per pen:", used, "extent:", min(xs), min(ys), max(xs), max(ys))
x0, y0, w, h = min(xs) - 300, max(ys) + 300, max(xs) - min(xs) + 600, max(ys) - min(ys) + 600
col = ["black", "black", "red", "green", "blue", "magenta", "brown", "orange"]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w//8}" height="{h//8}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="white"/>']
out += [f'<line x1="{a[0]-x0}" y1="{y0-a[1]}" x2="{b[0]-x0}" y2="{y0-b[1]}" stroke="{col[p % 8]}" stroke-width="16"/>' for p, a, b in paths]
if len(sys.argv) > 2: open(sys.argv[2], "w").write("\n".join(out) + "</svg>\n")
