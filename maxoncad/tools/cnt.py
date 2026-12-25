"""cnt.py FILE.. - counts objects the way the program's Statistik does, from the format page's description"""
import sys; sys.path.insert(0,'.')
from mcd import *
def walk(d,o,e,v,kind,c,g):
    for t,a,b in blocks(d,o,e):
        if t=='GRP ':
            k=u(d,a+8); g[k]+=1; walk(d,a+(26 if k not in(6,7,8,9) else 62),b,v,kind+[k],c,g)
        else: c[('dim ' if any(k in(6,7,8,9) for k in kind) else '')+t]+=1
for f in sys.argv[1:]:
    d=open(f,'rb').read(); v=u(d,8); c=Counter(); g=Counter()
    for t,a,b in blocks(d,16,len(d)):
        if t=='GO2D': walk(d,a,b,v,[],c,g)
        if t=='FONS': print(f,'fonts',[d[x+4:y] for q,x,y in blocks(d,a,b)])
    print(f,dict(sorted(c.items())),'kinds',dict(sorted(g.items())))
