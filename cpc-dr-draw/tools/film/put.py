#!/usr/bin/env python3
"""put.py BASE.dsk OUT.dsk FILE... : copy of a CPC system/data disk with only the named host files on it (boot tracks kept)."""
import sys, os
base, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]
d = bytearray(open(base,'rb').read()); ext = d[:8] == b'EXTENDED'
nt, ns = d[0x30], d[0x31]; off = 0x100; tr = []
for i in range(nt*ns):
    size = d[0x34+i]*256 if ext else d[0x32] + 256*d[0x33]
    if not size: tr.append({}); continue
    h = d[off:off+256]; p = off+256; t = {}
    for k in range(h[0x15]):
        e = h[0x18+8*k:0x20+8*k]; n = (e[6] | e[7]<<8) if ext else 128 << h[0x14]
        t[e[2]] = (p, n); p += n
    tr.append(t); off += size
tr = tr[::ns]
res = {0x41: 2, 0xC1: 0}[min(tr[0])]
secs = [tr[t][s] for t in range(res, len(tr)) for s in sorted(tr[t])]   # 512 bytes each, 2 per 1K block
nblocks = len(secs)//2
directory = bytearray(b'\xe5'*2048); data = {}; blk = 2; ent = 0
for f in names:
    b = open(f,'rb').read(); b += b'\x1a' * (-len(b) % 128)
    nm, _, x = os.path.basename(f).upper().partition('.')
    recs = len(b)//128
    for n in range(max(1, (recs+127)//128)):
        rc = min(128, recs - n*128); chunk = b[n*16384:(n+1)*16384]
        al = []
        for q in range(0, len(chunk), 1024):
            if blk >= nblocks: sys.exit('disk full at ' + f)
            data[blk] = chunk[q:q+1024]; al.append(blk); blk += 1
        if ent >= 64: sys.exit('directory full')
        e = bytes([0]) + nm.ljust(8).encode() + x.ljust(3).encode() + bytes([n,0,0,rc]) + bytes(al).ljust(16, b'\0')
        directory[32*ent:32*ent+32] = e; ent += 1
data[0] = directory[:1024]; data[1] = directory[1024:]
for k in range(nblocks):
    b = bytes(data.get(k, b'\xe5'*1024)).ljust(1024, b'\x1a')
    for j in range(2):
        p, n = secs[2*k+j]; d[p:p+512] = b[512*j:512*j+512]
open(out,'wb').write(d)
print('%s: %d files, %dK of %dK used' % (out, len(names), blk, nblocks))
