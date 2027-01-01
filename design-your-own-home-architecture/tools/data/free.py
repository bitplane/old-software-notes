#!/usr/bin/env python3
"""free.py IMAGE.2mg NAME... : delete files from the root or one folder of a ProDOS image (to make room on a work copy)."""
import sys, struct
p = sys.argv[1]; raw = bytearray(open(p,'rb').read()); off = struct.unpack('<I', raw[24:28])[0] if raw[:4]==b'2IMG' else 0
def blk(n): return raw[off+n*512:off+n*512+512]
def ptrs(n): b=blk(n); return [b[i]|b[i+256]<<8 for i in range(256)]
bm = struct.unpack('<H', blk(2)[0x27:0x29])[0]
def release(n):
    if n: raw[off+bm*512+n//8] |= 0x80 >> (n%8)
def tree(st,key):
    if st==2:
        for x in ptrs(key): release(x)
    elif st==3:
        for x in ptrs(key):
            if x: tree(2,x)
    release(key)
def entries(key):
    n=key
    while n:
        b=blk(n)
        for i in range(13):
            o=off+n*512+4+i*39
            st,ln=raw[o]>>4, raw[o]&15
            if st and st<0xE: yield o, st, raw[o+1:o+1+ln].decode()
        n=struct.unpack('<H',b[2:4])[0]
def delete(dirkey, path):
    head,_,rest=path.partition('/')
    for o,st,name in entries(dirkey):
        if name.upper()!=head.upper(): continue
        key=struct.unpack('<H',raw[o+17:o+19])[0]
        if rest: return delete(key,rest)
        if st==5:
            k=blk(key)
            for f in (0,256):
                if struct.unpack('<H',k[f+1:f+3])[0]: tree(k[f], struct.unpack('<H',k[f+1:f+3])[0])
            release(key)
        else: tree(st,key)
        raw[o]=0
        c=off+dirkey*512+4+0x21; raw[c:c+2]=struct.pack('<H', struct.unpack('<H',raw[c:c+2])[0]-1)
        return print('deleted',path)
    print('not found',path)
for a in sys.argv[2:]: delete(2,a)
open(p,'wb').write(raw)
