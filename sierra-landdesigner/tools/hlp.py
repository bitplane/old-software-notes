"""hlp.py FILE.HLP: print the text of a WinHelp file (topic titles and paragraphs)."""
import sys, struct
d=open(sys.argv[1],'rb').read()
u=lambda f,b,o: struct.unpack_from(f,b,o)
def intfile(off):
    res,used=u('<II',d,off); return d[off+9:off+9+used]
def lz77(b):
    o=bytearray(); i=0
    while i<len(b):
        f=b[i]; i+=1
        for k in range(8):
            if i>=len(b): break
            if f>>k&1:
                if i+1>=len(b): i+=2; break
                v=u('<H',b,i)[0]; i+=2
                p=len(o)-(v&0xfff)-1
                for n in range((v>>12)+3): o.append(o[p+n] if p+n>=0 else 32)
            else: o.append(b[i]); i+=1
    return bytes(o)
# directory B+tree
dirb=intfile(u('<I',d,4)[0])
magic,flags,psize=u('<HHH',dirb,0)
rootp,=u('<h',dirb,26); levels,=u('<h',dirb,32)
pages=dirb[38:]
pg=lambda n: pages[n*psize:(n+1)*psize]
p=rootp
for l in range(levels-1): p=u('<h',pg(p),4)[0]
files={}
while p!=-1:
    b=pg(p); n=u('<h',b,2)[0]; nxt=u('<h',b,6)[0]; o=8
    for i in range(n):
        e=b.index(0,o); name=b[o:e].decode('latin1'); files[name]=u('<I',b,e+1)[0]; o=e+5
    p=nxt
sysf=intfile(files['|SYSTEM']); _,minor,major,_,sflags=u('<HHHIH',sysf,0)
bsize=2048 if sflags==8 else 4096; comp=sflags in (4,8)
phr=[]
if '|PhrIndex' in files:
    pi=intfile(files['|PhrIndex']); _,num,csz,isz,icsz,_,bc,_=u('<IIIIIIHH',pi,0); bc&=15
    img=intfile(files['|PhrImage'])
    if isz!=icsz: img=lz77(img)
    bits=int.from_bytes(pi[28:],'little'); pos=0
    def bit():
        global pos
        r=bits>>pos&1; pos+=1; return r
    off=0
    for i in range(num):
        n=1
        while bit(): n+=1<<bc
        for k in range(bc):
            if bit(): n+=1<<k
        phr.append(img[off:off+n]); off+=n
def hall(b):
    o=bytearray(); i=0
    while i<len(b):
        c=b[i]; i+=1
        if not c&1: o+=phr[c//2]
        elif c&3==1: o+=phr[128+(c>>2)*256+b[i]]; i+=1
        elif c&7==3: n=(c>>3)+1; o+=b[i:i+n]; i+=n
        elif c&15==7: o+=b' '*((c>>4)+1)
        else: o+=b'\0'*((c>>4)+1)
    return bytes(o)
top=intfile(files['|TOPIC'])
blocks=[]
for i in range(0,len(top),bsize):
    b=top[i+12:i+bsize]; blocks.append(lz77(b) if comp else b)
data=b''.join(blocks)
first=u('<I',top,4)[0]
# walk records block by block: links may span blocks, so scan the joined stream
o=0
if True:
    o=0
    while o+21<=len(data):
        bs,dl2,prv,nxt,dl1,rt=u('<IIIIIB',data,o)
        if rt not in (2,0x20,0x23) or bs<21 or dl1<21 or dl1>bs: o+=1; continue
        raw=data[o+dl1:o+bs]
        if dl2>len(raw) and phr: raw=hall(raw)
        t=raw[:dl2].decode('cp1252','replace')
        if rt==2: print('\n=== '+t.split('\0')[0])
        else:
            s=' '.join(x for x in t.split('\0') if x.strip())
            if s: print(' '.join(s.split()))
        o+=bs
