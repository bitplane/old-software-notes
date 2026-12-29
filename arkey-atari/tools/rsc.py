import sys,struct
b=open(sys.argv[1],'rb').read()
h=struct.unpack('>18H',b[:36])
_,obj,ted,ib,bb,frstr,strg,imd,frimg,trind,nobs,ntree,nted,nib,nbb,nstr,nimg,size=h
def cs(o): 
    e=b.index(b'\0',o); return b[o:e].decode('latin1')
def L(o): return struct.unpack('>I',b[o:o+4])[0]
for t in range(ntree):
    root=L(trind+4*t); print(f'--- tree {t}')
    i=0
    while True:
        o=root+24*i
        nx,hd,tl,ty,fl,st,spec,x,y,w,hh=struct.unpack('>hhhHHHIHHHH',b[o:o+24]); ty&=0xff
        s=''
        if ty in(26,28,32): s=repr(cs(spec))
        elif ty in(21,22,29,30):
            p,pt,pv=struct.unpack('>III',b[spec:spec+12]); s='ted '+repr(cs(p))+' / '+repr(cs(pt))
        elif ty==27: s='char '+chr(spec>>24)
        if s and not (ty==28 and set(cs(spec))<={'-',' '}):
            print(i,ty,('DIS ' if st&8 else '')+('CHK ' if st&4 else '')+s)
        if fl&0x20: break
        i+=1
print('--- free strings')
for k in range(nstr): print(k,repr(cs(L(frstr+4*k))))
