#!/usr/bin/env python3
"""cad.py FILE... - lists what is in IntroCAD .cad files. -s = one line per primitive with only its size"""
import sys,struct
def ffp(b):
    m=b[0]<<16|b[1]<<8|b[2]; e=(b[3]&127)-64
    return (-1 if b[3]&128 else 1)*m/2**24*2.0**e if m else 0.0
def read(d):
    assert d[:4]==b'\0\x12\xd6\x44',d[:4]; o=4; out=[]
    while o<len(d):
        n,c,l,g,t,z=d[o:o+6]; o+=6; assert o+8*n<=len(d),'cut short'
        out.append((n,c,l,g,t,z,[(ffp(d[o+8*i:]),ffp(d[o+8*i+4:])) for i in range(n)])); o+=8*n
    assert o==len(d); return out
if __name__=='__main__':
    a=sys.argv[1:]; s='-s' in a
    for f in a:
        if f=='-s': continue
        p=read(open(f,'rb').read()); print('==',f.split('/')[-1],len(p),'primitives')
        for i,(n,c,l,g,t,z,q) in enumerate(p): print(f'{i:3} n={n} col={c} type={l} cont={g} thick={t} {z}',' '.join(f'({x:.4f},{y:.4f})' for x,y in (q if not s else [(min(x for x,y in q),min(y for x,y in q)),(max(x for x,y in q),max(y for x,y in q))])))
