#!/usr/bin/env python3
"""hlp2txt.py FILE.HLP  - plain text of a Windows 3.x help file, one '=== PAGE title' block per topic."""
import struct, sys, re
d = open(sys.argv[1], 'rb').read()
L = lambda o, b=d: struct.unpack_from('<I', b, o)[0]
H = lambda o, b=d: struct.unpack_from('<H', b, o)[0]
def intfile(off):
    used = L(off + 4); return d[off + 9:off + 9 + used]
def directory():
    b = intfile(L(4)); page = H(4, b); root = H(26, b); levels = H(32, b); pages = b[38:]
    n = root
    for _ in range(levels - 1): n = struct.unpack_from('<h', pages, n * page + 4)[0]
    files = {}
    while n != -1:
        p = pages[n * page:(n + 1) * page]; cnt = H(2, p); o = 8
        for _ in range(cnt):
            e = p.index(b'\0', o); files[p[o:e].decode('latin1')] = L(e + 1, p); o = e + 5
        n = struct.unpack_from('<h', p, 6)[0]
    return files
def lz77(b):
    out = bytearray(); i = 0
    while i < len(b):
        flags = b[i]; i += 1
        for bit in range(8):
            if i >= len(b): break
            if flags >> bit & 1:
                v = b[i] | b[i+1] << 8; i += 2
                pos = len(out) - (v & 0xfff) - 1
                for k in range((v >> 12) + 3): out.append(out[pos + k])
            else: out.append(b[i]); i += 1
    return bytes(out)
files = directory()
sysf = intfile(files['|SYSTEM']); minor = H(2, sysf); flags = H(10, sysf)
block = 4096 if not (minor > 16 and flags == 8) else 2048
compressed = minor > 16 and flags in (4, 8)
phrases = []
if '|Phrases' in files:
    p = intfile(files['|Phrases'])
    n = H(0, p); o = 4
    if minor > 16: size = L(4, p); o = 8
    offs = [H(o + 2*i, p) for i in range(n + 1)]
    data = p[o + 2*(n+1):]
    if minor > 16: data = lz77(data)
    base = offs[0]
    phrases = [data[offs[i]-base:offs[i+1]-base] for i in range(n)]
hall = None
if '|PhrIndex' in files:
    x = intfile(files['|PhrIndex']); img = intfile(files['|PhrImage'])
    magic, n, csize, isize, icsize = struct.unpack_from('<5I', x, 0); bits = H(24, x) & 15
    if isize != icsize: img = lz77(img)
    stream = x[28:]; bp = 0
    def getbit():
        global bp
        b = stream[bp >> 3] >> (bp & 7) & 1; bp += 1; return b
    offs = [0]
    for _ in range(n):
        v = 1
        while getbit(): v += 1 << bits
        for k in range(bits):
            if getbit(): v += 1 << k
        offs.append(offs[-1] + v)
    hall = [img[offs[i]:offs[i+1]] for i in range(n)]
def unphrase(b, want):
    out = bytearray(); i = 0
    while i < len(b) and len(out) < want:
        c = b[i]; i += 1
        if hall is not None:
            if not c & 1: out += hall[c >> 1]
            elif c & 3 == 1: out += hall[128 + (c >> 2) * 256 + b[i]]; i += 1
            elif c & 7 == 3: k = (c >> 3) + 1; out += b[i:i+k]; i += k
            elif c & 15 == 7: out += b' ' * ((c >> 4) + 1)
            else: out += b'\0' * ((c >> 4) + 1)
        elif 0 < c < 16:
            v = 256 * (c - 1) + b[i]; i += 1
            out += phrases[v >> 1]
            if v & 1: out += b' '
        else: out.append(c)
    return bytes(out)
topic = intfile(files['|TOPIC'])
data = bytearray()
for o in range(0, len(topic), block):
    chunk = topic[o+12:o+block]
    data_block = lz77(chunk) if compressed else chunk
    data += data_block + b'\0' * ((0x4000 - len(data_block)) if compressed else 0)
step = 0x4000 if compressed else block - 12
# walk the topic links block by block
pos = L(0 + 4, topic) if False else None
first = L(4, topic)  # FirstTopicLink of block 0
def offset(p):  # topic position -> offset in data
    b, o = divmod(p - 12, 0x4000)
    return b * step + o
p = first; seen = set()
while p != 0xffffffff and p not in seen:
    seen.add(p); o = offset(p)
    if o + 21 > len(data): break
    bsize, dlen2, prev, nxt, dlen1, rtype = struct.unpack_from('<5IB', data, o)
    if bsize < 21: break
    rec = bytes(data[o:o+bsize])
    if len(rec) < bsize: break
    l1 = rec[21:dlen1]; l2 = rec[dlen1:bsize]
    if dlen2 > len(l2) and (phrases or hall): l2 = unphrase(l2, dlen2)
    text = l2.decode('cp1252', 'replace')
    if rtype == 2: print('\n=== PAGE ' + text.split('\0')[0])
    elif rtype in (0x20, 0x23, 1):
        t = re.sub(r'\0+', '\n', text).strip('\n')
        if t: print(t)
    if minor <= 16: p = p + nxt if nxt else 0xffffffff
    else: p = nxt
    if p in (0, 0xffffffff): break
