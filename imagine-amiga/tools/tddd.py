#!/usr/bin/env python3
"""tddd.py FILE... : list the chunks of an Imagine object file (IFF FORM TDDD) and decode the geometry."""
import re, struct, sys
CONTAINERS = {b"FORM", b"OBJ ", b"DESC"}
def fx(b): return [round(v / 65536, 4) for v in struct.unpack(f">{len(b)//4}i", b)]
def walk(d, o, end, depth):
    group = 0  # DESC opens an object, TOBJ closes it; a DESC before the TOBJ is a child
    while o + 8 <= end:
        cid, n = d[o:o+4], struct.unpack(">I", d[o+4:o+8])[0]
        body = d[o+8:o+8+n]; info = ""
        if cid == b"FORM": info = body[:4].decode("latin-1")
        elif cid == b"NAME": info = repr(body.split(b"\0")[0].decode("latin-1"))
        elif cid in (b"POSI", b"SIZE"): info = str(fx(body))
        elif cid == b"AXIS": v = fx(body); info = str([v[i:i+3] for i in range(0, len(v), 3)])
        elif cid in (b"PNTS", b"EDGE", b"FACE"):
            c = struct.unpack(">H", body[:2])[0]
            if cid == b"PNTS": rows = [tuple(fx(body[2+i*12:14+i*12])) for i in range(c)]
            else:
                w = 2 if cid == b"EDGE" else 3
                rows = [struct.unpack(f">{w}H", body[2+i*w*2:2+(i+1)*w*2]) for i in range(c)]
            info = f"{c}: {rows}"
        elif cid in (b"OBJ ", b"DESC"): pass
        elif cid == b"SHP2": k = struct.unpack(">H", body[:2])[0]; info = f"{body.hex()} " + {0: "(perfect sphere)", 2: "(mesh, axis or path)", 5: "(ground)"}.get(k, "")
        elif cid == b"TXT4": info = f"{body.hex()} strings={[m.decode() for m in re.findall(rb'[ -~]{4,}', body)]}"
        elif cid == b"PTH2": info = body.hex()
        elif n <= 24: info = body.hex()
        else: info = body[:12].hex() + "..."
        if cid == b"TOBJ": group -= 1
        print("  " * (depth + group) + f"{cid.decode('latin-1')} {n} {info}")
        if cid == b"DESC": group += 1
        if cid == b"FORM": walk(d, o + 12, o + 8 + n, depth + 1)
        elif cid in CONTAINERS: walk(d, o + 8, o + 8 + n, depth + 1)
        o += 8 + n + (n & 1)
for f in sys.argv[1:]:
    d = open(f, "rb").read(); print(f"== {f.rsplit('/', 1)[-1]} ({len(d)} bytes)")
    walk(d, 0, len(d), 0)
