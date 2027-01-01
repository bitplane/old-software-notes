#!/usr/bin/env python3
"""tddd.py FILE... : list the chunks of an Imagine object file (IFF FORM TDDD) and decode the geometry."""
import struct, sys
CONTAINERS = {b"FORM", b"OBJ ", b"DESC"}
def fx(b): return [round(v / 65536, 4) for v in struct.unpack(f">{len(b)//4}i", b)]
def texture(b):
    """TXT4: u16 0, axis position 3 fix, axis vectors 9 fix, axis size 3 fix, 16 parameters fix (offset 62), 16 bytes of
    per-parameter flags (126), label (178), mix value fix (196), path length byte (200), path."""
    p = fx(b[2:126]); mix = fx(b[196:200])[0]; path = b[201:201 + b[200]].decode("latin-1")
    label = b[178:196].split(b"\0")[0].decode("latin-1")
    return f"{label!r} path={path!r} mix={mix} pos={p[:3]} size={p[12:15]} params={p[15:]}"
def subgroup(b):
    """FGR3: u16 number of faces, name (18), that many u16 face numbers, 8 bytes not decoded."""
    c = struct.unpack(">H", b[:2])[0]; faces = struct.unpack(f">{c}H", b[20:20 + 2 * c])
    return f"{b[2:20].split(bytes(1))[0].decode('latin-1')!r} faces={list(faces)} rest={b[20 + 2 * c:].hex()}"
def surface(b):
    """PRP2: brightness, hardness, roughness, shininess, (index of refraction - 1) * 100, draw mode, Phong, unknown."""
    return (f"brightness={b[0]} hardness={b[1]} roughness={b[2]} shininess={b[3]} refr={1 + b[4] / 100:.2f} "
            f"draw={ {0: 'full', 1: 'bounding box', 2: 'quick edges'}.get(b[5], b[5])} phong={b[6]}")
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
        elif cid == b"SHP2":
            k, lamp = struct.unpack(">HH", body[:4]); info = f"{body.hex()} " + {0: "(perfect sphere)", 2: "(mesh, axis or path)", 5: "(ground)"}.get(k, "") + (" (light)" if lamp else "")
        elif cid == b"BBOX": v = fx(body); info = f"min {v[:3]} max {v[3:]}"
        elif cid == b"PRP2": info = surface(body)
        elif cid == b"FOGL": info = f"fog length {fx(body)[0]}"
        elif cid == b"EFLG": c = struct.unpack(">H", body[:2])[0]; info = f"{c}: {body[2:2+c].hex()} (8f = sharp edge)"
        elif cid == b"FGR3": info = subgroup(body)
        elif cid == b"TXT4": info = texture(body)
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
