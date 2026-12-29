#!/usr/bin/env python3
"""Summarise Piste 5 text outputs: .dxf (entities per layer), .TRF (block headers), .DVT (change points)."""
import collections, re, sys
for name in sys.argv[1:]:
    lines = open(name, encoding="cp1252").read().splitlines()
    ext = name.rsplit(".", 1)[-1].lower()
    print(name)
    if ext == "dxf":
        pairs = [(a.strip(), b.strip()) for a, b in zip(lines[::2], lines[1::2])]
        count, inside = collections.Counter(), False
        for i, (code, val) in enumerate(pairs):
            if (code, val) == ("2", "ENTITIES"):
                inside = True
            elif (code, val) == ("0", "ENDSEC"):
                inside = False
            elif inside and code == "0":
                count[val, next((v for c, v in pairs[i + 1:i + 6] if c == "8"), "?")] += 1
        for key, n in sorted(count.items()):
            print("  %-10s %-16s %d" % (*key, n))
    elif ext == "dvt":
        for line in lines:
            if line.strip():
                print("  s=%s left=%s right=%s" % tuple(line.split()[:3]))
    elif ext == "trf":
        for no, line in enumerate(lines, 1):
            if re.match(r"^ [ \d]\d [ \d]*(320|400) *\d+ *$", line):
                print("  line %d header: %r" % (no, line.rstrip()))
