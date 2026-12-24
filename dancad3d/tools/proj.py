import sys; sys.path.insert(0,'.'); from dcread import read; import numpy as np, itertools
P=np.array([l[0] for l in read('got/3D/VIEWS.3D')[1]]).reshape(-1,3)
def g(f): return np.array([l[0] for l in read(f'got/2D/{f}.2D')[1]]).reshape(-1,2)/240
def R(ax,d):
    c,s=np.cos(np.radians(d)),np.sin(np.radians(d)); m=np.eye(3); i,j=[(1,2),(2,0),(0,1)][ax]; m[i,i]=m[j,j]=c; m[i,j]=-s; m[j,i]=s; return m
for f,ax in (('VX30',0),('VY30',1),('VZ30',2)):
    for sg in(1,-1): print(f,sg,np.abs((P@R(ax,30*sg).T)[:,:2]-g(f)).max())
G=g('VALL')
for o in itertools.permutations(range(3)):
  for sg in itertools.product((1,-1),repeat=3):
    M=np.eye(3)
    for a in o: M=R(a,sg[a]*[20,-35,10][a])@M
    e=np.abs((P@M.T)[:,:2]-G).max()
    if e<.01: print('order',o,sg,e); best=M
for f in ('VPERN4','VPERP4'):
    q=g(f); r=q[:,0]/P[:,0]; print(f,sorted(set(zip(P[:,2],np.round(r,5)))))
Q=P@best.T; q=g('VPERS'); print(np.c_[Q,q][:6]); 
for d in(4,-4):
    k=d/(d-Q[:,2]) ; print(d,(q-Q[:,:2]*k[:,None])[:4]*240); k=d/(d+Q[:,2]); print(d,(q-Q[:,:2]*k[:,None])[:4]*240)
