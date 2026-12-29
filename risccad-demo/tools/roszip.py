#!/usr/bin/env python3
"""roszip.py ZIP OUTDIR - unpack a RISC OS zip for RPCEmu's HostFS: the filetype goes after a comma."""
import os,struct,sys,zlib
src,out=sys.argv[1],os.path.abspath(sys.argv[2])
def rtype(x):
    i=0
    while i+4<=len(x):
        tag,n=struct.unpack_from('<HH',x,i); d=x[i+4:i+4+n]; i+=4+n
        if tag==0x4341 and d[:4]==b'ARC0':
            load=struct.unpack_from('<I',d,4)[0]
            if load>>20==0xfff: return '%03x'%((load>>8)&0xfff)
    return None
data=open(src,'rb').read()
e=data.rindex(b'PK\x05\x06'); n,size,off=struct.unpack_from('<HII',data,e+10)
base=e-size-off; q=base+off
for _ in range(n):
    f=struct.unpack_from('<4sHHHHHHIIIHHHHHII',data,q)
    flags,method,csize,usize,nl,xl,cl,lho=f[3],f[4],f[8],f[9],f[10],f[11],f[12],f[16]
    name=data[q+46:q+46+nl]; x=data[q+46+nl:q+46+nl+xl]; q+=46+nl+xl+cl
    if name.endswith(b'/'): continue
    h=base+lho; lnl,lxl=struct.unpack_from('<HH',data,h+26); s0=h+30+lnl+lxl
    raw=data[s0:s0+csize]
    body=raw if method==0 else zlib.decompress(raw,-15) if method==8 else None
    if body is None: print('METHOD',method,name); continue
    parts=name.split(b'/')
    if any(p in (b'',b'.',b'..') for p in parts): continue
    t=rtype(x)
    pth=os.path.join(out.encode(),*parts)
    if t: pth+=b','+t.encode()
    os.makedirs(os.path.dirname(pth),exist_ok=True)
    open(pth,'wb').write(body)
    print(t or '---', len(body), name.decode('latin-1'))
