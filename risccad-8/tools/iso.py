#!/usr/bin/env python3
"""iso.py ISO OUTDIR - unpack an Acorn CD: names get ! back and ,xxx filetypes from the ARCHIMEDES system-use field."""
import os,struct,sys
data=open(sys.argv[1],'rb').read(); out=os.path.abspath(sys.argv[2])
root=data[16*2048+156:16*2048+190]
def walk(rec,path,depth=0):
    lba=struct.unpack_from('<I',rec,2)[0]; size=struct.unpack_from('<I',rec,10)[0]
    pos=lba*2048; end=pos+size
    while pos<end:
        n=data[pos]
        if n==0: pos=(pos//2048+1)*2048; continue
        r=data[pos:pos+n]; pos+=n
        nl=r[32]; name=r[33:33+nl]
        if name in (b'\0',b'\1'): continue
        su=r[33+nl+(1-nl%2):]
        name=name.split(b';')[0].rstrip(b'.').decode('latin-1')
        typ=None; i=su.find(b'ARCHIMEDES')
        if i>=0:
            load,exe,attr=struct.unpack_from('<III',su,i+10)
            if attr&0x100 and name.startswith('_'): name='!'+name[1:]
            if load>>20==0xfff: typ='%03x'%((load>>8)&0xfff)
        name=name.replace('.','/').replace('/','.') if False else name
        if '/' in name or name in ('.','..'): continue
        p=os.path.join(out,path,name)
        if r[25]&2:
            os.makedirs(p,exist_ok=True); walk(r,os.path.join(path,name),depth+1)
        else:
            if typ: p+=','+typ
            l=struct.unpack_from('<I',r,2)[0]; s=struct.unpack_from('<I',r,10)[0]
            os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(data[l*2048:l*2048+s])
os.makedirs(out,exist_ok=True); walk(root,'')
