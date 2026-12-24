"""dup.py PART... - lists objects that lie on top of each other in a part, and shows how many of each kind are on each level"""
import sys,struct,collections
sys.path.insert(0,__file__.rsplit('/',2)[0])
from prt import recs,D
for p in sys.argv[1:]:
    C=collections.Counter(); S=collections.defaultdict(list)
    for o,c,t,f,g,d in recs(open(p,'rb').read()):
        if c!=2 or t not in(2,3): continue
        H=struct.unpack_from('<32H',d,0); n=struct.unpack_from('<I',d,0)[0]; C[('line','arc')[t-2],H[24],H[6],H[7]]+=1
        k=tuple(sorted((tuple(round(x,3) for x in D(d,64,3)),tuple(round(x,3) for x in D(d,88,3))))) if t==2 else (H[12],)+tuple(round(x,3) for x in D(d,64,4))+((round(D(d,96,1)[0],3),) if D(d,104,1)[0]<6.28 else ())
        S[t,k].append(n)
    print(p.split('/')[-1],dict(C),'DOUBLED',[v for v in S.values() if len(v)>1])
