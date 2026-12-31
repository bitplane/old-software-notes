import sys,struct
img,src,name,typ=sys.argv[1],sys.argv[2],sys.argv[3].encode(),int(sys.argv[4],16)
d=bytearray(open(img,'rb').read()); f=open(src,'rb').read()
bm=struct.unpack_from('<H',d,2*512+4+0x23)[0]
def alloc():
    for b in range(7,len(d)//512):
        if d[bm*512+b//8]&(0x80>>b%8):
            d[bm*512+b//8]&=~(0x80>>b%8)&255; return b
idx=alloc(); bl=[]
for i in range(0,len(f),512):
    b=alloc(); d[b*512:b*512+512]=f[i:i+512].ljust(512,b'\0'); bl.append(b)
for i,b in enumerate(bl): d[idx*512+i]=b&255; d[idx*512+256+i]=b>>8
for k in range(1,13):
    e=2*512+4+39*k
    if d[e]==0:
        ent=bytearray(39); ent[0]=0x20|len(name); ent[1:1+len(name)]=name; ent[16]=typ
        struct.pack_into('<HH',ent,17,idx,len(bl)+1); ent[21:24]=len(f).to_bytes(3,'little'); ent[30]=0xE3; struct.pack_into('<H',ent,37,2)
        d[e:e+39]=ent
        n=struct.unpack_from('<H',d,2*512+4+0x21)[0]; struct.pack_into('<H',d,2*512+4+0x21,n+1); break
open(img,'wb').write(d)
