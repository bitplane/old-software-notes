#!/usr/bin/env python3
"""read_3d.py FILE.3D... : polygons of a Versacad3D drawing (HOOPS metafile text), per drawing segment."""
import re, sys
for path in sys.argv[1:]:
    text = open(path, "rb").read().decode("mac_roman").replace("\r", "\n")
    polys, names = [], []
    for m in re.finditer(r'\(Segment "([^"]*)"|\(Polygon \(((?:\s*\([^()]*\))+)\s*\)\)', text):
        if m.group(1) is not None:
            names.append(m.group(1))
        else:
            polys.append([tuple(map(float, p.split())) for p in re.findall(r"\(([^()]*)\)", m.group(2))])
    line = f"{path.split('/')[-1]}: {len(polys)} polygons"
    if polys:
        for i, a in enumerate("xyz"):
            v = [p[i] for q in polys for p in q]
            line += f", {a} {min(v):g}..{max(v):g}"
    print(line)
    print("   segments:", " ".join(n for n in names if not re.match(r"v(aux|front|top|rside)|seg", n)))
