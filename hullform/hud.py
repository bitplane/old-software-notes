#!/usr/bin/env python3
"""hud.py FILE.HUD ... - reads a hull of Hullform 3.28A (.HUD), as described in format.md.
Heights (z) are as the file stores them: downward from the waterline. The first section is the stem, seen from the side."""
import sys
def num(t):
    """a value that doesn't fit its field is written as stars: None"""
    return None if '*' in t else float(t)
def read(path):
    L=open(path,'rb').read().decode('ascii').split('\r\n')
    if L and L[-1]=='': L.pop()
    h=L[0]
    d=dict(displacement=float(h[0:12]),lcg=float(h[12:22]),vcg=float(h[22:32]),unit=int(h[32:36]),lines=int(h[36:40]),stemline=int(h[40:44]),sections=[])
    n=d['lines']; i=1
    while i<len(L) and L[i].strip():
        x=float(L[i][0:9]); rows=[]; k=0
        while k<n:
            a=L[i]; i+=1
            for j in range(min(2,n-k)):
                p=9+35*j; rows.append(tuple(num(a[p+q:p+q+w]) for q,w in ((0,9),(9,9),(18,9),(27,8)))); k+=1
        d['sections'].append((x,rows))
    d['left over']=L[i:]
    return d
if __name__=='__main__':
    U={1:'m, kg',2:'m, tonne',3:'ft, lb',4:'ft, ton'}
    for f in sys.argv[1:]:
        d=read(f)
        print(f"{f}: {len(d['sections'])} sections, {d['lines']} lines, stem on line {d['stemline']}, {U.get(d['unit'],d['unit'])}; weight {d['displacement']}, centre {d['lcg']} back, {d['vcg']} down")
        for x,rows in d['sections']: print('  %9.4f'%x,' | '.join(' '.join('?' if v is None else '%g'%v for v in r) for r in rows))
        if any(l.strip() for l in d['left over']): print('  left over:',d['left over'])
