#!/usr/bin/env python3
"""What is understood of a Richpeace .dgs / .mkr file: magic, length-prefixed names, plausible float values.  dgsread.py FILE"""
import struct,sys,re
d=open(sys.argv[1],'rb').read()
if d[:4]==b'RPMF': print('RPMF marker file; embedded pattern data at',hex(d.find(b'EGPRp')))
elif d[:5]==b'EGPRp': print('EGPRp pattern file')
else: sys.exit('not a Richpeace file known here')
print('bytes',len(d))
for m in re.finditer(rb'(?s)(?=([\x02-\x40])\x00{0,3})',d):
    o=m.start(); n=d[o]; s=d[o+1:o+1+n]
    if n>=3 and len(s)==n and all(32<=c<127 for c in s): print(f'{o:#06x} string {s.decode()!r}')
a=d.find(bytes.fromhex('a55a58a8'))
if a>=0: print(f'{a:#06x} marker a5 5a 58 a8, next u32 = {struct.unpack_from("<I",d,a+4)[0]}')
# point records: int32 x, int32 y (units 0.001 cm, y downward), 8 zero bytes, int32 1..3
for o in range(0x20,len(d)-20):
    x,y,a,b,c=struct.unpack_from('<iiiii',d,o)
    if a==0 and b==0 and c in (1,2,3) and 100<abs(x)<10**7 and 100<abs(y)<10**7 and x!=65536:
        print(f'{o:#06x} point x={x/1000:g} y={y/1000:g} cm')
