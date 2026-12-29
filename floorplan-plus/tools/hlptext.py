#!/usr/bin/env python3
"""Print the text of a Windows 3.1 .HLP file, one topic after another.  python3 -I hlptext.py FILE.HLP"""
import struct, sys

b = open(sys.argv[1], 'rb').read()
u16 = lambda d, o: struct.unpack_from('<H', d, o)[0]
i32 = lambda d, o: struct.unpack_from('<i', d, o)[0]
assert i32(b, 0) == 0x35F3F, 'not a help file'

def internal(off):
    return b[off + 9:off + 9 + i32(b, off + 4)]

def directory():
    d = internal(i32(b, 4))
    assert u16(d, 0) == 0x293B
    psize = u16(d, 4); total = struct.unpack_from('<h', d, 30)[0]; levels = u16(d, 32)
    pages = d[38:]
    page = struct.unpack_from('<h', d, 26)[0]
    for _ in range(levels - 1):                       # descend to the first leaf
        page = struct.unpack_from('<h', pages, page * psize + 4)[0]
    files = {}
    while page != -1:
        o = page * psize
        n = u16(pages, o + 2); nxt = struct.unpack_from('<h', pages, o + 6)[0]; o += 8
        for _ in range(n):
            e = pages.index(b'\0', o); files[pages[o:e].decode('latin1')] = i32(pages, e + 1); o = e + 5
        page = nxt
    return files

def lz77(d):
    out = bytearray(); i = 0
    while i < len(d):
        flags = d[i]; i += 1
        for bit in range(8):
            if i >= len(d): break
            if flags & (1 << bit):
                w = u16(d, i); i += 2
                for _ in range((w >> 12) + 3): out.append(out[-((w & 0xfff) + 1)])
            else: out.append(d[i]); i += 1
    return bytes(out)

f = directory()
s = internal(f['|SYSTEM']); minor = u16(s, 2); flags = u16(s, 10) if minor > 16 else 0
bsize = 2048 if flags & 8 or minor <= 16 else 4096; packed = minor > 16 and flags & 12
phrases = []
if '|Phrases' in f:
    p = internal(f['|Phrases']); n = u16(p, 0)
    head = 8 if minor > 16 else 4
    offs = [u16(p, head + 2 * k) for k in range(n + 1)]
    data = p[head + 2 * (n + 1):]
    if minor > 16: data = lz77(data)
    phrases = [data[offs[k] - offs[0]:offs[k + 1] - offs[0]] for k in range(n)]
t = internal(f['|TOPIC'])
blocks = [t[o + 12:o + bsize] for o in range(0, len(t), bsize)]
if packed: blocks = [lz77(x) for x in blocks]

def read(blk, off, n):
    if minor <= 16: return flat[off:off + n]
    out = blocks[blk][off:off + n]
    while len(out) < n and blk + 1 < len(blocks):
        blk += 1; out += blocks[blk][:n - len(out)]
    return out

flat = b''.join(blocks)
pos = i32(t, 4)                                        # FirstTopicLink of block 0
seen = set()
while pos >= 12 and pos not in seen:
    seen.add(pos)
    if minor > 16:                                     # 3.1: block * 0x4000 + offset
        blk, off = divmod(pos - 12, 0x4000)
        if blk >= len(blocks): break
    else: blk, off = 0, pos - 12 * (pos // bsize + 1)  # 3.0: file offset, minus block headers
    h = read(blk, off, 21)
    if len(h) < 21: break
    size, len2, _prev, nxt, len1 = struct.unpack_from('<iiiii', h); rtype = h[20]
    d = read(blk, off, size); text = d[len1:size]
    if phrases and len2 > size - len1:
        out = bytearray(); i = 0
        while i < len(text):
            c = text[i]
            if 0 < c < 16:
                k = 256 * (c - 1) + text[i + 1]; i += 2
                out += phrases[k // 2] + (b' ' if k & 1 else b'')
            else: out.append(c); i += 1
        text = bytes(out)
    parts = [x for x in text.decode('cp1252', 'replace').split('\0') if x]
    if rtype == 2 and parts: print('\n=== ' + parts[0])
    elif parts: print(''.join(parts))
    pos = nxt if minor > 16 else pos + nxt
