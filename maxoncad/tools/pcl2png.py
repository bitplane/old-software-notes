#!/usr/bin/env python3
"""pcl2png.py IN OUT - draws the raster pages of an HP DeskJet print file as pictures (OUT-1.png, ...). Black only, or 3 colour planes; packing modes 0-3. Run with python3 -I"""
import re,sys
from PIL import Image
def unpack(m,d,seed):
    if m==0: return bytes(d)
    o=bytearray()
    if m==1:
        for i in range(0,len(d)-1,2): o+=bytes([d[i+1]])*(d[i]+1)
        return bytes(o)
    if m==2:
        i=0
        while i<len(d):
            n=d[i]; i+=1
            if n<128: o+=d[i:i+n+1]; i+=n+1
            elif n>128: o+=d[i:i+1]*(257-n); i+=1
        return bytes(o)
    o=bytearray(seed); i=p=0
    while i<len(d):
        c=d[i]; i+=1; n=(c>>5)+1; k=c&31
        if k==31:
            while True:
                x=d[i]; i+=1; k+=x
                if x<255: break
        p+=k; o+=bytes(max(0,p+n-len(o))); o[p:p+n]=d[i:i+n]; i+=n; p+=n
    return bytes(o)
d=open(sys.argv[1],'rb').read(); i=0; mode=0; planes=1; rows=[]; cur=[]; pages=[]; seed=b''; cmds={}; dpi=75
while i<len(d):
    if d[i]==12:
        if rows: pages.append((dpi,planes,rows)); rows=[]
        i+=1; continue
    if d[i]!=27: i+=1; continue
    m=re.match(rb'\x1b([!-/])([`-~]?)',d[i:i+4])
    if not m: i+=2; continue
    g=m.group(1)+m.group(2); i+=m.end()
    while True:
        m=re.match(rb'([-+]?[\d.]*)([@-~])',d[i:i+12])
        if not m: break
        i+=m.end(); v=int(float(m.group(1) or 0)); c=m.group(2); k=(g+c.upper()).decode(); cmds[k]=cmds.get(k,0)+1
        if k=='*bM': mode=v
        elif k=='*tR': dpi=v
        elif k=='*rU': planes=abs(v)
        elif k in('*bW','*bV'):
            r=unpack(mode,d[i:i+v],seed); i+=v; seed=r; cur.append(r)
            if k=='*bW': rows.append(cur); cur=[]
        elif k=='*pY' or k=='*bY': rows+=[[b'']]*v if k=='*bY' else []
        if c.isupper() or c==b'@': break
if rows: pages.append((dpi,planes,rows))
print({k:v for k,v in cmds.items()})
for n,(dpi,pl,rows) in enumerate(pages,1):
    w=max(len(p) for r in rows for p in r) or 1; print('page',n,dpi,'dpi',pl,'planes',w*8,'x',len(rows))
    b=[Image.frombytes('1',(w*8,len(rows)),b''.join((r[q] if q<len(r) else b'').ljust(w,b'\0') for r in rows)).convert('L').point(lambda x:255-x) for q in range(pl)]
    (b[0] if pl==1 else Image.merge('RGB',b[:3])).save(f'{sys.argv[2]}-{n}.png',optimize=True,dpi=(dpi,dpi))
