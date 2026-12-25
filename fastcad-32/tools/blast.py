"""Test: is the packed part of an FCW file PKWARE DCL 'implode'? (tables as in zlib's contrib/blast)"""
import sys,struct
LIT=[11,124,8,7,28,7,188,13,76,4,10,8,12,10,12,10,8,23,8,9,7,6,7,8,7,6,55,8,23,24,12,11,7,9,11,12,6,7,22,5,7,24,6,11,9,6,7,22,7,11,38,7,9,8,25,11,8,11,9,12,8,12,5,38,5,38,5,11,7,5,6,21,6,10,53,8,7,24,10,27,44,253,253,253,252,252,252,13,12,45,12,45,12,61,12,45,44,173]
LEN=[2,35,36,53,38,23]; DIST=[2,20,53,230,247,151,248]
BASE=[3,2,4,5,6,7,8,9,10,12,16,24,40,72,136,264]; EXTRA=[0]*8+[1,2,3,4,5,6,7,8]
def table(rep):
    L=[]
    for r in rep: L+= [r&15]*((r>>4)+1)
    cnt=[0]*16
    for l in L: cnt[l]+=1
    off=[0]*16
    for i in range(1,15): off[i+1]=off[i]+cnt[i]
    sym=[0]*len(L)
    for s,l in enumerate(L):
        if l: sym[off[l]]=s; off[l]+=1
    return cnt,sym
TL,TN,TD=table(LIT),table(LEN),table(DIST)
class S:
    def __init__(s,b): s.b=b; s.p=0; s.a=0; s.n=0
    def bits(s,k):
        while s.n<k: s.a|=s.b[s.p]<<s.n; s.p+=1; s.n+=8
        v=s.a&((1<<k)-1); s.a>>=k; s.n-=k; return v
    def dec(s,t):
        cnt,sym=t; code=first=idx=0
        for l in range(1,16):
            code|=s.bits(1)^1; c=cnt[l]
            if code<first+c: return sym[idx+code-first]
            idx+=c; first=(first+c)<<1; code<<=1
        raise ValueError('code')
def blast(b):
    s=S(b); lit=s.bits(8); d=s.bits(8)
    if lit>1 or not 4<=d<=6: raise ValueError('header')
    o=bytearray()
    while True:
        if s.bits(1):
            k=s.dec(TN); n=BASE[k]+s.bits(EXTRA[k])
            if n==519: return bytes(o),s.p
            e=2 if n==2 else d; q=(s.dec(TD)<<e)+s.bits(e)+1
            if q>len(o): raise ValueError('distance at %d'%len(o))
            for _ in range(n): o.append(o[-q])
        else: o.append(s.dec(TL) if lit else s.bits(8))
if __name__=='__main__':
    for f in sys.argv[1:]:
        b=open(f,'rb').read(); name=f.split('/')[-1]
        d=b[128:]
        if b[48]==1:
            for skip in (0,2,4,6,8):
                try: o,u=blast(b[128+skip:]); print(name,'packed: implode at',128+skip,'gave',len(o),'bytes, used',u,'of',len(b)-128-skip); d=o; break
                except Exception as e: print(name,'skip',skip,repr(e)[:60])
        p=0; k=[]
        while p+4<=len(d):
            n=struct.unpack_from('<I',d,p)[0]
            if n<4 or p+n>len(d): break
            k.append(n); p+=n
        print(name,'blocks',len(k),k[:8],'reached',p,'of',len(d),d[p:p+12].hex())
