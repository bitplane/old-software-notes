# mem.py FILE.z80|FILE.tap/tzx-block : dump Spectrum C.A.D. drawing
import sys,struct
def szx(path):
    import zlib
    d=open(path,'rb').read(); m=bytearray(65536); p=8
    while p+8<=len(d):
        k=d[p:p+4]; n=struct.unpack_from('<I',d,p+4)[0]; b=d[p+8:p+8+n]; p+=8+n
        if k==b'RAMP':
            fl=struct.unpack_from('<H',b)[0]; pg=b[2]; raw=b[3:]
            if fl&1: raw=zlib.decompress(raw)
            a={5:0x4000,2:0x8000,0:0xC000}.get(pg)
            if a: m[a:a+16384]=raw
    return m
def z80(path):
    d=open(path,'rb').read(); m=bytearray(65536)
    h=30
    pc=d[6]|d[7]<<8
    assert pc==0
    h=32+struct.unpack_from('<H',d,30)[0]
    pages={8:0x4000,4:0x8000,5:0xC000}
    p=h
    while p<len(d):
        n=d[p]|d[p+1]<<8; pg=d[p+2]; p+=3
        if n==0xffff: raw=d[p:p+16384]; p+=16384
        else:
            c=d[p:p+n]; p+=n; raw=bytearray(); i=0
            while i<len(c):
                if c[i:i+2]==b'\xed\xed': raw+=bytes([c[i+3]])*c[i+2]; i+=4
                else: raw.append(c[i]); i+=1
        if pg in pages: m[pages[pg]:pages[pg]+16384]=raw
    return m
w=lambda m,a:m[a]|m[a+1]<<8
def drawing(m,base=32976,length=None):
    P=[w(m,base+2*i) for i in range(8)]
    zz=w(m,base+16); np,ne,x=w(m,base+18),w(m,base+20),w(m,base+22)
    print('ptrs',[hex(v) for v in P],'w16',zz,'points',np,'edges',ne,'w22',x)
    for i in range(7):
        s=bytes(m[P[i]:P[i+1]]); print(' sec%d [%d] %s'%(i,len(s),s.hex(' ') if len(s)<200 else s[:200].hex(' ')+' ...'))
def state(m):
    P=[w(m,0xc52b+2*i) for i in range(8)]
    np,ne=w(m,0x80e2),w(m,0x80e4)
    E=[(w(m,P[1]+4*i),w(m,P[1]+4*i+2)) for i in range(ne)]
    Q=[tuple(m[P[2]+3*i:P[2]+3*i+3]) for i in range(np)]
    rest=[m[P[i]:P[i+1]].hex() for i in (0,3,4,5,6)]
    return np,ne,E,Q,rest
if __name__=='__main__':
    base=None
    for f in sys.argv[1:]:
        m=szx(f); np,ne,E,Q,rest=state(m)
        print('==',f.split('/')[-1],'cur',tuple(m[0xc759:0xc75c]),'step',m[0xc76f],'np',np,'ne',ne,'angle',m[0xcebc],'view',m[0xcfd7],m[0xcff6],'other',rest)
        cur=(E,Q)
        if base is None or cur!=base: print('   E',E); print('   P',Q)
        if base is None: base=cur
