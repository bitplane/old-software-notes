import struct,sys
d=open(sys.argv[1],'rb').read()
ne=struct.unpack_from('<I',d,0x3c)[0]
rt=ne+struct.unpack_from('<H',d,ne+0x24)[0]
sh=struct.unpack_from('<H',d,rt)[0]; p=rt+2
res={}
while True:
    tid,cnt=struct.unpack_from('<HH',d,p)
    if tid==0: break
    p+=8
    for i in range(cnt):
        off,ln,fl,rid=struct.unpack_from('<HHHH',d,p); p+=12
        if rid&0x8000: nm=rid&0x7fff
        else: q=rt+rid; nm=d[q+1:q+1+d[q]].decode()
        if tid&0x8000: t=tid&0x7fff
        else: q=rt+tid; t=d[q+1:q+1+d[q]].decode()
        res.setdefault(t,[]).append((nm,d[off<<sh:(off<<sh)+(ln<<sh)]))
def cs(b,p):
    e=b.index(b'\0',p); return b[p:e].decode('cp1252'),e+1
for nm,b in res.get(4,[]):
    print('=== MENU',nm)
    p=4
    def items(p,depth):
        while p<len(b):
            f=struct.unpack_from('<H',b,p)[0]; p+=2
            mid=None
            if not f&0x10: mid=struct.unpack_from('<H',b,p)[0]; p+=2
            s,p=cs(b,p)
            fl=''.join(n for m,n in ((1,' grayed'),(2,' disabled'),(8,' checked')) if f&m)
            if f&0x10:
                print('  '*depth+'> '+s+fl); p=items(p,depth+1)
            else: print('  '*depth+(s.replace('\t',' | ') or '---')+('' if mid is None or not s else f' [{mid}]')+fl)
            if f&0x80: break
        return p
    items(p,0)
for nm,b in res.get(6,[]):
    p=0
    for i in range(16):
        if p>=len(b): break
        n=b[p]; p+=1
        if n: print('STR',(nm-1)*16+i,repr(b[p:p+n].decode('cp1252'))); p+=n
for nm,b in res.get(9,[]):
    print('=== ACCEL',nm)
    for i in range(0,len(b),5):
        f,k,c=struct.unpack_from('<BHH',b,i); print(f,hex(k),c)
        if f&0x80: break
for nm,b in res.get(5,[]):
    st,n,x,y,cx,cy=struct.unpack_from('<IBHHHH',b,0); p=13
    if b[p]==0xff: p+=3
    else: _,p=cs(b,p)
    _,p=cs(b,p); title,p=cs(b,p)
    if st&0x40: p+=2; _,p=cs(b,p)
    print('=== DIALOG',nm,repr(title))
    out=[]
    for i in range(n):
        x,y,w,h,cid,s=struct.unpack_from('<HHHHHI',b,p); p+=14
        c=b[p]
        if c&0x80: cls={0x80:'btn',0x81:'edit',0x82:'static',0x83:'list',0x84:'scroll',0x85:'combo'}.get(c,hex(c)); p+=1
        else: cls,p=cs(b,p)
        if b[p]==0xff: t='#%d'%struct.unpack_from('<H',b,p+1)[0]; p+=3
        else: t,p=cs(b,p)
        p+=1+b[p]
        out.append(f'{cls}:{t}({cid})' if t else f'{cls}({cid})')
    print('   '+'; '.join(out))
