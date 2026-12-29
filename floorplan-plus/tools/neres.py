#!/usr/bin/env python3
"""List the menus, dialogs, strings and accelerators of a 16-bit Windows (NE) program.
Usage: python3 -I neres.py PROGRAM.EXE [menu|dialog|string|accel]"""
import struct, sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def resources(b):
    ne = u32(b, 0x3c)
    tab = ne + u16(b, ne + 0x24)
    shift = u16(b, tab); o = tab + 2
    while u16(b, o):
        typ, n = u16(b, o), u16(b, o + 2); o += 8
        for _ in range(n):
            off, ln, _fl, rid = struct.unpack_from('<HHHH', b, o); o += 12
            if rid & 0x8000: name = rid & 0x7fff
            else:
                p = tab + rid; name = b[p+1:p+1+b[p]].decode('latin1')
            t = typ & 0x7fff if typ & 0x8000 else b[tab+typ+1:tab+typ+1+b[tab+typ]].decode('latin1')
            yield t, name, b[off << shift:(off << shift) + (ln << shift)]

def sz(d, o):
    e = d.index(b'\0', o); return d[o:e].decode('cp1252', 'replace'), e + 1

def menu(d):
    o = 4
    def level(o, depth):
        while True:
            f = u16(d, o); o += 2
            ident = None
            if not f & 0x10: ident = u16(d, o); o += 2
            s, o = sz(d, o)
            print('  ' * depth + (s.replace('\t', '  [key] ') or '----') + (f'  ({ident})' if ident else ''))
            if f & 0x10: o = level(o, depth + 1)
            if f & 0x80: return o
    level(o, 1)

def dialog(d):
    style = u32(d, 0); n = d[4]; o = 13
    def name(o):
        if d[o] == 0xff: return f'#{u16(d, o+1)}', o + 3
        return sz(d, o)
    _menu, o = name(o); _cls, o = name(o); title, o = sz(d, o)
    if style & 0x40: o += 2; _f, o = sz(d, o)
    print(f'  "{title}"')
    for _ in range(n):
        x, y, w, h, cid = struct.unpack_from('<HHHHH', d, o); o += 10
        st = u32(d, o); o += 4
        c = d[o]
        if c & 0x80:
            cls = {0x80:'button',0x81:'edit',0x82:'static',0x83:'list',0x84:'scroll',0x85:'combo'}.get(c, hex(c)); o += 1
        else: cls, o = sz(d, o)
        text, o = name(o); o += 1 + d[o]
        if cls == 'button':
            cls = {0:'button',1:'defbutton',2:'check',3:'check',4:'radio',5:'3state',6:'3state',7:'group',9:'radio'}.get(st & 15, 'button')
        print(f'    {cls} {cid}: {text!r}')

def main():
    b = open(sys.argv[1], 'rb').read()
    want = sys.argv[2] if len(sys.argv) > 2 else 'menu'
    kind = {'menu': 4, 'dialog': 5, 'string': 6, 'accel': 9}[want]
    for t, name, d in resources(b):
        if t != kind: continue
        if kind == 4: print(f'MENU {name}'); menu(d)
        elif kind == 5:
            print(f'DIALOG {name}'); 
            try: dialog(d)
            except Exception as e: print('  ?', e)
        elif kind == 6:
            o = 0
            for i in range(16):
                if o >= len(d): break
                n = d[o]; s = d[o+1:o+1+n].decode('cp1252', 'replace'); o += 1 + n
                if s: print((name - 1) * 16 + i, repr(s))
        else:
            for o in range(0, len(d), 5):
                f, k, i = struct.unpack_from('<BHH', d, o)
                print(f'key={k} flags={f & 0x7f:#x} -> {i}')
                if f & 0x80: break
main()
