#!/usr/bin/env python3
# gc1rec.py FILE [-x] - list the records of a version 2 or 3 GammaCAD drawing, plain or in an OLE file, decoded as far as known
import sys,struct,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gc1dump import load
def recs(d):
    v3=d[13:14]>=b'3'; i=32+struct.unpack_from('<H',d,30)[0]
    while i+4<=len(d):
        if v3: n,t=struct.unpack_from('<IH',d,i); h=6
        else: n,t=struct.unpack_from('<HH',d,i); h=4
        yield i,n,t,d[i+h:i+n]
        if n<h: break
        i+=n
    if i<len(d): print('left over',len(d)-i,d[i:].hex(' ',2)[:200])
if __name__=='__main__':
    d,o=load(sys.argv[1]); x='-x' in sys.argv
    print(d[:30].rstrip(),'header',struct.unpack_from('<H',d,30)[0],'size',len(d))
    for i,n,t,b in recs(d):
        D=lambda a,k:tuple(round(q,6) for q in struct.unpack_from('<%dd'%k,b,a)); s=''
        if t in(1,2,6): 
            f,c=struct.unpack_from('<HI',b); s='col %06x f %d %s type %d width %s %s'%(c,f,D(6,2),*struct.unpack_from('<H',b,22),D(24,1),D(32,(len(b)-32)//8))
        elif t==7: s='f %d col %06x %s type %d size %s'%(*struct.unpack_from('<HI',b),D(6,2),struct.unpack_from('<H',b,22)[0],D(24,1))
        elif t==22: s='FILL col %06x %s type %d'%(struct.unpack_from('<I',b,2)[0],D(6,2),struct.unpack_from('<h',b,22)[0])
        elif t==19: s='PLINE col %06x %s type %d width %s closed %d'%(struct.unpack_from('<I',b,2)[0],D(6,2),struct.unpack_from('<H',b,22)[0],D(24,1),struct.unpack_from('<H',b,32)[0])
        elif t==21: s='V %s %s'%(b[:6].hex(),D(6,2))
        elif t==8: s='TEXT col %06x %s font %d height %s wscale %s angle %s orient %s just %d %r'%(struct.unpack_from('<I',b,2)[0],D(6,2),struct.unpack_from('<h',b,22)[0],*D(24,4),struct.unpack_from('<H',b,56)[0],b[60:60+struct.unpack_from('<H',b,58)[0]])
        elif t==13: s='FONT %d weight %d italic,underline,strike,charset %s name %s | %s'%(struct.unpack_from('<H',b)[0],struct.unpack_from('<I',b,18)[0],b[22:26].hex(),b[30:].split(b'\0')[0],b.hex(' ',2))
        elif t in(5,4,20): s=repr(b[2:2+struct.unpack_from('<H',b)[0]])+' '+b[2+struct.unpack_from('<H',b)[0]:].hex(' ',2)
        if not s or x: s+=' | '+b.hex(' ',2)[:1400]+' '+''.join(chr(c) if 31<c<127 else '.' for c in b[:80])
        print('%5d len %3d t %2d %s'%(i,n,t,s))
