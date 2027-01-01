#!/usr/bin/env python3
"""shr.py FILE OUT.ppm : an Apple IIGS super hi-res screen file (ProDOS $C1, 32768 bytes: what Save Paint Files writes)."""
import sys, struct
d=open(sys.argv[1],'rb').read(); assert len(d)==32768
pal=[[struct.unpack('<H',d[0x7E00+32*p+2*c:0x7E00+32*p+2*c+2])[0] for c in range(16)] for p in range(16)]
rows=[]; modes=set()
for y in range(200):
    scb=d[0x7D00+y]; modes.add(640 if scb&0x80 else 320); P=pal[scb&15]; row=[]
    for b in d[y*160:y*160+160]:
        if scb&0x80: row+=[P[base+((b>>s)&3)] for base,s in ((8,6),(12,4),(0,2),(4,0))]
        else: row+=[P[b>>4]]*2+[P[b&15]]*2
    rows.append(row)
open(sys.argv[2],'wb').write(b'P6\n640 200\n255\n'+bytes(v for r in rows for c in r for v in (((c>>8)&15)*17,((c>>4)&15)*17,(c&15)*17)))
print('modes',sorted(modes))
