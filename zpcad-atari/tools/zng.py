#!/usr/bin/env python3
"""zng.py FILE.ZNG... : lists the objects of a ZPCAD V1.00 ST drawing (-s: only a count per type)."""
import struct, sys, collections
def num(b):                       # 8 bytes, big-endian: sign, 8-bit exponent (bias 128, mantissa 0.1m), 55-bit mantissa (DEC D)
    q = int.from_bytes(b, 'big'); e = q >> 55 & 255
    return 0.0 if not e else (-1) ** (q >> 63) * (1 + (q & (1 << 55) - 1) / 2**55) * 2.0 ** (e - 129)
NAMES = {'l': ('Line', 'x1 y1 x2 y2'), 'm': ('Line (grouped with next)', 'x1 y1 x2 y2'), 'e': ('Ellarc', 'x y a b w u v'),
         't': ('Text', 'x y h b w sl'), 'p': ('Point', 'x y'), 'S': ('Shade', ''), 'd': ('Detail', ''), 'c': ('Detail (grouped with next)', ''),
         'f': ('Ellarc (grouped with next)', 'x y a b w u v'), 's': ('Text (grouped with next)', 'x y h b w sl'), 'T': ('Shade (grouped with next)', '')}
class Zng:
    def __init__(s, d, out): s.d, s.o, s.out, s.count = d, 0x100, out, collections.Counter()
    def u16(s): v = struct.unpack('>H', s.d[s.o:s.o+2])[0]; s.o += 2; return v
    def vals(s, n):
        v = [round(num(s.d[s.o+8*i:s.o+8*i+8]), 6) for i in range(n)]; s.o += 8 * n; return v
    def head(s): layer, _, a = s.u16(), s.u16(), s.u16(); return f'layer {layer} pen {a & 15} type {a >> 4 & 15} just {a >> 8}'
    def detail(s, depth):                       # header of the drawing itself and of every detail inside it
        pad = '  ' * depth; h = s.head(); box = s.vals(4); unk = s.u16(); mask = s.u16() << 16 | s.u16(); v = s.vals(4); n = s.u16()
        frame = [s.vals(2) for _ in range(n)]
        s.out(f'{pad}Detail {h} area {[round(x, 3) for x in box]} current layer(?) {unk} layers used {[i for i in range(32) if mask >> i & 1]} ref {v} frame {frame}')
    def obj(s, depth):
        pad = '  ' * depth; t = chr(s.u16() & 255)
        if t == '\0': return False
        if t not in NAMES: raise ValueError(f'unknown type {ord(t):#x} at {s.o-2:#x}')
        name, fields = NAMES[t]; s.count[name] += 1
        if t in 'cd':
            s.detail(depth)
            while s.obj(depth + 1): pass        # the detail's own objects end with a type 0
            return True
        head = '' if t == 'p' else s.head()
        if t in 'ST':
            n = s.u16(); s.out(f'{pad}{name} {head}: {n} lines')
            for _ in range(n): s.out(f'{pad}    {s.vals(4)}')
            return True
        v = dict(zip(fields.split(), s.vals(len(fields.split()))))
        if t in 'ts':
            v['font'] = 'ABCDE'[s.u16() % 5]; n = s.u16()
            v['text'] = s.d[s.o:s.o+n].rstrip(b'\0').decode('cp437').replace('\u20a7', '\u00df'); s.o += n                    # no padding: the next record may start at an odd offset
        s.out(f'{pad}{name} {head} {v}'); return True
def read(path, short):
    d = open(path, 'rb').read()
    if d[:4] != b'\xda' * 4: raise ValueError('not a ZNG file')
    z = Zng(d, (lambda x: None) if short else print); print(f'{path}: {len(d)} bytes')
    try:
        assert z.u16() == ord('d'); z.detail(0)
        while z.o + 2 <= len(d) and z.obj(1): pass
    except Exception as e: print('  stopped:', e)
    print('  ', dict(z.count), f'read to {z.o:#x}')
short = '-s' in sys.argv
for p in sys.argv[1:]:
    if p != '-s': read(p, short)
