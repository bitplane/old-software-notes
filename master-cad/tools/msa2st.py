import sys,struct
d=open(sys.argv[1],'rb').read()
magic,spt,sides,t0,t1=struct.unpack('>5H',d[:10]); assert magic==0x0E0F
p=10;out=bytearray();size=spt*512
for t in range(t0,t1+1):
    for s in range(sides+1):
        n=struct.unpack('>H',d[p:p+2])[0];p+=2;b=d[p:p+n];p+=n
        if n!=size:
            r=bytearray();i=0
            while i<len(b):
                if b[i]==0xE5:
                    r+=bytes([b[i+1]])*struct.unpack('>H',b[i+2:i+4])[0];i+=4
                else: r.append(b[i]);i+=1
            b=r
        assert len(b)==size; out+=b
open(sys.argv[2],'wb').write(out)
