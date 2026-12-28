#!/usr/bin/env python3
# winhlp.py FILE.HLP OUT.txt - text of every topic in a Windows 3.1/95 help file (titles, paragraphs, tables as tabs,
# [bitmap] where a picture is). Written for Garment Designer's GDHELP.HLP.
import struct, sys
d = open(sys.argv[1], 'rb').read()
assert struct.unpack_from('<I', d, 0)[0] == 0x00035F3F, 'not a help file'
def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def i32(b, o): return struct.unpack_from('<i', b, o)[0]
def ifile(off):
    res, used = struct.unpack_from('<ii', d, off)
    return d[off+9:off+9+used]
dirb = ifile(i32(d, 4))
page_size = u16(dirb, 4); root = u16(dirb, 26); levels = u16(dirb, 32)
pages = dirb[38:]
page = root
for _ in range(levels-1):
    page = struct.unpack_from('<h', pages, page*page_size+4)[0]
files = {}
while page != -1:
    p = page*page_size
    n = u16(pages, p+2); nxt = struct.unpack_from('<h', pages, p+6)[0]; q = p+8
    for _ in range(n):
        e = pages.index(b'\0', q); name = pages[q:e].decode('latin1')
        files[name] = i32(pages, e+1); q = e+5
    page = nxt
def lz77(data):
    out = bytearray(); i = 0
    while i < len(data):
        flags = data[i]; i += 1
        for bit in range(8):
            if i >= len(data): break
            if flags >> bit & 1:
                w = u16(data, i); i += 2
                pos = (w & 0xfff)+1; ln = (w >> 12)+3
                for _ in range(ln): out.append(out[-pos])
            else:
                out.append(data[i]); i += 1
    return bytes(out)
sysf = ifile(files['|SYSTEM'])
minor, major = u16(sysf, 2), u16(sysf, 4); flags = u16(sysf, 10)
compressed = minor > 16 and flags in (4, 8)
block = 2048 if (minor > 16 and flags == 8) else 4096
phrases = []; hall = False
if '|PhrIndex' in files:
    hall = True
    pi = ifile(files['|PhrIndex']); img = ifile(files['|PhrImage'])
    _, entries, csize, isize, icsize, _ = struct.unpack_from('<6i', pi, 0)
    bc = u16(pi, 24) & 15
    bits = pi[28:]; pos = 0
    def getbit():
        global pos
        b = bits[pos >> 3] >> (pos & 7) & 1; pos += 1; return b
    if isize != icsize: img = lz77(img)
    off = 0; offs = [0]
    for _ in range(entries):
        n = 1
        while getbit(): n += 1 << bc
        for j in range(bc):
            if getbit(): n += 1 << j
        off += n; offs.append(off)
    phrases = [img[offs[i]:offs[i+1]] for i in range(entries)]
elif '|Phrases' in files:
    ph = ifile(files['|Phrases']); num = u16(ph, 0); o = 4 if minor > 16 else 4
    if minor > 16:
        total = i32(ph, 4); tab = 8
        offs = struct.unpack_from('<%dH' % (num+1), ph, tab)
        body = lz77(ph[tab+2*(num+1):])
    else:
        offs = struct.unpack_from('<%dH' % (num+1), ph, 4)
        body = ph[4+2*(num+1):]
    base = 2*(num+1)
    phrases = [body[offs[i]-base:offs[i+1]-base] for i in range(num)]
def expand(s):
    out = bytearray(); i = 0
    while i < len(s):
        c = s[i]; i += 1
        if hall:
            if not c & 1: out += phrases[c//2]
            elif c & 3 == 1: out += phrases[128 + (c//4)*256 + s[i]]; i += 1
            elif c & 7 == 3:
                n = c//8+1; out += s[i:i+n]; i += n
            elif c & 15 == 7: out += b' '*(c//16+1)
            else: out += b'\0'*(c//16+1)
        else:
            if 0 < c < 16:
                k = (c-1)*256 + s[i]; i += 1
                out += phrases[k//2] + (b' ' if k & 1 else b'')
            else: out.append(c)
    return bytes(out)
topic = ifile(files['|TOPIC'])
stream = []  # decompressed blocks, padded to 0x4000
for b in range(0, len(topic), block):
    body = topic[b+12:b+block]
    stream.append(lz77(body) if compressed else body)
dsize = 0x4000 if minor > 16 else block-12   # positions count 16384 a block, even uncompressed (4084 bytes of data each)
def read(posn, n):
    out = bytearray()
    blk, off = divmod(posn-12, dsize)
    while len(out) < n and blk < len(stream):
        chunk = stream[blk][off:off+n-len(out)]
        out += chunk; blk += 1; off = 0
    return bytes(out)
class R:
    def __init__(s, b): s.b = b; s.o = 0
    def u8(s): v = s.b[s.o]; s.o += 1; return v
    def u16(s): v = u16(s.b, s.o); s.o += 2; return v
    def cword(s):  # compressed unsigned short
        if s.b[s.o] & 1: return s.u16() >> 1
        return s.u8() >> 1
    def cint(s):
        if s.b[s.o] & 1: return (s.u16() >> 1) - 0x4000
        return (s.u8() >> 1) - 0x40
    def clong(s):
        if s.b[s.o] & 1:
            v = struct.unpack_from('<I', s.b, s.o)[0]; s.o += 4; return (v >> 1) - 0x40000000
        return (s.u16() >> 1) - 0x4000
def display(rtype, l1, l2):
    r = R(l1); strs = l2.split(b'\0'); k = 0; out = []
    def nxt():
        nonlocal k
        if k < len(strs): out.append(strs[k].decode('cp1252', 'replace'))
        k += 1
    r.clong()
    if rtype in (0x20, 0x23): r.cword()
    cols = 0
    if rtype == 0x23:
        cols = r.u8(); tt = r.u8()
        if tt in (0, 2): r.o += 2
        r.o += 4*cols
    while r.o < len(l1):
        if rtype == 0x23:
            col = struct.unpack_from('<h', l1, r.o)[0]; r.o += 2
            if col == -1: break
            r.o += 3
        r.o += 4
        bits = r.u16()
        if bits & 1: r.clong()
        for m in (2, 4, 8, 16, 32, 64):
            if bits & m: r.cint()
        if bits & 0x100: r.o += 3
        if bits & 0x200:
            for _ in range(r.cint()):
                if r.cword() & 0x4000: r.cword()
        while r.o < len(l1):
            nxt()
            c = r.u8()
            if c == 0xff: break
            if c == 0x20: r.o += 4
            elif c == 0x21: r.o += 2
            elif c == 0x80: r.o += 2
            elif c == 0x81: out.append('\n')
            elif c == 0x82: out.append('\n')
            elif c == 0x83: out.append('\t')
            elif c in (0x86, 0x87, 0x88):
                t = r.u8(); size = r.clong()
                if t == 0x22: r.cword()
                r.o += size; out.append('[bitmap]')
            elif c == 0x89: pass
            elif c == 0x8b: out.append(' ')
            elif c == 0x8c: out.append('-')
            elif c in (0xc8, 0xcc): n = r.u16(); r.o += n
            elif c in (0xe0, 0xe1, 0xe2, 0xe3, 0xe6, 0xe7): r.o += 4
            elif c in (0xea, 0xeb, 0xee, 0xef): n = r.u16(); r.o += n
            else: out.append('<?cmd %02x?>' % c); break
        if rtype != 0x23: break
        out.append('\t|\t')
    return ''.join(out)
out = []; posn = 12; ntop = 0; bad = 0; seen = set()
while posn not in seen:
    seen.add(posn)
    h = read(posn, 21)
    if len(h) < 21: break
    bsize, dlen2, prev, nxtb, dlen1, rtype = struct.unpack_from('<5iB', h, 0)
    l1 = read(posn+21, dlen1-21)
    # LinkData may continue into the next block
    l2 = read(posn+dlen1, bsize-dlen1)
    if dlen2 > bsize-dlen1: l2 = expand(l2)
    l2 = l2[:dlen2]
    try:
        if rtype == 2:
            title = l2.split(b'\0')[0].decode('cp1252', 'replace'); ntop += 1
            out.append(f'\n\n=== {ntop}. {title} ===\n')
        elif rtype in (1, 0x20, 0x23):
            out.append(display(rtype, l1, l2))
    except Exception as e:
        bad += 1; out.append(f'[parse error {e}] ' + l2.replace(b'\0', b' ').decode('cp1252', 'replace') + '\n')
    if minor > 16:
        if nxtb <= 0: break
        posn = nxtb
    else:
        if nxtb <= 0: break
        posn = posn + nxtb if minor <= 16 else nxtb
open(sys.argv[2], 'w').write(''.join(out))
print(sorted(files)[:40]); print('minor', minor, 'flags', flags, 'topics', ntop, 'bad records', bad)
