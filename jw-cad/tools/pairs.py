"""pairs.py FOLDER - compares each .jwc with its .dxf, both ways; positions in real mm by the scale of group 0"""
import sys,os,glob,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode=True
import jwcread
def ents(p):
    L=open(p,'rb').read().decode('cp932','replace').replace('\r','').split('\n'); P=[(L[i].strip(),L[i+1]) for i in range(0,len(L)-1,2)]
    i=max(k for k,x in enumerate(P) if x==('2','ENTITIES')); out=[]; cur=None
    for c,v in P[i+1:]:
        if c=='0':
            if v.strip()=='ENDSEC': break
            cur=[v.strip(),{}]; out.append(cur)
        elif cur: cur[1].setdefault(c,v)
    return out
for j in sorted(glob.glob(sys.argv[1]+'/*.jwc')):
    n=j[:-4]; x=n+'.dxf'
    if not os.path.exists(x): print(f'{os.path.basename(n):11} no dxf'); continue
    d=jwcread.rd(j); s0=d['scale'][0]; E=ents(x); g=lambda e,*c:[float(e[1].get(k,0)) for k in c]
    near=lambda a,b,t:all(abs(p-q)<=t for p,q in zip(a,b)); kinds={}
    for e in E: kinds.setdefault(e[0],[]).append(e)
    miss=[]; tol=.02*s0
    ln=kinds.get('LINE',[])[:]; 
    for l in d['lines']:
        a=[v*s0 for v in l[:4]]; h=[e for e in ln if near(a,g(e,'10','20','11','21'),tol)]
        if h: ln.remove(h[0])
        else: miss.append(('line',[round(v,2) for v in l[:4]],'layer %02X'%l[6]))
    ar=kinds.get('ARC',[])+kinds.get('CIRCLE',[]); el=0
    for l in d['arcs']:
        if l[3]!=10000: el+=1; continue
        a=[v*s0 for v in l[:3]]; h=[e for e in ar if near(a,g(e,'10','20','40'),tol)]
        if h: ar.remove(h[0])
        else: miss.append(('arc',[round(v,2) for v in l[:3]]))
    tx=kinds.get('TEXT',[])[:]
    for l in d['texts']:
        h=[e for e in tx if e[1].get('1','').strip()==l[4].strip()]; h=sorted(h,key=lambda e:math.dist(g(e,'10','20'),(l[0]*s0,l[1]*s0)))
        if h: tx.remove(h[0])
        else: miss.append(('text',l[4],round(l[0]),round(l[1])))
    pt=kinds.get('POINT',[])[:]
    for l in d['points']:
        h=[e for e in pt if near([l[0]*s0,l[1]*s0],g(e,'10','20'),tol)]
        if h: pt.remove(h[0])
        else: miss.append(('point',round(l[0]),round(l[1])))
    left=[(e[0],e[1].get('1','').strip(),e[1].get('8','').strip(),[round(v/s0,2) for v in g(e,'10','20','11','21')]) for e in ln+ar+tx+pt]
    bad=0; C={1:4,2:7,3:3,4:2,5:6,6:5}
    lay=lambda b:(d['laynames'][b] or '%X-%X'%(b>>4,b&15))
    for kind,L in(('LINE',[(q[:4],('10','20','11','21'),q[5],q[6]) for q in d['lines']]),('ARC',[(q[:3],('10','20','40'),q[8],q[9]) for q in d['arcs'] if q[3]==10000])):
        for v,c,pen,l in L:
            a=[x*s0 for x in v]; K=kinds.get(kind,[])+(kinds.get('CIRCLE',[]) if kind=='ARC' else [])
            if not any(near(a,g(e,*c),tol) and e[1].get('8','').strip()==lay(l) and int(e[1].get('62',C[pen]))==C[pen] for e in K): bad+=1
    print(f'pen or layer differs {bad:3} |',end=' ')
    print(f'{os.path.basename(n):11} jwc {d["n"][:4]} ellipses {el} | dxf',{k:len(v) for k,v in kinds.items()},'| only in jwc',miss[:6],len(miss),'| only in dxf',left[:6],len(left))
