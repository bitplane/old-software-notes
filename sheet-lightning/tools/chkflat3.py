"flat patterns of cut cones: ours laid on the program's by least distance, then our corners against its outline points"
import sys,math; sys.path.insert(0,'.'); import numpy as np,dxf,sheetlightning as s
from scipy.optimize import minimize
for n in sys.argv[1:]:
    d=s.read(f'../drawings/{n}.GR'+('P' if n=='TEEOFF2' else 'D')); P=[np.array(q[:-1]) for q in dxf.polys(f'../drawings/{n}F.DXF')]
    for p in d['parts']:
        at,S=s.flat(d,p); T=s.trimmed(d,p); o=np.array([at(i,t[e]) for e in(0,1) for i,t in enumerate(T)]); o-=o.mean(0); best=(9e9,)
        for k,q in enumerate(P):
            c=(q.max(0)+q.min(0))/2
            for m in(1,-1):
                w=o*[m,1]
                def f(v,full=0):
                    a=v[2]; r=w@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+v[:2]; e=np.sqrt(((r[:,None]-q[None])**2).sum(2)).min(1); return e.max() if full else (np.minimum(e,40)**2).mean()
                for a in range(0,360,45):
                    r=minimize(f,[*c,math.radians(a)],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-12,maxiter=3000)); e=f(r.x,1)
                    if e<best[0]: best=(e,k,m,round(math.degrees(r.x[2]),1))
        print(n,'piece',p['id'],'worst of our corners %.4f'%best[0],best[1:])
