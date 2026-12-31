"""read3dl.py FILE.3dl [OTHER.3dl]: what is in a Sierra LandDesigner 3D 7.0 design (see ../format.md).
Lot size, class names, every outline (position, size, height above ground, segments in feet), notes with their font,
library paths. With two files: also the byte ranges that differ. parse(path) returns the same as a dict."""
import sys, struct, re, difflib, math

def decls(d):
    """MFC class declarations: FF FF, u16 schema (0), u16 name length, name."""
    out = []
    for m in re.finditer(rb"\xff\xff\x00\x00", d):
        n = int.from_bytes(d[m.start()+4:m.start()+6], "little")
        name = d[m.start()+6:m.start()+6+n]
        if 0 < n < 64 and len(name) == n and name.startswith(b"BTW"):
            out.append((m.start(), m.start()+6+n, name.decode("latin1")))
    return out

def segments(d, at, known):
    """One segment record at `at`: class tag, u32 type (2 line, 4 Bezier), 4 or 8 floats."""
    if d[at:at+4] == b"\xff\xff\x00\x00":
        n = int.from_bytes(d[at+4:at+6], "little"); name = d[at+6:at+6+n]
        if not name.endswith(b"Segment"): return None
        p = at+6+n; tag = None
    else:
        tag = d[at:at+2]
        if len(tag) < 2 or not tag[1] & 0x80: return None
        p = at+2
    if p+4 > len(d): return None
    kind = struct.unpack_from("<I", d, p)[0]
    if kind not in (2, 4) or p+4+8*kind > len(d): return None
    v = struct.unpack_from(f"<{2*kind}f", d, p+4)
    if not all(abs(x) < 1e5 for x in v): return None
    return kind, v, p+4+8*kind

def outlines(d):
    out, i, known = [], 4, set()
    while i < len(d)-10:
        n = struct.unpack_from("<I", d, i)[0]
        if 0 < n <= 5000:
            p, segs = i+4, []
            for _ in range(n):
                s = segments(d, p, known)
                if not s: break
                segs.append((s[0], s[1])); p = s[2]
            if len(segs) == n and i >= 87:
                h = i-87                      # the geometry record starts 87 bytes before the segment count
                x, z, y, w, ht, dp = struct.unpack_from("<6f", d, h)
                above = struct.unpack_from("<f", d, i-4)[0]
                angle = struct.unpack_from("<f", d, h+24)[0]     # radians, clockwise on screen
                ow, oh, od = struct.unpack_from("<3f", d, i-16)  # size as first drawn; the segments are in that size
                sx, sy = w/ow if ow else 1, dp/od if od else 1
                c, sn = math.cos(angle), math.sin(angle)
                absolute = []
                for kind, v in segs:
                    pts = [(round(x + c*v[k]*sx - sn*v[k+1]*sy, 2), round(y + sn*v[k]*sx + c*v[k+1]*sy, 2))
                           for k in range(0, len(v), 2)]
                    absolute.append(("line" if kind == 2 else "bezier", pts))
                out.append(dict(at=h, x=round(x, 3), y=round(y, 3), z=round(z, 3), width=round(w, 3),
                                height=round(ht, 3), depth=round(dp, 3),
                                angle=round(math.degrees(angle), 2), drawn=(round(ow, 3), round(od, 3)), above=round(above, 3), segments=absolute))
                i = p; continue
        i += 1
    return out

def notes(d):
    """Note labels: a LOGFONT (tag EF 07) with, before it, the arrowhead flag (D9 07) and the text (D8 07, absent
    when the text is empty), and after it the text colour, background colour and a "no border" flag."""
    out = []
    for m in re.finditer(rb"\xef\x07(?=.\xff\xff\xff\x00\x00\x00\x00)", d, re.S):
        q = m.start()
        if q+74 > len(d): continue
        arrow, text, end = None, "", None
        if d[q-10:q-8] == b"\xd9\x07":
            arrow = d[q-8]; end = q-14                          # 04 00 00 00 sits between text and D9 07
            j = d.rfind(b"\xd8\x07", max(0, q-4000), end)
            if j >= 0 and b"\0" not in d[j+2:end-1] and d[end-1] == 0:
                text = d[j+2:end-1].decode("cp1252", "replace")
        height, width, esc, orient, weight = struct.unpack_from("<5i", d, q+2)
        italic, underline, strike, charset = d[q+22:q+26]
        face = d[q+30:q+62].split(b"\0")[0].decode("cp1252", "replace")
        out.append(dict(at=q, text=text, arrow=arrow, font=face, lfheight=height, weight=weight, italic=bool(italic),
                        underline=bool(underline), strikeout=bool(strike), colour=d[q+62:q+65].hex(),
                        background=d[q+66:q+69].hex(), border=not struct.unpack_from("<I", d, q+70)[0]))
    return out

def paths(d):
    """Length-prefixed strings with a slash in them: the library entry an object was made from."""
    out = []
    for i in range(len(d)-4):
        n = d[i]; s = d[i+1:i+1+n]
        if n >= 5 and len(s) == n and b"/" in s and re.fullmatch(rb"[ -~]+", s): out.append(s.decode())
    return out

def parse(path):
    d = open(path, "rb").read()
    if d[5:23] != b"BTW Landscape File": raise ValueError(path + ": not a BTW Landscape File")
    return dict(size=len(d), lot=tuple(round(v, 3) for v in struct.unpack_from("<2f", d, 0x73)),
                classes=[n[3:] for _, _, n in decls(d)], outlines=outlines(d), notes=notes(d), paths=paths(d))

if __name__ == "__main__":
    r = parse(sys.argv[1])
    print(sys.argv[1], r["size"], "bytes; lot", r["lot"], "ft")
    print(" classes:", " ".join(r["classes"]))
    for o in r["outlines"]:
        print(f" outline @{o['at']:#06x} centre x={o['x']} y={o['y']} z={o['z']} size {o['width']} x {o['depth']} x h{o['height']} above {o['above']} angle {o['angle']} drawn {o['drawn']}")
        for s in o["segments"][:40]: print("   ", s[0], s[1])
    for n in r["notes"]: print(" note", n)
    print(" paths:", "; ".join(r["paths"]))
    if len(sys.argv) > 2:
        a, b = open(sys.argv[1], "rb").read(), open(sys.argv[2], "rb").read()
        for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if t != "equal": print(f"  {i1:#06x} {a[i1:i2].hex()[:48] or '-'} -> {j1:#06x} {b[j1:j2].hex()[:48] or '-'}")
