"""Hex and numbers of one section: python3 -I sec.py FILE KIND [BUILDING] [-f] (-f: every f32/f64 that looks like a size)"""
import sys, struct
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0]); from acp import *
b=rd(sys.argv[1]); k=int(sys.argv[2]); a=int(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3]!='-f' else 0
s=[b[o:o+l] for i,A,K,o,l,_ in table(b) if o and K==k and A==a][0]
if '-f' in sys.argv:
    for i in range(len(s)-3):
        x=struct.unpack_from('<f',s,i)[0]
        if 0.004<abs(x)<3000 and abs(x*1000-round(x*1000))<2e-3*max(1,abs(x)): print('%5d f32 %g'%(i,round(x,4)))
        if i<=len(s)-8:
            x=struct.unpack_from('<d',s,i)[0]
            if 0.004<abs(x)<3000 and abs(x*1000-round(x*1000))<1e-5: print('%5d f64 %g'%(i,x))
else: hexd(s,0,24)
