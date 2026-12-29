#!/usr/bin/env python3
"""vsf2d64.py SNAPSHOT.vsf OUT.d64 - a VICE quicksave holds the 1541 disk as GCR; decode it (35 tracks).
Files a program saved after a snapshot was loaded are only there, not in the attached .d64."""
import sys
G = [0x0a,0x0b,0x12,0x13,0x0e,0x0f,0x16,0x17,0x09,0x19,0x1a,0x1b,0x0d,0x1d,0x1e,0x15]
D = {v:i for i,v in enumerate(G)}
def dec(b, lax=False):
    out = bytearray()
    for i in range(0, len(b), 5):
        v = int.from_bytes(b[i:i+5], 'big')
        q = [D.get((v >> s) & 31) for s in range(35, -1, -5)]
        if None in q:
            if not lax: return None
            q = [x or 0 for x in q]
        out += bytes(q[j] << 4 | q[j+1] for j in range(0, 8, 2))
    return bytes(out)
s = open(sys.argv[1], 'rb').read()
spt = [21]*17 + [19]*7 + [18]*6 + [17]*5
off = {}; n = 0
for t, c in enumerate(spt, 1): off[t] = n; n += c
img = bytearray(n*256); got = set()
def after_sync(i):
    j = s.find(b'\xff\xff', i)
    if j < 0: return -1
    while j < len(s) and s[j] == 0xff: j += 1
    return j
m = s.find(b'GCRIMAGE'); pos = m + 22 + 4
tracks = []
for h in range(int.from_bytes(s[m+22:m+26], 'little')):
    n_ = int.from_bytes(s[pos:pos+4], 'little'); tracks.append(s[pos+4:pos+4+n_]); pos += 4 + n_
import re
for t_ in tracks:
    if not t_: continue
    t_ = t_ + t_[:800]
    bits = bin(int.from_bytes(b'\x01' + t_, 'big'))[3:]
    starts = [m_.end() for m_ in re.finditer('1{10,}', bits)]
    if '-v' in sys.argv and len(got) < 700: pass
    def block(i, n):
        w = bits[i:i+n*8]
        return dec(int(w, 2).to_bytes(n, 'big'), n > 10) if len(w) == n*8 else None
    for x, y in zip(starts, starts[1:]):
        h = block(x, 10)
        if h and h[0] == 8 and h[3] in off and h[2] < spt[h[3]-1]:
            d = block(y, 325)
            if d and d[0] == 7 and __import__('functools').reduce(int.__xor__, d[1:257]) == d[257]:
                k = off[h[3]] + h[2]; img[k*256:k*256+256] = d[1:257]; got.add(k)
open(sys.argv[2], "wb").write(img); print(len(got), "of", n, "sectors")
if len(got) < n: print("missing t:s", [(t, k-off[t]) for k in range(n) if k not in got for t in [max(t for t in off if off[t] <= k)]][:30])
