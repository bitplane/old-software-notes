"""Compare two ArCon projects section by section (kind, building): lengths, and bytes that differ"""
import sys
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0]); from acp import *
A,B=[ (rd(p)) for p in sys.argv[1:3]]
def S(b): return {(a,k):b[o:o+l] for i,a,k,o,l,s in table(b) if o}
x,y=S(A),S(B)
for k in sorted(set(x)|set(y),key=lambda t:(t[1],t[0])):
    p,q=x.get(k,b''),y.get(k,b'')
    if p!=q: print('kind',k[1],'bld',k[0],len(p),len(q),'differs at',[i for i in range(min(len(p),len(q))) if p[i]!=q[i]][:12])
