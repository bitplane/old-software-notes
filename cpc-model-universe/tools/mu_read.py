#!/usr/bin/env python3
"""mu_read.py FILE... [--obj | --svg]   read models saved by Model Universe (Arnor, Amstrad CPC, 1986).

FILE is the file as it is on the CPC disk, with or without its 128-byte AMSDOS header, or a whole
.dsk image (CPC data or system format; every model on it is read).  See ../format.md.
"""
import sys

KEY = bytes.fromhex("ab2cedea6c373fec9bdf7a0c3bd46df504440311df598f21737acc83dd306a30d38f02f0606b94e4b7f303a86088f043e88e43a0ca843153f31fc9e8adc0ba6d9308d46a2cb20727c099ee89afc353ab2b345c2f13eeaa2cd9f4bc12b3c51c6801202cfa77a6b5a4fc9bf1325bc370778536be5b8cc8b5c2f00b980f369dd896")


def amsdos_body(d):
    """strip the AMSDOS header, if there is one"""
    if len(d) > 128 and sum(d[:67]) & 0xFFFF == d[67] | d[68] << 8:
        if d[18] != 0x57:
            raise ValueError("AMSDOS file type &%02X is not a model (&57)" % d[18])
        return d[128:128 + (d[24] | d[25] << 8)]
    return d


def number(b):
    """4 bytes: mantissa word (signed), exponent (signed byte), mantissa extension byte"""
    m = int.from_bytes(b[0:2], "little", signed=True) * 256 + b[3]
    e = b[2] - 256 if b[2] > 127 else b[2]
    return m / 2 ** 23 * 2 ** e


def word(b, signed=False):
    return int.from_bytes(b[:2], "little", signed=signed)


def read(data):
    body = amsdos_body(data)
    p = bytes(c ^ KEY[i % 128] for i, c in enumerate(body))
    nl, nv = word(p), word(p[2:])
    if len(p) < 26 + nl + nv or nl % 2 or nv % 12:
        raise ValueError("not a Model Universe model")
    lines = [(p[4 + i] - 1, p[5 + i] - 1) for i in range(0, nl, 2)]
    v0 = 4 + nl
    verts = [tuple(number(p[v0 + i + j:]) for j in (0, 4, 8)) for i in range(0, nv, 12)]
    g = p[v0 + nv:v0 + nv + 22]
    state = dict(lines=g[0], verts=g[1],
                 position=tuple(word(g[6 + 2 * i:], True) for i in range(3)),
                 last_factor=(g[12] - 256 if g[12] > 127 else g[12]) / 10,
                 # bytes 13-16 are the size of the number typed; byte 12's sign says times or divided by
                 scale=1 / number(g[13:17]) if g[12] > 127 else number(g[13:17]),
                 extend_from=(g[18], g[19]))        # lines, vertices: where the next EXTEND starts
    return verts, lines, state


def dsk_files(path):
    d = open(path, "rb").read()
    ext = d[:8] == b"EXTENDED"
    off, tracks = 0x100, []
    for i in range(d[0x30] * d[0x31]):
        size = d[0x34 + i] * 256 if ext else d[0x32] + 256 * d[0x33]
        h, t = d[off:off + 256], {}
        p = off + 256
        for k in range(h[0x15] if size else 0):
            e = h[0x18 + 8 * k:0x20 + 8 * k]
            n = e[6] | e[7] << 8 if ext else 128 << h[0x14]
            t[e[2]] = d[p:p + n]
            p += n
        tracks.append(t)
        off += size
    tracks = tracks[::d[0x31]]
    reserved = 2 if min(tracks[0], default=0xC1) & 0xC0 == 0x40 else 0
    data = b"".join(t[s] for t in tracks[reserved:] for s in sorted(t))
    ents = {}
    for i in range(64):
        e = data[32 * i:32 * i + 32]
        if len(e) == 32 and e[0] < 16:
            name = bytes(c & 127 for c in e[1:9]).decode("latin1").rstrip()
            x = bytes(c & 127 for c in e[9:12]).decode("latin1").rstrip()
            ents.setdefault(name + ("." + x if x else ""), []).append((e[12] + 32 * e[14], e[15], e[16:32]))
    for name, ex in sorted(ents.items()):
        yield name, b"".join(b"".join(data[1024 * a:1024 * a + 1024] for a in al if a)[:rc * 128]
                             for _, rc, al in sorted(ex))


def n(x):
    return "%g" % round(x, 4)


if __name__ == "__main__":
    opts = [a for a in sys.argv[1:] if a.startswith("--")]
    for path in (a for a in sys.argv[1:] if not a.startswith("--")):
        if path.lower().endswith(".dsk"):
            items = [(path + ":" + nm, b) for nm, b in dsk_files(path)
                     if len(b) > 128 and b[18] == 0x57 and not nm.endswith(".BAK")]
        else:
            items = [(path, open(path, "rb").read())]
        for name, data in items:
            verts, lines, st = read(data)
            if "--obj" in opts:
                print("#", name)
                for v in verts:
                    print("v", *map(n, v))
                for a, b in lines:
                    print("l", a + 1, b + 1)
            elif "--svg" in opts:     # front view (x right, y up)
                pts = [(v[0], -v[1]) for v in verts] or [(0, 0)]
                xs, ys = zip(*pts)
                print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%g %g %g %g">' %
                      (min(xs) - 10, min(ys) - 10, max(xs) - min(xs) + 20, max(ys) - min(ys) + 20))
                for a, b in lines:
                    print('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="black"/>' % (*pts[a], *pts[b]))
                print("</svg>")
            else:
                print("%s: %d lines, %d vertices, position %s, scale %s, extend from line %d vertex %d" %
                      (name, len(lines), len(verts), st["position"], n(st["scale"]), *st["extend_from"]))
                for a, b in lines:
                    print("  (%s) - (%s)" % (",".join(map(n, verts[a])), ",".join(map(n, verts[b]))))
