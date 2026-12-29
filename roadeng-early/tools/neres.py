#!/usr/bin/env python3
"""neres.py FILE.EXE [menu|dialog|string|accel ...]  - print the resources of a 16-bit (NE) Windows program or DLL."""
import struct, sys
u16 = lambda d, o: struct.unpack_from('<H', d, o)[0]
def sz(d, o):
    e = d.index(b'\0', o); return d[o:e].decode('cp1252'), e + 1
def menu(d):
    o, out = 4, []
    def walk(o, depth):
        while o < len(d):
            fl = u16(d, o); o += 2; ident = None
            if not fl & 0x10: ident = u16(d, o); o += 2
            text, o = sz(d, o)
            out.append('  ' * depth + (text.replace('\t', ' | ') or '---') + ('' if ident is None or not text else f'  [{ident}]'))
            if fl & 0x10: o = walk(o, depth + 1)
            if fl & 0x80: break
        return o
    walk(o, 0); return out
CLS = {0x80: 'button', 0x81: 'edit', 0x82: 'static', 0x83: 'list', 0x84: 'scroll', 0x85: 'combo'}
def dialog(d):
    style = struct.unpack_from('<I', d, 0)[0]; n = d[4]; o = 13
    def field(o):
        if d[o] == 0xff: return '#%d' % u16(d, o + 1), o + 3
        return sz(d, o)
    _, o = field(o); _, o = field(o); title, o = sz(d, o)
    if style & 0x40: o += 2; _, o = sz(d, o)
    out = [f'"{title}"']
    for _ in range(n):
        ident = u16(d, o + 8); o += 14
        c = d[o]
        if c & 0x80: cls, o = CLS.get(c, hex(c)), o + 1
        else: cls, o = sz(d, o)
        text, o = field(o); o += 1 + d[o]
        if text or cls not in ('static',): out.append(f'  {cls} [{ident}] {text}')
    return out
def main():
    d = open(sys.argv[1], 'rb').read(); want = sys.argv[2:] or ['menu', 'dialog', 'string', 'accel']
    ne = u16(d, 0x3c); assert d[ne:ne+2] == b'NE'
    t = ne + u16(d, ne + 0x24); shift = u16(d, t); o = t + 2
    types = {4: 'menu', 5: 'dialog', 6: 'string', 9: 'accel'}
    while u16(d, o):
        typ, count = u16(d, o), u16(d, o + 2); o += 8
        for _ in range(count):
            off, ln, _, ident = struct.unpack_from('<4H', d, o); o += 12
            kind = types.get(typ & 0x7fff) if typ & 0x8000 else None
            if kind not in want: continue
            r = d[off << shift:(off << shift) + (ln << shift)]
            if ident & 0x8000: name = ident & 0x7fff
            else: a = t + ident; name = d[a+1:a+1+d[a]].decode('latin1')
            try:
                if kind == 'menu': print(f'== MENU {name}'); print('\n'.join(menu(r)))
                elif kind == 'dialog': x = dialog(r); print(f'== DIALOG {name} ' + x[0]); print('\n'.join(x[1:]))
                elif kind == 'string':
                    p = 0
                    for i in range(16):
                        l = r[p]; p += 1
                        if l: print(f'S {(name-1)*16+i}: ' + r[p:p+l].decode('cp1252').replace('\n', '\\n'))
                        p += l
                else:
                    p = 0
                    while p + 5 <= len(r):
                        f, ev, c = struct.unpack_from('<BHH', r, p); p += 5
                        mods = ''.join(m for b, m in ((0x10, 'Alt+'), (8, 'Ctrl+'), (4, 'Shift+')) if f & b)
                        print(f'ACCEL {mods}{"vk" if f & 1 else "ch"}{ev:#x} -> {c}')
                        if f & 0x80: break
            except Exception as e: print(f'!! {kind} {name}: {e!r}')
main()
