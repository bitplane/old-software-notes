import sys,struct
d=open(sys.argv[1],'rb').read()
ne=struct.unpack_from('<I',d,0x3c)[0]
assert d[ne:ne+2]==b'NE'
rt=ne+struct.unpack_from('<H',d,ne+0x24)[0]
shift=struct.unpack_from('<H',d,rt)[0]; p=rt+2
res=[]
while True:
    tid,cnt=struct.unpack_from('<HH',d,p)
    if tid==0: break
    p+=8
    for i in range(cnt):
        off,ln,fl,rid,_,_=struct.unpack_from('<6H',d,p); p+=12
        res.append((tid&0x7fff if tid&0x8000 else tid,rid&0x7fff,d[off<<shift:(off+ln)<<shift]))
def z(b,i):
    j=b.index(0,i); return b[i:j].decode('cp1252'),j+1
for t,i,b in res:
    if t==4:
        print('MENU',i); q=4; lv=[0]
        def items(q,depth):
            while q<len(b):
                fl=struct.unpack_from('<H',b,q)[0]; q+=2
                if fl&0x10:
                    s,q=z(b,q); print('  '*depth+'> '+s.replace('\t',' | ')); q=items(q,depth+1)
                else:
                    cid=struct.unpack_from('<H',b,q)[0]; q+=2
                    s,q=z(b,q); print('  '*depth+(s.replace('\t',' | ') or '---')+('  #%d'%cid if s else '')+(' [grayed]' if fl&1 else '')+(' [checked]' if fl&8 else ''))
                if fl&0x80: return q
            return q
        items(q,1)
    elif t==6:
        q=0
        for k in range(16):
            if q>=len(b): break
            n=b[q]; q+=1
            if n: print('STR',(i-1)*16+k,repr(b[q:q+n].decode('cp1252')))
            q+=n
    elif t==5:
        try:
            st=struct.unpack_from('<I',b,0)[0]; n=b[4]; q=13
            def nm(q):
                if b[q]==0xff: return '#%d'%struct.unpack_from('<H',b,q+1)[0],q+3
                return z(b,q)
            _,q=nm(q); _,q=nm(q); cap,q=z(b,q)
            if st&0x40: q+=2; _,q=z(b,q)
            cs=[]
            for k in range(n):
                x,y,cx,cy,cid,cs_=struct.unpack_from('<5HI',b,q); q+=14
                if b[q]&0x80: cls=b[q]; q+=1
                else: cls,q=z(b,q)
                txt,q=nm(q); q+=1+b[q]
                if txt: cs.append(txt.replace('\t',' '))
            print('DIALOG',i,repr(cap),' / '.join(cs))
        except Exception as e: print('DIALOG',i,'?',e)
    elif t==9:
        print('ACCEL',i,' '.join('(%02x %d %d)'%(b[q],struct.unpack_from('<H',b,q+1)[0],struct.unpack_from('<H',b,q+3)[0]) for q in range(0,len(b)-4,5)))
