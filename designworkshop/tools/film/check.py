"""check.py FILE.dw - compares every corner of the blind with what the film says, in inches"""
import sys,math; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dwread import read
W=[]
def b(p,s,n=1,d=(0,0,0),turn=None,top=None):
    for i in range(n):
        q=[a+i*c for a,c in zip(p,d)]; v=[(q[0]+s[0]*x,q[1]+s[1]*y,q[2]+s[2]*z) for z in(0,1) for x,y in((0,0),(1,0),(1,1),(0,1))]
        if top: v=[(x,y,z+(top if z>q[2] and y>q[1] else 0)) for x,y,z in v]
        W.append((v,s,turn))
b((0,0,0),(6,6,126),2,(90,0,0)); b((0,66,0),(6,6,134),2,(90,0,0)); b((0,6,34),(96,4,6),2,(0,56,0)); b((11,6,40),(2,60,6),4,(24,0,0))
b((-2,72,20),(100,2,6),2,(0,-74,0),22.5); b((-2,-1,20),(2,74,6),2,(98,0,0),22.5); b((0,6,46),(96,60,2)); b((12,40,64),(72,12,2)); b((82,40,48),(2,12,16),3,(-35,0,0))
b((0,6,48),(96,2,78)); b((94,8,48),(2,56,78),2,(-94,0,0),None,8); b((0,64,48),(96,2,86)); b((136,10,6),(10,30,2),5,(-10,0,8)); b((94,8,17),(54,2,10),2,(0,32,0),37.5)
b((136,42,0),(4,4,46)); b((98,42,0),(4,4,76)); b((92,42,58),(58,4,4),1,(0,0,0),37.5); b((-12,-6,130),(120,84,2),1,(0,0,0),7.5)
O=[o for o in read(sys.argv[1])['objects'] if o['kind']!='Group']; bad=0; print(len(O),'solids, wanted',len(W))
for i,(o,(v,s,t)) in enumerate(zip(O,W),1):
    g=[[c*12 for c in q[:3]] for q in o['verts']]
    if t is None: e=max(math.dist(p,q) for p,q in zip(g,v))
    else:
        L=[math.dist(g[0],g[k]) for k in(1,3,4)]; k=0 if s[0]>s[1] or s[2]<3 and s[0]>s[1] else 1; k=1 if i==34 else k; r=[g[(1,3)[k]][j]-g[0][j] for j in range(3)]; a=abs(math.degrees(math.asin(r[2]/L[k]))); e=max(max(abs(x-y) for x,y in zip(L,s)),abs(a-t))
    if e>.02: bad+=1; print('WRONG',i,round(e,2),[tuple(round(c,1) for c in q) for q in g])
    for p in o['openings']: print('opening in',i,[tuple(round(c*12,2) for c in q[:3]) for q in (p['verts'] if isinstance(p,dict) else p)][:4])
print('wrong:',bad)
