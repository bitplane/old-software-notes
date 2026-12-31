import sys, struct, re
# PKWARE DCL "implode" decoder (after Mark Adler's blast), enough for InstallShield 3 .Z
def build(rep):
    lengths=[]
    for b in rep: lengths += [b & 15]*((b>>4)+1)
    count=[0]*14
    for l in lengths: count[l]+=1
    offs=[0]*14
    for i in range(1,13): offs[i+1]=offs[i]+count[i]
    sym=[0]*len(lengths)
    for s,l in enumerate(lengths):
        if l: sym[offs[l]]=s; offs[l]+=1
    return count,sym
LIT=build([11,124,8,7,28,7,188,13,76,4,10,8,12,10,12,10,8,23,8,9,7,6,7,8,7,6,55,8,23,24,12,11,7,9,11,12,6,7,22,5,7,24,6,11,9,6,7,22,7,11,38,7,9,8,25,11,8,11,9,12,8,12,5,38,5,38,5,11,7,5,6,21,6,10,53,8,7,24,10,27,44,253,253,253,252,252,252,13,12,45,12,45,12,61,12,45,44,173])
LEN=build([2,35,36,53,38,23]); DIST=build([2,20,53,230,247,151,248])
BASE=[3,2,4,5,6,7,8,9,10,12,16,24,40,72,136,264]; EXTRA=[0,0,0,0,0,0,0,0,1,2,3,4,5,6,7,8]
def explode(d,p):
    buf=0;cnt=0
    def bits(n):
        nonlocal buf,cnt,p
        while cnt<n: buf|=d[p]<<cnt;p+=1;cnt+=8
        v=buf&((1<<n)-1);buf>>=n;cnt-=n;return v
    def dec(h):
        count,sym=h;code=first=index=0
        for l in range(1,14):
            code|=bits(1)^1
            c=count[l]
            if code<first+c: return sym[index+code-first]
            index+=c;first+=c;first<<=1;code<<=1
        raise ValueError('bad code')
    lit=bits(8);dbits=bits(8)
    if lit>1 or not 4<=dbits<=6: raise ValueError('bad header')
    out=bytearray()
    while True:
        if bits(1):
            s=dec(LEN);n=BASE[s]+bits(EXTRA[s])
            if n==519: return bytes(out),p
            sh=2 if n==2 else dbits
            dist=(dec(DIST)<<sh)+bits(sh)+1
            for _ in range(n): out.append(out[-dist])
        else: out.append(dec(LIT) if lit else bits(8))
d=open(sys.argv[1],'rb').read(); p=255; i=0
toc=struct.unpack_from('<I',d,0x29)[0]
names=[x.decode() for x in re.findall(rb'[A-Za-z0-9_~-]{1,12}\.[A-Za-z0-9]{1,3}',d[toc:])]
print(names)
while p<toc and i<12:
    out,p=explode(d,p)
    n=names[i] if i<len(names) else str(i)
    open(sys.argv[2]+'/'+n,'wb').write(out); print(n,len(out),out[:2]); i+=1
