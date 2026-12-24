# dxfsum.py FILE... - counts the entities of a DXF and shows one of each
import sys
for f in sys.argv[1:]:
    L=[l.strip() for l in open(f,encoding='latin1')]; P=list(zip(L[::2],L[1::2])); s=P.index(('2','ENTITIES')); o=[]
    for c,v in P[s+1:]:
        if (c,v)==('0','ENDSEC'): break
        if c=='0': o.append([v])
        else: o[-1].append(c+'='+v)
    n={}; one={}
    for e in o: n[e[0]]=n.get(e[0],0)+1; one.setdefault(e[0],' '.join(e)[:230])
    print('==',f,n,sorted({x for e in o for x in e if x.startswith(('62=','6=','8='))}));
    for k in one: print('  ',one[k])
