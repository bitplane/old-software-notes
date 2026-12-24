#!/usr/bin/env python3
"""pickset.py ALL OUT - copy the drawings worth keeping: the program's own formats, DXF, DWG and small IGES files, and a few of the rest."""
import sys, os, shutil, re
A, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); n = z = 0
for f in sorted(os.listdir(A)):
    b, e = f.rsplit('.', 1); p = os.path.join(A, f); s = os.path.getsize(p)
    base = re.sub(r'-(97|2000|3000|v\d)$', '', b)
    keep = e in ('dcd', 'dc2', 'dc3', 'dxf', 'dwg') or (e == 'dc' and (b.endswith('-97') or base in ('mixed', 'layers', 'symbols', 'flat', 'empty', 'lines', 'dimensions', 'elliptical', 'double-lines'))) \
        or (e == 'igs' and s < 40000) or (e in ('wrl', 'rib', 'wmf') and base in ('mixed', 'flat', 'plan', 'goblet'))
    if base in ('e1', 'l1', 't1') or f == 'mixed-4.dcd' or (base == 'mixed' and b == 'mixed' and e in ('dxf', 'dwg')): keep = False
    if e in ('dxf',) and base in ('hatches',) : keep = False
    if keep: shutil.copy2(p, O); n += 1; z += s
print(n, 'files', z)
