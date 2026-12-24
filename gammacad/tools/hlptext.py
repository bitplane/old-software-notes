#!/usr/bin/env python3
# hlptext.py FILE.HLP - print the plain text of a Windows help file, one line per paragraph, "== title" per topic
import sys,struct
d=open(sys.argv[1],'rb').read()
U16=lambda b,o:struct.unpack_from('<H',b,o)[0]; I32=lambda b,o:struct.unpack_from('<i',b,o)[0]
def infile(o):
    used=I32(d,o+4); return d[o+9:o+9+used]
assert I32(d,0)==0x00035F3F
b=infile(I32(d,4)); psize=U16(b,4); root,_,_,levels=struct.unpack_from('<4H',b,26-0)[0:4]
# header: magic flags pagesize structure[16] zero splits root neg1 total levels entries
root=U16(b,26); total=U16(b,30); levels=U16(b,32); pages=b[38:]
p=root
for _ in range(levels-1): p=U16(pages,p*psize+4)
files={}
while p!=0xffff:
    o=p*psize; n=U16(pages,o+2); nxt=U16(pages,o+6); o+=8
    for _ in range(n):
        e=pages.index(0,o); name=pages[o:e].decode('latin1'); files[name]=I32(pages,e+1); o=e+5
    p=nxt
S=infile(files['|SYSTEM']); minor=U16(S,2); flags=U16(S,10)
def lz(src):
    out=bytearray(); i=0
    while i<len(src):
        f=src[i]; i+=1
        for k in range(8):
            if i>=len(src): break
            if f>>k&1:
                if i+1>=len(src): i+=2; break
                w=U16(src,i); i+=2; n=(w>>12)+3; q=(w&0xfff)+1
                for _ in range(n): out.append(out[-q] if q<=len(out) else 32)
            else: out.append(src[i]); i+=1
    return bytes(out)
comp=minor>16 and flags in(4,8); tb=2048 if minor<=16 or flags==8 else 4096
phr=[]; hall=False
if '|Phrases' in files:
    P=infile(files['|Phrases']); n=U16(P,0); 
    if minor>16: sz=I32(P,4); offs=8; body=P[8:8+2*(n+1)]+lz(P[8+2*(n+1):])
    else: body=P[4:]
    t=[U16(body,2*i) for i in range(n+1)]; phr=[body[t[i]:t[i+1]] for i in range(n)]
elif '|PhrIndex' in files:
    hall=True; X=infile(files['|PhrIndex']); _,ent,csz,isz,icsz,_,bits=struct.unpack_from('<6iH',X,0)
    bc=bits&15; stream=X[28:]; pos=0
    def bit():
        global pos
        v=I32(stream,pos//32*4)>>(pos%32)&1; pos+=1; return v
    t=[0]
    for i in range(ent):
        n=1
        while bit(): n+=1<<bc
        for k in range(bc): n+=bit()<<k
        t.append(t[-1]+n)
    I=infile(files['|PhrImage'])
    if isz!=icsz: I=lz(I)
    phr=[I[t[i]:t[i+1]] for i in range(ent)]
def expand(s):
    out=bytearray(); i=0
    while i<len(s):
        c=s[i]; i+=1
        if hall:
            if c&1==0: out+=phr[c//2]
            elif c&3==1: out+=phr[128+(c>>2)*256+s[i]] if 128+(c>>2)*256+s[i]<len(phr) else b'?'; i+=1
            elif c&7==3: out+=s[i:i+(c>>3)+1]; i+=(c>>3)+1
            elif c&15==7: out+=b' '*((c>>4)+1)
            else: out+=b'\0'*((c>>4)+1)
        elif 0<c<16 and phr and i<len(s):
            k=256*(c-1)+s[i]; i+=1
            if k//2<len(phr): out+=phr[k//2]
            if k&1: out+=b' '
        else: out.append(c)
    return bytes(out)
T=infile(files['|TOPIC']); blocks=[]
for o in range(0,len(T),tb):
    h=T[o:o+12]; c=T[o+12:o+tb]; blocks.append((h,(lz(c)[:0x4000-12] if comp else c)))
# topic positions: block*0x4000+offset (or block*tb for old)
span=0x4000 if minor>16 else tb
def rd(pos,n):
    out=b''; k,o=divmod(pos,span); o-=12
    while n>0 and k<len(blocks):
        s=blocks[k][1][o:o+n]
        out+=s; n-=len(s); k+=1; o=0
        if not s and k>=len(blocks): break
    return out
pos=I32(blocks[0][0],4); seen=set()
while pos not in(-1,0) and pos not in seen:
    seen.add(pos); h=rd(pos,21)
    if len(h)<21: break
    bs,dl2,prev,nxt,dl1,rt=struct.unpack('<5iB',h)
    rest=rd(pos+21,bs-21); L2=rest[dl1-21:]
    if dl2>len(L2): L2=expand(L2)[:dl2]
    s=[x.decode('cp1252','replace').strip() for x in L2.split(b'\0')]
    if rt==2: print('\n==',' | '.join(x for x in s if x))
    else:
        x=' '.join(x for x in s if x)
        if x: print(x)
    if minor<=16: pos=pos+nxt if 0 else nxt
    else: pos=nxt
