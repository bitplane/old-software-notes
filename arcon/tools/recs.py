"""Records of one section as numbers: python3 -I recs.py FILE KIND [BUILDING]. Each record starts with its own length."""
import sys, struct
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0]); from acp import *
def nums(r, lo=0):
    """greedy: text, sane f32 and small u32 on every byte position"""
    out=[]; i=lo
    while i<len(r):
        if i+4<=len(r):
            u=struct.unpack_from('<I',r,i)[0]; x=struct.unpack_from('<f',r,i)[0]
            if 0.0009<abs(x)<5000 and r[i+3] in (0x3a,0x3b,0x3c,0x3d,0x3e,0x3f,0x40,0x41,0x42,0x43,0x44,0xba,0xbb,0xbc,0xbd,0xbe,0xbf,0xc0,0xc1,0xc2,0xc3): out.append('%d:%.4g'%(i,x)); i+=4; continue
            if u==0: i+=4; continue
        j=i
        while j<len(r) and 32<=r[j]<127: j+=1
        if j-i>=4: out.append('%d:"%s"'%(i,r[i:j].decode())); i=j; continue
        if r[i]: out.append('%d:#%d'%(i,r[i]))
        i+=1
    return ' '.join(out)
if __name__=='__main__':
    b=rd(sys.argv[1]); k=int(sys.argv[2]); a=int(sys.argv[3]) if len(sys.argv)>3 else 0
    s=[b[o:o+l] for i,A,K,o,l,_ in table(b) if o and K==k and A==a][0]
    n=struct.unpack_from('<I',s,8)[0]; p=12; print('kind',k,'len',len(s),'count',n)
    for j in range(n):
        L=struct.unpack_from('<I',s,p)[0]
        print('--',j,'at',p,'len',L); print(nums(s[p:p+L],4)); p+=L
        if p>len(s) or L==0: break
    print('left over',len(s)-p, s[p:p+200].hex())
