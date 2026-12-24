"""Runs of f64 after each version text in a section: python3 -I f64.py FILE KIND TAG BYTES [BUILDING]"""
import sys, struct
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0]); from acp import *
b=rd(sys.argv[1]); k=int(sys.argv[2]); tag=sys.argv[3].encode(); n=int(sys.argv[4]); a=int(sys.argv[5]) if len(sys.argv)>5 else 0
s=[b[o:o+l] for i,A,K,o,l,_ in table(b) if o and K==k and A==a][0]
p=s.find(tag)
while p>=0:
    out=[]; i=0; best={}
    while i<n and p+i+8<=len(s):
        x=struct.unpack_from('<d',s,p+i)[0]
        if 0.004<abs(x)<5000 and abs(x*100-round(x*100,2))<1e-6 and s[p+i+7] in (0x3f,0x40,0xbf,0xc0): out.append('%d:%g'%(i,round(x,4))); i+=8
        else: i+=1
    print('@%d'%p, ' '.join(out)); p=s.find(tag,p+1)
