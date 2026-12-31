#!/usr/bin/env python3
"""rsrc.py FILE.rsrc [TYPE...] : list resource types; print MENU, STR#, STR , DITL, SIZE, vers, ALRT/DLOG as text."""
import sys, struct, collections
def resources(d):
    do, mo, dl, ml = struct.unpack(">IIII", d[:16])
    m = d[mo:mo+ml]; tl, nl = struct.unpack(">HH", m[24:28])
    n = struct.unpack(">H", m[tl:tl+2])[0] + 1
    for i in range(n):
        t, c, ro = struct.unpack(">4sHH", m[tl+2+8*i:tl+10+8*i])
        for j in range(c + 1):
            rid, no, off = struct.unpack(">hHI", m[tl+ro+12*j:tl+ro+12*j+8])
            off &= 0xffffff
            ln = struct.unpack(">I", d[do+off:do+off+4])[0]
            name = m[nl+no+1:nl+no+1+m[nl+no]].decode("mac_roman") if no != 0xffff else ""
            yield t.decode("mac_roman"), rid, name, d[do+off+4:do+off+4+ln]
def ps(b, p): return b[p+1:p+1+b[p]].decode("mac_roman").replace("\r", "\\r"), p+1+b[p]
def show(t, rid, name, b):
    if t == "MENU":
        title, p = ps(b, 14); items = []
        while p < len(b) and b[p]:
            s, p = ps(b, p); icon, key, mark, style = b[p:p+4]; p += 4
            items.append(s + (f" [Cmd-{chr(key)}]" if key > 32 else "") + (f" [sub {mark}]" if key == 27 else ""))
        return f"MENU {rid} {title!r}: " + " | ".join(items)
    if t == "STR#":
        p = 2; out = []
        for i in range(struct.unpack(">H", b[:2])[0]):
            s, p = ps(b, p); out.append(s)
        return f"STR# {rid} {name}: " + " | ".join(out)
    if t == "STR ": return f"STR {rid}: {ps(b,0)[0]}"
    if t == "DITL":
        p = 2; out = []
        for i in range(struct.unpack(">h", b[:2])[0] + 1):
            typ, ln = b[p+12], b[p+13]; data = b[p+14:p+14+ln]; p += 14 + ln + (ln & 1)
            if typ & 127 in (4, 5, 6, 8, 16) and data:
                out.append({4:"(btn) ",5:"(chk) ",6:"(rad) ",16:"(edit) "}.get(typ & 127, "") + data.decode("mac_roman").replace("\r", " "))
        return f"DITL {rid} {name}: " + " | ".join(out)
    if t == "SIZE": return f"SIZE {rid}: flags={b[:2].hex()} preferred={struct.unpack('>I',b[2:6])[0]//1024}K minimum={struct.unpack('>I',b[6:10])[0]//1024}K"
    if t == "vers": return f"vers {rid}: {ps(b,6)[0]} / {ps(b, ps(b,6)[1])[0]}"
    if t == "TEXT": return f"TEXT {rid} {name}: " + b.decode("mac_roman").replace("\r", " ")[:300]
    return f"{t} {rid} {name} ({len(b)} bytes)"
def safe(*r):
    try: return show(*r)
    except Exception as e: return f"{r[0]} {r[1]} {r[2]} (unreadable: {e})"
d = open(sys.argv[1], "rb").read()
if d[:4] == b"\x00\x05\x16\x07":
    for i in range(struct.unpack(">H", d[24:26])[0]):
        e, o, l = struct.unpack(">III", d[26+12*i:38+12*i])
        if e == 2: d = d[o:o+l]; break
res = list(resources(d))
if len(sys.argv) == 2:
    print(dict(collections.Counter(r[0] for r in res)))
for r in res:
    if r[0] in sys.argv[2:]:
        print(safe(*r))
