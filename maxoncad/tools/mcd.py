#!/usr/bin/env python3
"""mcd.py FILE... - lists what is in a MaxonCAD drawing or library. -s = only counts. Run with python3 -I"""
import struct,sys
from collections import Counter
u=lambda d,o: struct.unpack_from('>I',d,o)[0]
def blocks(d,o,e):
    while o+8<=e:
        t=d[o:o+4].decode('latin1'); n=u(d,o+4)
        if t=='POLY' : n+=POLYX
        yield t,o+8,o+8+n; o+=8+n+(n&1)
POLYX=4
F=lambda d,o,n: [round(x,3) for x in struct.unpack_from(f'>{n}f',d,o)]
N={'LINE':4,'CIRC':3,'CARC':5,'ELLP':4,'EARC':6,'REAC':7}
def show(d,o,e,v,ind=0,out=print,cnt=None):
    for t,a,b in blocks(d,o,e):
        if cnt is not None: cnt[t]+=1
        p=' '*ind+f'{o and a-8:6} {t} '
        if t in('VARS','PENS','LYRS','GO2D','GRPS','FONS','LIBS'): out(p); show(d,a,b,v,ind+2,out,cnt)
        elif t in('PEN ','PENT','ORIG','RULR','GRID','AXIS','STVW','PAGE','WNDW','GROU'): out(p+d[a:b].hex(' ',4))
        elif t in('LAYR','LAYT','LYRT'): out(p+d[a:a+6].hex()+' '+repr(d[a+6:b].decode('latin1')))
        elif t=='FONT': out(p+str(u(d,a))+' '+repr(d[a+4:b]))
        elif t=='GRP ':
            h=26 if u(d,a+8) not in(6,7,8,9) else 62
            out(p+f'kind {u(d,a+8)} members {u(d,a+12)} '+d[a:a+26].hex(' ',4)+('' if h==26 else ' dim '+d[a+26:a+62].hex(' ',4))); show(d,a+h,b,v,ind+2,out,cnt)
        else:
            q=a+(8 if v!=1 else 0); pre=('g%d/%x '%(u(d,a+4),u(d,a)) if v!=1 else '')+f'lay {u(d,q)} pen {u(d,q+4)} '
            r=q+8
            if t in N: out(p+pre+str(F(d,r,N[t]))+(' + '+d[r+4*N[t]:b].hex(' ',4) if b>r+4*N[t] else ''))
            elif t in('MLIN','MARC'): k=N[{'MLIN':'LINE','MARC':'CARC'}[t]]; out(p+pre+str(F(d,r,k))+' then '+d[r+4*k:b].hex(' ',4))
            elif t=='POLY': c=F(d,r,2); n=u(d,r+8); out(p+pre+f'centre {c} bytes {n} '+str(F(d,r+12,min(24,(b-r-12)//4)))+f' ({(b-r-12)//4} floats)')
            elif t=='TEXT':
                x=F(d,r,2); f=u(d,r+8); H=F(d,r+12,1); W=struct.unpack_from('>d',d,r+16)[0]; g=F(d,r+24,2); out(p+pre+f'{x} font {f} h {H} w {W:.3f} ang/slant {g} {d[r+32:r+36].hex()} {d[r+36:b]!r}')
            else: out(p+f'?? {b-a} '+d[a:min(b,a+64)].hex(' ',4))
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x!='-s']; s='-s' in sys.argv
    for f in a:
        d=open(f,'rb').read(); v=u(d,8); print('==',f.split('/')[-1],len(d),d[:8],hex(v),'len',u(d,12)); c=Counter()
        show(d,16,len(d),v,0,(lambda *x:0) if s else print,c); print(dict(c))
