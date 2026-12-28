#!/usr/bin/env python3
"""res.py DIR - print the menus, dialogs and strings of the resources 7z put in DIR/.rsrc"""
import os, struct, sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def sz(b, o):
    e = o
    while u16(b, e): e += 2
    return b[o:e].decode('utf-16le', 'replace'), e + 2

def name_or_ord(b, o):
    if u16(b, o) == 0xFFFF:
        return '#%d' % u16(b, o + 2), o + 4
    return sz(b, o)

def menu(b):
    o = 4 + u16(b, 2)
    def items(o, depth):
        while o < len(b):
            f = u16(b, o); o += 2
            ident = None
            if not f & 0x10:
                ident = u16(b, o); o += 2
            t, o = sz(b, o)
            print('  ' * depth + (t or '-----') + ('' if ident is None else '  [%d]' % ident)
                  + (' (grayed)' if f & 1 else ''))
            if f & 0x10:
                o = items(o, depth + 1)
            if f & 0x80:
                return o
        return o
    items(o, 1)

def dialog(b):
    ex = u16(b, 0) == 1 and u16(b, 2) == 0xFFFF
    if ex:
        style, n = u32(b, 12), u16(b, 16); o = 26
    else:
        style, n = u32(b, 0), u16(b, 8); o = 18
    _, o = name_or_ord(b, o)       # menu
    _, o = name_or_ord(b, o)       # class
    title, o = sz(b, o)
    if style & 0x40:
        o += 6 if ex else 2
        _, o = sz(b, o)
    print('  title: %r' % title)
    for _ in range(n):
        o = (o + 3) & ~3
        if ex:
            st, ident = u32(b, o + 8), u32(b, o + 20); o += 24
        else:
            st, ident = u32(b, o), u16(b, o + 16); o += 18
        cls, o = name_or_ord(b, o)
        text, o = name_or_ord(b, o)
        o += 2 + u16(b, o)
        cls = {'#128': 'button', '#129': 'edit', '#130': 'static', '#131': 'list',
               '#132': 'scroll', '#133': 'combo'}.get(cls, cls)
        print('    %-5d %-18s %r%s%s' % (ident & 0xFFFF, cls, text,
              ' HIDDEN' if not st & 0x10000000 else '', ' DISABLED' if st & 0x08000000 else ''))

root = os.path.join(sys.argv[1], '.rsrc')
for kind in ('MENU', 'DIALOG', 'STRING'):
    d = os.path.join(root, kind)
    if not os.path.isdir(d):
        d = root
        continue
    for n in sorted(os.listdir(d), key=lambda s: (len(s), s)):
        b = open(os.path.join(d, n), 'rb').read()
        print('== %s %s' % (kind, n))
        if kind == 'MENU': menu(b)
        elif kind == 'DIALOG': dialog(b)
        else: print('  ', b.decode('utf-16le', 'replace'))
for f in sorted(os.listdir(root)):
    if f.endswith('string.txt'):
        print(open(os.path.join(root, f), 'rb').read().decode('utf-16', 'replace'))
