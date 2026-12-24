#!/usr/bin/env python3
# gc110.py FILE - list the records of a GammaCAD 1.10 drawing or symbol (no lengths in the file, so each size is worked out)
import sys,struct
def recs(d):
    p=0x66
    U=lambda f,o:struct.unpack_from('<'+f,d,o)
    while p<len(d):
        t,=U('H',p); q=p+2; e=[]
        if t==4: yield p,t,[d[q:q+9].split(b'\0')[0],U('dd',q+9)]; p=q+25; continue
        if t==5:
            z=d.index(b'\0',q); e=[d[q:z]]; q=z+1
            yield p,t,e
            if t==5: yield q,'tail',[d[q:].hex(' ')[:2000]]; return
            p=q; continue
        c='%d:%06x'%U('HI',q); xy=U('dd',q+6); q+=22
        if t in(1,2,6):
            lt,w=U('Hd',q); q+=10; n={1:2,2:3,6:1}[t]; e=[c,xy,lt,w,U('%dd'%n,q)]; q+=8*n
        elif t==7: e=[c,xy,*U('Hd',q)]; q+=10
        elif t==8:
            e=[c,xy,*U('H3dHH',q)] if 0 else [c,xy,U('H',q)[0],U('3d',q+2),*U('HH',q+26)]; n=e[-1]; q+=30; e.append(d[q:q+n]); q+=n
        elif t==3: e=[c,xy,d[q:q+9].split(b'\0')[0],U('2d',q+9)]; q+=25
        else: yield p,t,['?',d[p:p+120].hex(' ')]; return
        yield p,t,e; p=q
if __name__=='__main__':
    d=open(sys.argv[1],'rb').read()
    print(d[:30],len(d),struct.unpack_from('<12d',d,34))
    for r in recs(d): print(r[0],r[1],*r[2])
