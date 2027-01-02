import sys,os,struct
img=open(sys.argv[1],'rb').read(); out=sys.argv[2]; bad=[]
ffs=img[3]&1
def blk(n): return img[n*512:n*512+512]
def L(b,o): return struct.unpack('>I',b[o:o+4])[0]
def ok(b): return len(b)==512 and sum(struct.unpack('>128I',b))&0xffffffff==0
seen=set()
def walk(n,path):
    b=blk(n)
    for i in range(72):
        h=L(b,24+4*i)
        while h and h<len(img)//512 and h not in seen:
            seen.add(h); e=blk(h)
            name=e[433:433+min(e[432],30)].decode('latin1').replace('/','_')
            p=os.path.join(path,name); st=struct.unpack('>i',e[508:512])[0]
            if st==2: os.makedirs(p,exist_ok=True); walk(h,p)
            elif st==-3:
                size=L(e,324); data=b''; x=e; probs=[]
                if not ok(e): probs.append('header checksum')
                while x and len(data)<size:
                    cnt=L(x,8)
                    for k in range(min(cnt,72)):
                        d=L(x,308-4*k); db=blk(d)
                        if not ok(db) and not ffs: probs.append('data block %d'%d)
                        data+= db if ffs else db[24:24+min(L(db,12),488)] if len(db)==512 else b''
                    nx=L(x,504); x=blk(nx) if 0<nx<len(img)//512 else None
                if len(data)<size: probs.append('short %d of %d'%(len(data),size))
                open(p,'wb').write(data[:size])
                if probs: bad.append((p[len(out)+1:],probs[:4]))
            h=L(e,496)
os.makedirs(out,exist_ok=True); walk(880,out)
print('ffs' if ffs else 'ofs','files',sum(len(f) for _,_,f in os.walk(out)),'bad',len(bad))
for b in bad: print('  ',b)
