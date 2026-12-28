#!/usr/bin/env python3
# peres.py EXE OUT.txt - dump menus, dialogs, string tables, accelerators and version info from a PE file
import struct, sys
d = open(sys.argv[1], 'rb').read()
out = open(sys.argv[2], 'w')
pe = struct.unpack_from('<I', d, 0x3c)[0]
nsec = struct.unpack_from('<H', d, pe+6)[0]
opt = pe+24
secs = []
so = opt + struct.unpack_from('<H', d, pe+20)[0]
for i in range(nsec):
    vs, va, rs, rp = struct.unpack_from('<IIII', d, so+40*i+8)
    secs.append((va, max(vs, rs), rp))
def off(rva):
    for va, s, rp in secs:
        if va <= rva < va+s: return rp + rva - va
    raise ValueError(hex(rva))
rsrc = off(struct.unpack_from('<I', d, opt+96+16)[0])
def wstr(o):
    e = o
    while d[e:e+2] != b'\0\0': e += 2
    return d[o:e].decode('utf-16le'), e+2
def entries(o):
    nn, ni = struct.unpack_from('<HH', d, o+12)
    for i in range(nn+ni):
        name, val = struct.unpack_from('<II', d, o+16+8*i)
        if name & 0x80000000:
            p = rsrc + (name & 0x7fffffff); l = struct.unpack_from('<H', d, p)[0]
            name = d[p+2:p+2+2*l].decode('utf-16le')
        yield name, val
def leaves():
    for t, v in entries(rsrc):
        for n, v2 in entries(rsrc + (v & 0x7fffffff)):
            for lang, v3 in entries(rsrc + (v2 & 0x7fffffff)):
                rva, size = struct.unpack_from('<II', d, rsrc+v3)
                yield t, n, lang, off(rva), size
def menu(o, depth):
    while True:
        flags = struct.unpack_from('<H', d, o)[0]; o += 2
        ident = None
        if not flags & 0x10:
            ident = struct.unpack_from('<H', d, o)[0]; o += 2
        s, o = wstr(o)
        state = ''.join(n for b, n in ((1, ' [grayed]'), (8, ' [checked]'), (2, ' [inactive]')) if flags & b)
        out.write('  '*depth + (s.replace('\t', ' <TAB> ') or '---') + (f'  ({ident})' if ident else '') + state + '\n')
        if flags & 0x10: o = menu(o, depth+1)
        if flags & 0x80: return o
def sz(o):
    v = struct.unpack_from('<H', d, o)[0]
    if v == 0xffff: return '#%d' % struct.unpack_from('<H', d, o+2)[0], o+4
    return wstr(o)
CLS = {0x80:'button',0x81:'edit',0x82:'static',0x83:'listbox',0x84:'scrollbar',0x85:'combobox'}
def dialog(o, base):
    ex = struct.unpack_from('<HH', d, o) == (1, 0xffff)
    if ex:
        style = struct.unpack_from('<I', d, o+12)[0]; n, x, y, w, h = struct.unpack_from('<HhhHH', d, o+16); p = o+26
    else:
        style = struct.unpack_from('<I', d, o)[0]; n, x, y, w, h = struct.unpack_from('<HhhHH', d, o+8); p = o+18
    _, p = sz(p); _, p = sz(p); title, p = sz(p)
    if style & 0x40:
        p += 6 if ex else 2
        _, p = wstr(p)
    out.write(f'  title={title!r} {w}x{h}\n')
    for i in range(n):
        p = base + ((p - base + 3) & ~3)
        if ex:
            _, _, st = struct.unpack_from('<III', d, p); x, y, w, h, cid = struct.unpack_from('<hhHHI', d, p+12); p += 24
        else:
            st = struct.unpack_from('<I', d, p)[0]; x, y, w, h, cid = struct.unpack_from('<hhHHH', d, p+8); p += 18
        if struct.unpack_from('<H', d, p)[0] == 0xffff:
            c = struct.unpack_from('<H', d, p+2)[0]; c = CLS.get(c, c); p += 4
        else: c, p = wstr(p)
        text, p = sz(p)
        extra = struct.unpack_from('<H', d, p)[0]; p += 2 + extra
        if c == 'button':
            c = {0:'button',1:'defbutton',2:'checkbox',3:'checkbox',4:'radio',5:'3state',6:'3state',7:'group',9:'radio',11:'ownerdraw'}.get(st & 0xf, 'button')
        out.write(f'    {c:10} {cid:6} ({x},{y}) {text!r}\n')
for t, n, lang, o, size in leaves():
    if t == 4:
        out.write(f'MENU {n} lang {lang}\n'); hdr = struct.unpack_from('<H', d, o+2)[0]; menu(o+4+hdr, 1)
    elif t == 5:
        out.write(f'DIALOG {n} lang {lang}\n'); dialog(o, o)
    elif t == 6:
        p = o
        for i in range(16):
            l = struct.unpack_from('<H', d, p)[0]; p += 2
            if l:
                out.write(f'STRING {(n-1)*16+i}: {d[p:p+2*l].decode("utf-16le")!r}\n'); p += 2*l
    elif t == 9:
        for i in range(size//8):
            fl, key, cmd, _ = struct.unpack_from('<HHHH', d, o+8*i)
            mods = ''.join(m for b, m in ((8, 'Ctrl+'), (16, 'Alt+'), (4, 'Shift+')) if fl & b)
            out.write(f'ACCEL {n}: {mods}{("VK_%#x" % key) if fl & 1 else chr(key)} -> {cmd}\n')
    elif t == 16:
        out.write('VERSION ' + ' | '.join(x for x in d[o:o+size].decode('utf-16le', 'replace').split('\0') if x.isprintable() and len(x) > 1) + '\n')
    else:
        out.write(f'OTHER type {t} name {n} size {size}\n')
