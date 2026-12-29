import struct,sys,re
d=open(sys.argv[1],'rb').read()
magic,dirstart,free,size=struct.unpack_from('<4i',d,0)
def fdata(off):
    res,used,fl=struct.unpack_from('<iiB',d,off); return d[off+9:off+9+used]
def btree(b):
    mg,flags,psz=struct.unpack_from('<HHH',b,0)
    root=struct.unpack_from('<h',b,26)[0]; levels=struct.unpack_from('<h',b,32)[0]
    base=38
    p=root
    for l in range(levels-1):
        p=struct.unpack_from('<h',b,base+p*psz+4)[0]
    while p!=-1:
        o=base+p*psz
        _,n,prev,nxt=struct.unpack_from('<hhhh',b,o); q=o+8
        for i in range(n):
            e=b.index(b'\0',q); name=b[q:e].decode('latin1'); v=struct.unpack_from('<i',b,e+1)[0]; q=e+5
            yield name,v
        p=nxt
files=dict(btree(fdata(dirstart)))
def lz(s):
    out=bytearray(); i=0
    while i<len(s):
        f=s[i]; i+=1
        for b in range(8):
            if i>=len(s): break
            if f>>b&1:
                w=struct.unpack_from('<H',s,i)[0]; i+=2
                pos=len(out)-(w&0xfff)-1
                for k in range((w>>12)+3): out.append(out[pos+k])
            else: out.append(s[i]); i+=1
    return bytes(out)
sysf=fdata(files['|SYSTEM']); mg,minor,major,gen,flags=struct.unpack_from('<HHHIH',sysf,0)
comp=flags in (4,8); blk=4096 if flags!=8 else 2048
phr=[]
if '|Phrases' in files:
    p=fdata(files['|Phrases']); n,one=struct.unpack_from('<HH',p,0)
    if minor>16: dsz=struct.unpack_from('<i',p,4)[0]; off=p[8:8+(n+1)*2]; data=lz(p[8+(n+1)*2:])
    else: off=p[4:4+(n+1)*2]; data=p[4+(n+1)*2:]
    o=struct.unpack('<%dH'%(n+1),off)
    phr=[data[o[i]-o[0]:o[i+1]-o[0]] for i in range(n)]
def unphr(s):
    out=bytearray(); i=0
    while i<len(s):
        c=s[i]; i+=1
        if 0<c<16:
            v=256*(c-1)+s[i]; i+=1
            out+=phr[v//2]
            if v&1: out+=b' '
        else: out.append(c)
    return bytes(out)
t=fdata(files['|TOPIC'])
DEC=0x4000
blocks=[]
for o in range(0,len(t),blk):
    b=t[o+12:o+blk]
    blocks.append(lz(b) if comp else b)
stream=b''.join(blocks)
# walk links within blocks
out=[]
pos=0
hdr=struct.unpack_from('<iii',t,0)
def locate(tp):
    tp-=12; return tp//DEC, tp%DEC
tp=hdr[1]
starts=[0]
for b in blocks: starts.append(starts[-1]+len(b))
seen=0
while tp!=-1 and seen<5000:
    seen+=1
    bn,bo=locate(tp)
    if bn>=len(blocks): break
    p=starts[bn]+bo
    bs,dl2,prev,nxt,dl1=struct.unpack_from('<iiiii',stream,p); typ=stream[p+20]
    ld1=stream[p+21:p+dl1]; ld2=stream[p+dl1:p+bs]
    if dl2>len(ld2) and phr: ld2=unphr(ld2)
    if typ==2:
        parts=ld2.split(b'\0'); out.append('\n\n=================== TOPIC: '+parts[0].decode('cp1252','replace')+'  '+' '.join(x.decode('cp1252','replace') for x in parts[1:] if x))
    elif typ in (0x20,0x23):
        s=ld2.decode('cp1252','replace').replace('\0','\n')
        s=re.sub(r'\n{2,}','\n',s).strip()
        if s: out.append(s)
    if nxt<=0: break
    tp=nxt
print('\n'.join(out))
