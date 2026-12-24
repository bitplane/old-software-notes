#!/usr/bin/env python3
"""dcread.py FILE... - lists the lines in DANCAD3D's binary files (.2D, .3D, .3DE, SET.3DE) and text files (.ASC)"""
import sys,struct,re
def real(b):
    if b[0]==0: return 0.0
    m=int.from_bytes(b[1:6],'little'); s=-1 if m>>39 else 1
    return s*(1+(m&(1<<39)-1)/(1<<39))*2.0**(b[0]-129)
def reals(b,o,n): return [real(b[o+6*i:o+6*i+6]) for i in range(n)]
def read(fn):
    """-> kind, [(coordinates, attribute bytes)]"""
    b=open(fn,'rb').read()
    if fn.upper().endswith('SET.3DE'): return 'set',[(reals(b,i,3),()) for i in range(0,len(b),18)]
    if b.lstrip()[:1]==b'{' or b[:5]==b'ENTER':
        o=[]
        for l in b.decode('cp437').split('ENTER',1)[1].splitlines()[1:]:
            v=[float(x) for x in l.split()[:10]]
            if len(v)<10 or not any(v): break
            o.append((v[:6],tuple(int(x)&255 for x in v[6:])))
        return 'text',o
    n=struct.unpack('<H',b[:2])[0]
    if len(b)==128+40*n:      # 128 bytes of header, then all x1, all y1, ... all z2, all colours, all widths, all a, all b
        a=b[128+36*n:]; v=reals(b,128,6*n); return 'quick',[(v[i::n],tuple(a[i+n*k] for k in range(4))) for i in range(n)]
    n=round(real(b))
    if len(b)==6+42*n: k,c='real3d',6
    elif len(b)==6+30*n: k,c='real2d',4
    else: raise SystemExit(f'{fn}: not known')
    a=b[6+6*c*n:]; return k,[(reals(b,6+6*c*i,c),tuple(a[6*i:6*i+6])) for i in range(n)]
if __name__=='__main__':
    for f in sys.argv[1:]:
        k,L=read(f); print(f'{f}: {k}, {len(L)}')
        for c,a in L: print('  ',' '.join('%9.4f'%x for x in c),' ',*a)
