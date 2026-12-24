#!/usr/bin/python3
# pre.py MODEL.json... - work a model out before it is typed in, with fecheck's solver: movement, forces in the members and stress
import sys,json,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); import fecheck as fc
def load(p):
    J=json.load(open(p)); refs=[r for r in {e[2] for e in J['elements']}|{e[0] for e in J['elements']}|{e[1] for e in J['elements']}]
    use={e[i] for e in J['elements'] for i in (0,1)}; N=[n for n in J['nodes'] if n[0] in use]+[n for n in J['nodes'] if n[0] not in use]; ix={n[0]:i+1 for i,n in enumerate(N)}
    M=dict(op=3 if J.get('dynamic') else 1,size=[len(use)],nodes=[(float(n[1]),float(n[2]),float(n[3]),n[0]) for n in N],el=[],loads=[],inertia=[]); T=dict(straight=1,tapered=2,pinned=3)
    for o,a,r,s in J['elements']:
        q=J['sections'][s]; M['el'].append(([s,T[q[0]],0,0,0,0,0,0,ix[o],ix[a],ix[r]],[float(z) for z in q[1:]]))
    M['bounds']=[[ix[n]]+[{'fix':1e-90,'free':0}.get(z,z) for z in b] for n,b in J['bounds']]; M['loads']=[[ix[l[0]]]+[float(z) for z in l[1:]] for l in J['loads']]
    for k in J.get('mass',[]):
        n=N[ix[k[0]]-1]; M['loads'].append([ix[k[0]]]+[int(c in k[1]) for c in 'XYZxyz']); M['inertia'].append([k[0]]+k[2:6]+(k[6:9] if len(k)>6 else [float(z) for z in n[1:]]))
    return J,M
if __name__=='__main__':
    np.set_printoptions(precision=4,suppress=True,linewidth=160)
    for p in sys.argv[1:]:
        J,M=load(p); print('==',J['name'],J['title'])
        if M['op']==3: print('  Hz',np.array(fc.modes(M)[0][:8])); continue
        n,u,R,EL=fc.solve(M)
        for i in range(n): print('  node',M['nodes'][i][3],u[6*i:6*i+6],' held' if abs(R[6*i:6*i+6]).max()>1e-3 else '',R[6*i:6*i+6].round(1) if abs(R[6*i:6*i+6]).max()>1e-3 else '')
        for (d,T,k),e in zip(EL,M['el']): f=k@T@u[d]; print('  ',J['name'],e[0][0],e[0][8:11],'push/pull %.0f  Mz %.0f %.0f  My %.0f %.0f  T %.0f'%(f[6],f[5],f[11],f[4],f[10],f[9]))
