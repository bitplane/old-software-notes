#!/usr/bin/env python3
"""read3d.py FILE... - read a TechSoft Perspectives "3Dobject" file (RISC OS type &C0B)."""
import struct,sys
def read(p):
    d=open(p,'rb').read(); w=lambda o:struct.unpack_from('<I',d,o)[0]
    ov,oe=w(64),w(68); nv,ne=w(ov),w(oe)
    if not (ov+4+12*nv<=len(d) and oe+4+4*ne<=len(d)): raise ValueError('counts run past the end')
    V=[struct.unpack_from('<iii',d,ov+4+12*i) for i in range(nv)]
    E=[(w(oe+4+4*i)&0xffff,w(oe+4+4*i)>>16) for i in range(ne)]
    return d,ov,oe,V,E
for p in sys.argv[1:]:
    d,ov,oe,V,E=read(p)
    bad=sum(a>=len(V) or b>=len(V) for a,b in E)
    print(p.rsplit('/',1)[-1],len(d),'bytes; vertices',len(V),'at',ov,'; edges',len(E),'at',oe,'; bad edges',bad)
    print('  range /51.2:',[(min(v[i] for v in V)/51.2,max(v[i] for v in V)/51.2) for i in range(3)])
    nz=[i for i in range(0,128,4) if d[i:i+4]!=bytes(4)]
    print('  header words:',{i:hex(struct.unpack_from('<I',d,i)[0]) for i in nz}, 'first 8 bytes:',d[:8])
