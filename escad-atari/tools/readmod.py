#!/usr/bin/env python3
"""readmod.py FILE.MOD... - list the elements of an ESCAD A.63 drawing."""
import sys
KINDS={1:'slanted or help line',2:'circle/arc',3:'line',4:'point',8:'fill',9:'text'}
def read(path):
    rows=open(path,'rb').read().decode('cp437').splitlines()
    end=rows.index('ENDDEF'); out={'header':rows[:end],'elements':[]}
    for r in rows[end+1:]:
        if not r.strip(): continue
        f=r.split(','); t=int(f[1])
        e={'flag':int(f[0]),'type':t,'kind':KINDS.get(t,'?')}
        if t==9:
            e.update(x=float(f[2]),y=float(f[3]),angle=float(f[4]),size=float(f[5]),colour=int(f[6]),style=int(f[7]),
                     text=','.join(f[11:]))
        else:
            x1,y1,x2,y2=map(float,f[2:6]); e.update(colour=int(f[6]),style=int(f[7]))
            cx,cy,rad=map(float,f[8:11])
            if t==2: e.update(start=(x1,y1),end=(x2,y2),centre=(cx,cy),radius=rad)
            elif t==4: e.update(at=(cx,cy))
            elif t==8: e.update(at=(x1,y1))
            else: e.update(start=(x1,y1),end=(x2,y2))
        out['elements'].append(e)
    return out
if __name__=='__main__':
    for p in sys.argv[1:]:
        d=read(p); print(p, d['header'][:3], len(d['elements']),'elements')
        for e in d['elements']: print('  ',e)
