#!/usr/bin/env python3
"""Print the text of a Windows .HLP file.  hlp.py FILE.HLP > out.txt"""
import struct,sys
d=open(sys.argv[1],'rb').read()
u16=lambda b,o:struct.unpack_from('<H',b,o)[0]; u32=lambda b,o:struct.unpack_from('<I',b,o)[0]
def intfile(o):
    res,used=struct.unpack_from('<II',d,o); return d[o+9:o+9+used]
def directory():
    b=intfile(u32(d,4)); magic,fl,psize=struct.unpack_from('<HHH',b,0); assert magic==0x293B
    root=u16(b,26); total=u16(b,30); levels=u16(b,32); base=38
    page=root
    for l in range(levels-1):
        page=u16(b,base+page*psize+4)
    files={}
    while page!=0xFFFF:
        p=base+page*psize; n=u16(b,p+2); nxt=u16(b,p+6); o=p+8
        for i in range(n):
            e=b.index(b'\0',o); files[b[o:e].decode('latin1')]=u32(b,e+1); o=e+5
        page=nxt
    return files
F=directory()
def lz77(s,limit=1<<30):
    out=bytearray(); i=0; n=len(s)
    while i<n and len(out)<limit:
        fl=s[i]; i+=1
        for bit in range(8):
            if i>=n: break
            if fl>>bit&1:
                w=s[i]|(s[i+1]<<8 if i+1<n else 0); i+=2
                pos=(w&0xFFF)+1; ln=(w>>12)+3
                for k in range(ln): out.append(out[-pos] if pos<=len(out) else 32)
            else: out.append(s[i]); i+=1
    return bytes(out)
sysf=intfile(F['|SYSTEM']); minor,major=u16(sysf,2),u16(sysf,4); flags=u16(sysf,10)
phr=[]; hall=False
if '|PhrIndex' in F:
    hall=True; ix=intfile(F['|PhrIndex']); im=intfile(F['|PhrImage'])
    _,num,csize,isize,icsize,_z=struct.unpack_from('<6I',ix,0); bits=u16(ix,24)&15
    if isize!=icsize: im=lz77(im,isize)
    stream=ix[28:]; pos=[0]
    def bit():
        v=stream[pos[0]>>3]>>(pos[0]&7)&1; pos[0]+=1; return v
    off=[0]
    for k in range(num):
        n=1
        while bit(): n+=1<<bits
        if bit(): n+=1
        for i in range(1,bits):
            if bit(): n+=1<<i
        off.append(off[-1]+n)
    phr=[im[off[k]:off[k+1]] for k in range(num)]
elif '|Phrases' in F:
    p=intfile(F['|Phrases']); num=u16(p,0)
    if minor>16:
        start=8; tab=p[start:start+2*(num+1)]; data=lz77(p[start+2*(num+1):],u32(p,4))
    else:
        start=4; tab=p[start:start+2*(num+1)]; data=p[start+2*(num+1):]
    base=2*(num+1)
    phr=[data[u16(tab,2*k)-base:u16(tab,2*k+2)-base] for k in range(num)]
def unphrase(s):
    o=bytearray(); i=0
    while i<len(s):
        c=s[i]; i+=1
        if hall:
            if c&1==0: k=c>>1; o+=phr[k] if k<len(phr) else b'?'
            elif c&3==1: k=128+(c>>2)*256+s[i]; i+=1; o+=phr[k] if k<len(phr) else b'?'
            elif c&7==3: m=(c>>3)+1; o+=s[i:i+m]; i+=m
            elif c&15==7: o+=b' '*((c>>4)+1)
            else: o+=b'\0'*((c>>4)+1)
        else:
            if 0<c<16 and i<len(s):
                v=256*(c-1)+s[i]; i+=1; k=v>>1; o+=phr[k] if k<len(phr) else b'?'
                if v&1: o+=b' '
            else: o.append(c)
    return bytes(o)
t=intfile(F['|TOPIC']); bs=2048 if flags==8 else 4096
blocks=[]
for o in range(0,len(t),bs):
    body=t[o+12:o+bs]
    blocks.append(lz77(body,0x4000) if flags in(4,8) else body)
enc=sys.argv[2] if len(sys.argv)>2 else 'cp1252'
buf=b''.join(blocks)
# walk links block by block
i=u32(t,4)-12 if len(t)>12 else 0
first=[]
o=0; starts=[]; acc=0
for b in blocks: starts.append(acc); acc+=len(b)
i=0; bad=0
while i+21<=len(buf):
    size,len2,prev,nxt,len1=struct.unpack_from('<5I',buf,i); typ=buf[i+20]
    if not (21<=len1<=size<0x20000) or typ not in (2,0x20,0x23):
        i+=1; bad+=1; continue
    d2=buf[i+len1:i+size]
    if len2>size-len1: d2=unphrase(d2)
    s=d2[:len2].decode(enc,'replace')
    parts=[x.strip() for x in s.split('\0') if x.strip()]
    if typ==2: print('\n## '+' | '.join(parts))
    elif parts: print('\n'.join(parts))
    i+=size
print('skipped bytes',bad,'files',len(F),'version',major,minor,'flags',flags,file=sys.stderr)
