import sys,struct,re
d=open(sys.argv[1],'rb').read()
u16=lambda b,o:struct.unpack_from('<H',b,o)[0]; s16=lambda b,o:struct.unpack_from('<h',b,o)[0]; s32=lambda b,o:struct.unpack_from('<i',b,o)[0]
def fil(o): return d[o+9:o+9+s32(d,o+4)]
dr=fil(s32(d,4)); ps=u16(dr,4); root=s16(dr,26); lv=s16(dr,32); pages=dr[38:]
pg=root
for i in range(lv-1): pg=s16(pages[pg*ps:],4)
files={}
while pg!=-1:
    p=pages[pg*ps:(pg+1)*ps]; o=8
    for i in range(s16(p,2)):
        e=p.index(b'\0',o); files[p[o:e].decode('latin1')]=s32(p,e+1); o=e+5
    pg=s16(p,6)
def lz(b):
    out=bytearray(); i=0
    while i<len(b):
        f=b[i]; i+=1
        for k in range(8):
            if i>=len(b): break
            if f>>k&1:
                if i+1>=len(b): return bytes(out)
                w=u16(b,i); i+=2; n=(w>>12)+3; q=len(out)-(w&0xfff)-1
                for j in range(n): out.append(out[q+j] if q+j>=0 else 32)
            else: out.append(b[i]); i+=1
    return bytes(out)
sy=fil(files['|SYSTEM']); minor=u16(sy,2); flags=u16(sy,10)
phr=[]; hall=False
if '|PhrIndex' in files:
    hall=True; x=fil(files['|PhrIndex']); n=s32(x,4); isz=s32(x,12); icz=s32(x,16); bits=u16(x,24)&15
    img=fil(files['|PhrImage']); 
    if isz!=icz: img=lz(img)
    bs=x[28:]; pos=0
    def bit():
        global pos
        v=(bs[pos>>3]>>(pos&7))&1; pos+=1; return v
    off=0
    for l in range(n):
        m=1
        while bit(): m+=1<<bits
        if bit(): m+=1
        for k in range(1,bits):
            if bit(): m+=1<<k
        phr.append(img[off:off+m]); off+=m
elif '|Phrases' in files:
    x=fil(files['|Phrases']); n=u16(x,0); c=minor>16
    o=8 if c else 4; offs=[u16(x,o+2*i) for i in range(n+1)]; data=x[o+2*(n+1):]
    if c: data=lz(data)
    base=offs[0]; phr=[data[offs[i]-base:offs[i+1]-base] for i in range(n)]
def unphr(b):
    out=bytearray(); i=0
    while i<len(b):
        c=b[i]; i+=1
        if hall:
            if not c&1: out+=phr[c>>1]
            elif c&3==1: out+=phr[128+(c>>2)*256+b[i]]; i+=1
            elif c&7==3: k=(c>>3)+1; out+=b[i:i+k]; i+=k
            elif c&15==7: out+=b' '*((c>>4)+1)
            else: out+=b'\0'*((c>>4)+1)
        elif 0<c<16:
            v=256*(c-1)+b[i]; i+=1; out+=phr[v>>1]+(b' ' if v&1 else b'')
        else: out.append(c)
    return bytes(out)
t=fil(files['|TOPIC']); bsz=2048 if flags==8 else 4096; comp=flags in(4,8)
blocks=[]
for i in range(0,len(t),bsz):
    b=t[i+12:i+bsz]; blocks.append(lz(b) if comp else b)
first=s32(t,4)
def read(pos,n):
    b,o=divmod(pos-12,0x4000); out=b''
    while len(out)<n and b<len(blocks):
        out+=blocks[b][o:o+n-len(out)]; b+=1; o=0
    return out
pos=first; seen=set(); out=[]
while pos>0 and pos not in seen:
    seen.add(pos); h=read(pos,21)
    if len(h)<21: break
    size,l2,prv,nxt,l1=struct.unpack_from('<iiiii',h); typ=h[20]
    r=read(pos,size); raw=r[l1:]
    txt=unphr(raw) if l2>len(raw) else raw[:l2]
    s=txt.decode('cp1250','replace')
    if typ==2: out.append('\n=== '+s.split('\0')[0])
    elif typ in(0x20,0x23,1): 
        s=re.sub(r' {2,}',' ',s.replace('\0',' ')).strip()
        if s: out.append(s)
    pos=nxt
print('\n'.join(out))
