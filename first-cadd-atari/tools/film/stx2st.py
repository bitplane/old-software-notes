#!/usr/bin/env python3
"""stx2st.py IN.stx OUT.st  - plain sector image from a Pasti file (standard 512-byte sectors only)."""
import struct,sys
d=open(sys.argv[1],'rb').read(); assert d[:4]==b'RSY\0'
n=d[10]; p=16; S={}; odd=[]
for _ in range(n):
    size,fz,cnt,flags,tlen,tno,ttype=struct.unpack_from('<IIHHHBB',d,p)
    t,side=tno&127,tno>>7; q=p+16
    if flags&1:
        desc=q; base=q+16*cnt+fz
        for i in range(cnt):
            off,bp,rt,it,ih,isn,isz,crc,fdc,res=struct.unpack_from('<IHHBBBBHBB',d,desc+16*i)
            if isz!=2 or fdc&0x18 or it!=t: odd.append((t,side,isn,isz,hex(fdc),it))
            if isz==2 and not fdc&0x10: S[(it,ih,isn)]=d[base+off:base+off+512]
    else:
        for i in range(cnt): S[(t,side,i+1)]=d[q+512*i:q+512*i+512]
    p+=size
boot=S[(0,0,1)]; spt,sides=struct.unpack_from('<HH',boot,24); total=struct.unpack_from('<H',boot,19)[0]
out=b''.join(S.get((t,s,i),b'\0'*512) for t in range(total//spt//sides) for s in range(sides) for i in range(1,spt+1))
open(sys.argv[2],'wb').write(out); print('tracks',n,'spt',spt,'sides',sides,'total',total,'odd sectors',len(odd),odd[:6])
