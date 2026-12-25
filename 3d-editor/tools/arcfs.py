# python3 -I arcfs.py FILE OUTDIR(new): unpack an ArcFS archive (stored and packed entries), names get ,xxx file types
import sys,struct,os
b=open(sys.argv[1],'rb').read(); out=sys.argv[2]
assert b[:8]==b'Archive\0'; os.mkdir(out)
hl,ds=struct.unpack('<II',b[8:16]); p=[]; n_ok=bad=0
def rle(s):
    r=bytearray(); i=0
    while i<len(s):
        c=s[i]; i+=1
        if c!=0x90: r.append(c); continue
        k=s[i]; i+=1
        if k==0: r.append(0x90)
        else: r+=bytes([r[-1]])*(k-1)
    return bytes(r)
for i in range(hl//36):
    e=b[96+36*i:132+36*i]; t=e[0]
    if t==0: p and p.pop(); continue
    if t==1: continue
    n=e[1:12].split(b'\0')[0].decode('latin1').replace('/','.')
    if n in('','.','..'): raise SystemExit('bad name')
    o,load,ex,at,cl,inf=struct.unpack('<6I',e[12:36])
    if inf>>31: p.append(n); os.mkdir(os.path.join(out,*p)); continue
    q=ds+(inf&0x7fffffff); d=b[q:q+cl]
    if t==0x83: d=rle(d)
    elif t!=0x82: print('method',hex(t),n); bad+=1; continue
    if len(d)!=o: print('size',n,len(d),o); bad+=1
    open(os.path.join(out,*p,n+',%03x'%((load>>8)&0xfff)),'wb').write(d); n_ok+=1
print(n_ok,'files',bad,'bad')
