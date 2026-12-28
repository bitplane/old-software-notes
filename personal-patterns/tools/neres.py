#!/usr/bin/env python3
"""neres.py FILE.EXE - print the menus, dialogs and string tables of a 16-bit (NE) Windows program"""
import struct, sys
d = open(sys.argv[1], 'rb').read()
u16 = lambda o: struct.unpack_from('<H', d, o)[0]
ne = struct.unpack_from('<I', d, 0x3c)[0]
assert d[ne:ne + 2] == b'NE'
rt = ne + u16(ne + 0x24)
shift = u16(rt)

def z(o):
    e = d.index(b'\0', o)
    return d[o:e].decode('cp1252', 'replace'), e + 1

def rname(v):
    if v & 0x8000:
        return str(v & 0x7fff)
    n = d[rt + v]
    return d[rt + v + 1:rt + v + 1 + n].decode('latin1')

def menu(o, end):
    o += 4
    def items(o, depth):
        while o < end:
            f = u16(o); o += 2
            ident = None
            if not f & 0x10:
                ident = u16(o); o += 2
            t, o = z(o)
            print('  ' * depth + (t.replace('\t', ' <Tab> ') or '-----') + ('' if ident is None else '  [%d]' % ident)
                  + (' (grayed)' if f & 1 else ''))
            if f & 0x10:
                o = items(o, depth + 1)
            if f & 0x80:
                return o
        return o
    items(o, 1)

def dialog(o):
    style = struct.unpack_from('<I', d, o)[0]; n = d[o + 4]; o += 13
    def sz_or_ord(o):
        if d[o] == 0xff:
            return '#%d' % u16(o + 1), o + 3
        return z(o)
    _, o = sz_or_ord(o)
    _, o = z(o)
    title, o = z(o)
    if style & 0x40:
        o += 2
        _, o = z(o)
    print('  title: %r' % title)
    for _ in range(n):
        ident = u16(o + 8); st = struct.unpack_from('<I', d, o + 10)[0]; o += 14
        if d[o] & 0x80:
            cls = {0x80: 'button', 0x81: 'edit', 0x82: 'static', 0x83: 'list', 0x84: 'scroll', 0x85: 'combo'}.get(d[o], hex(d[o])); o += 1
        else:
            cls, o = z(o)
        text, o = sz_or_ord(o)
        o += 1 + d[o]
        print('    %-6d %-14s %r%s' % (ident, cls, text, '' if st & 0x10000000 else ' HIDDEN'))

types = {4: 'MENU', 5: 'DIALOG', 6: 'STRING', 9: 'ACCELERATOR'}
o = rt + 2
while u16(o):
    tid, count = u16(o), u16(o + 2)
    o += 8
    for i in range(count):
        off, length, _, rid = struct.unpack_from('<4H', d, o)
        o += 12
        t = types.get(tid & 0x7fff) if tid & 0x8000 else None
        if not t:
            continue
        off <<= shift; length <<= shift
        print('== %s %s' % (t, rname(rid)))
        if t == 'MENU':
            menu(off, off + length)
        elif t == 'DIALOG':
            dialog(off)
        elif t == 'STRING':
            p = off
            base = ((rid & 0x7fff) - 1) * 16
            for k in range(16):
                n = d[p]; p += 1
                if n:
                    print('   %d %r' % (base + k, d[p:p + n].decode('cp1252', 'replace')))
                p += n
        else:
            p = off
            while True:
                f, key, cmd = d[p], u16(p + 1), u16(p + 3); p += 5
                print('   flags=%#x key=%#x cmd=%d' % (f, key, cmd))
                if f & 0x80: break
