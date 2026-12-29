"""menus.py FILE.exe|dll: print PE menu and dialog resources (standard templates only)."""
import sys, struct
d = open(sys.argv[1], "rb").read()
pe = struct.unpack_from("<I", d, 0x3c)[0]
nsec, optsz = struct.unpack_from("<H", d, pe+6)[0], struct.unpack_from("<H", d, pe+20)[0]
secs = [struct.unpack_from("<8sIIII", d, pe+24+optsz+40*i) for i in range(nsec)]
def off(rva):
    for n, vs, va, rs, rp in secs:
        if va <= rva < va+max(vs, rs): return rva-va+rp
rsrc = off(struct.unpack_from("<I", d, pe+24+96+16)[0])
def entries(o):
    a, b = struct.unpack_from("<HH", d, rsrc+o+12)
    return [struct.unpack_from("<II", d, rsrc+o+16+8*i) for i in range(a+b)]
def leaves(o, path=()):
    for name, to in entries(o):
        if to & 0x80000000: yield from leaves(to & 0x7fffffff, path+(name,))
        else:
            rva, size = struct.unpack_from("<II", d, rsrc+to); yield path+(name,), d[off(rva):off(rva)+size]
def wz(b, p):
    s = ""
    while p+1 < len(b) and b[p:p+2] != b"\0\0": s += chr(struct.unpack_from("<H", b, p)[0]); p += 2
    return s, p+2
def menu(b, p, depth):
    while p < len(b):
        f = struct.unpack_from("<H", b, p)[0]; p += 2
        if not f & 0x10: mid = struct.unpack_from("<H", b, p)[0]; p += 2
        s, p = wz(b, p)
        print("  "*depth + (s or "---") + ("" if f & 0x10 or not s else f"  [{mid}]") + (" (grayed)" if f & 1 else ""))
        if f & 0x10: p = menu(b, p, depth+1)
        if f & 0x80: break
    return p
for path, b in leaves(0):
    if path[0] == 4: print(f"== MENU {path[1] & 0xffff}"); menu(b, 4, 1)
    if path[0] == 5:
        ex = b[2:4] == b"\xff\xff"
        texts = [t for t in b.decode("utf-16le", "ignore").split("\0") if len(t) > 1 and t.isprintable()]
        print(f"== DIALOG {path[1] & 0xffff}: " + " | ".join(texts))
    if path[0] == 6:
        p = 0; base = ((path[1] & 0xffff)-1)*16
        for i in range(16):
            n = struct.unpack_from("<H", b, p)[0]; p += 2
            if n: print(f"STR {base+i}: " + b[p:p+2*n].decode("utf-16le").replace("\n", " // "))
            p += 2*n
