#!/usr/bin/python3
# fecheck.py FILE.FEM... - read a CADRE model, calculate it again with an ordinary frame program written for this, and compare with the results in FILE.DTA
import sys,numpy as np,os
FREF=1.0   # for models that float freely: a frequency near the lowest, so that the sums stay exact
def read(p):
    L=open(p,encoding='cp1252').read().replace('\r','').split('\n'); S={};k=None
    for l in L:
        if l.startswith('['): k=l.strip('[]'); S[k]=[]
        elif k and l.strip(): S[k].append([q.strip() for q in l.split(',')])
    M=dict(op=int(S['Operation'][0][0]),size=[int(q) for q in S['Size'][0]],raw=S)
    M['nodes']=[tuple(map(float,q)) for q in S['Nodes']]; M['el']=[]
    for a,b in zip(S['Elements'][::2],S['Elements'][1::2]): M['el'].append((a,[float(q) for q in b]))
    M['bounds']=[[float(q) for q in r] for r in S['Bounds']]; M['loads']=[[float(q) for q in r] for r in S.get('Loads',[])]
    M['inertia']=[[float(q) for q in r] for r in S.get('Inertia',[])]
    return M
def axes(p,q,r):
    x=q-p; L=np.linalg.norm(x); x=x/L; z=np.cross(x,r-p); z/=np.linalg.norm(z); return L,np.array([x,np.cross(z,x),z])   # y on the side of the reference node
def plane(EI,L,f1,f2):   # bending with end fixity f (0 pin, 1 stiff, between: spring k=EI/L*2f/(1-f))
    K=EI/L**3*np.array([[12,6*L,-12,6*L],[6*L,4*L*L,-6*L,2*L*L],[-12,-6*L,12,-6*L],[6*L,2*L*L,-6*L,4*L*L]])
    if f1==1 and f2==1: return K
    n=6; B=np.zeros((6,6)); ix=[0,4,2,5]  # inner rotations 4,5
    for i,a in enumerate(ix):
        for j,b in enumerate(ix): B[a,b]+=K[i,j]
    for f,o,i in ((f1,1,4),(f2,3,5)):
        k=1e9*EI/L if f==1 else 2*EI/L*f/(1-f)
        B[o,o]+=k;B[i,i]+=k;B[o,i]-=k;B[i,o]-=k
    a,b=[0,1,2,3],[4,5]; return B[np.ix_(a,a)]-B[np.ix_(a,b)]@np.linalg.solve(B[np.ix_(b,b)],B[np.ix_(b,a)])
def taper(EIo,EIa,L):   # exact for EI running straight from one end to the other: flexibility by integration
    s,w=np.polynomial.legendre.leggauss(60); s=(s+1)/2*L; w=w/2*L; EI=EIo+(EIa-EIo)*s/L
    F=np.array([[np.sum(w*(L-s)**2/EI),np.sum(w*(L-s)/EI)],[np.sum(w*(L-s)/EI),np.sum(w/EI)]])  # tip v,t from tip force, moment
    k=np.linalg.inv(F); T=np.array([[-1,-L,1,0],[0,-1,0,1]]); return T.T@k@T
def ke(t,P,L):
    K=np.zeros((12,12)); ty=int(t)
    if ty==2:
        m=lambda a,b:(a-b)/np.log(a/b) if a!=b else a
        ax=m(P[0],P[4])/L; tor=m(P[3],P[7])/L; Kz=taper(P[2],P[6],L); Ky=taper(P[1],P[5],L)
    else:
        f=P[4:8] if ty==3 else [1,1,1,1]; ax=P[0]/L; tor=P[3]/L; Ky=plane(P[1],L,f[0],f[2]); Kz=plane(P[2],L,f[1],f[3])
    for k,i in ((ax,0),(tor,3)): K[i,i]+=k;K[i+6,i+6]+=k;K[i,i+6]-=k;K[i+6,i]-=k
    a=[1,5,7,11]; K[np.ix_(a,a)]+=Kz; a=[2,4,8,10]; s=np.diag([1,-1,1,-1]); K[np.ix_(a,a)]+=s@Ky@s
    return K
def assemble(M):
    X=np.array([n[:3] for n in M['nodes']]); n=M['size'][0]; K=np.zeros((6*n,6*n)); EL=[]
    for a,P in M['el']:
        o,x,r=int(a[8])-1,int(a[9])-1,int(a[10])-1; L,R=axes(X[o],X[x],X[r]); T=np.kron(np.eye(4),R); k=ke(a[1],P,L)
        d=[6*o+i for i in range(6)]+[6*x+i for i in range(6)]; K[np.ix_(d,d)]+=T.T@k@T; EL.append((d,T,k))
    return n,K,EL
def solve(M):
    n,K,EL=assemble(M); f=np.zeros(6*n); u=np.zeros(6*n); fix=np.zeros(6*n,bool)
    for r in M['loads']: f[6*(int(r[0])-1):6*int(r[0])]+=r[1:7]
    for r in M['bounds']:
        for i in range(6):
            if r[1+i]!=0: j=6*(int(r[0])-1)+i; fix[j]=True; u[j]=0 if abs(r[1+i])<1e-80 else r[1+i]
    a=~fix; b=f[a]-K[np.ix_(a,fix)]@u[fix]; A=K[np.ix_(a,a)]
    if np.any(np.diag(A)==0): print('  note: a joint can turn freely, so its rotation is any value; 0 used here')
    s=np.sqrt(np.where(np.diag(A)>0,np.diag(A),1)); u[a]=np.linalg.lstsq(A/np.outer(s,s),b/s,rcond=1e-10)[0]/s; return n,u,K@u-f,EL   # rcond not smaller: joints that turn freely leave noise of 1e-12
def masses(M,keep=None):
    n=M['size'][0]; Q=np.zeros((6*n,6*n)); I=M['inertia']; dof=[]
    for r,g in zip(M['loads'],I):
        i=int(r[0])-1; c=[bool(q) for q in r[1:7]]; dof+=[6*i+k for k in range(6) if c[k]]
        x,y,z=np.array(g[5:8])-np.array(M['nodes'][i][:3]); m=g[1]; J=np.diag(g[2:5]); E=np.array([[0,z,-y],[-z,0,x],[y,-x,0]])  # velocity of the centre = v + E w
        B=np.hstack([np.eye(3),E]); A=m*B.T@B; A[3:,3:]+=J
        for k in range(6):
            if not c[k]: A[k,:]=0; A[:,k]=0
        Q[6*i:6*i+6,6*i:6*i+6]+=A
    return Q,dof
def modes(M,free=False):
    n,K,EL=assemble(M); fix=np.zeros(6*n,bool)
    if free:    # nothing held: condense to the ticked directions, leave out the modes at zero
        Q,d=masses(M); o=[i for i in range(6*n) if i not in set(d)]; s=np.sqrt(np.diag(K)); A=K/np.outer(s,s); d=np.array(d)
        C=A[np.ix_(d,d)]-A[np.ix_(d,o)]@np.linalg.pinv(A[np.ix_(o,o)],rcond=1e-10)@A[np.ix_(o,d)]; C=C*np.outer(s[d],s[d]); m=Q[np.ix_(d,d)]
        g=(2*np.pi*FREF)**2; W,V=np.linalg.eig(np.linalg.solve(C+g*m,m)); k=(abs(W)>1e-14*abs(W).max()); W=W.real[k]; V=V.real[:,k]; l=1/W-g; o=np.argsort(l); l=l[o]; V=V[:,o]; k=l>1e-5*g
        return np.sqrt(l[k])/2/np.pi,V[:,k],list(d),list(d)
    for r in M['bounds']:
        for i in range(6): fix[6*(int(r[0])-1)+i]|=r[1+i]!=0
    Q,dof=masses(M); d=[q for q in dof if not fix[q]]; a=np.where(~fix)[0]; A=K[np.ix_(a,a)]
    s=np.sqrt(np.where(np.diag(A)>0,np.diag(A),1)); S=np.linalg.pinv(A/np.outer(s,s),rcond=1e-10)/np.outer(s,s)
    ix=[list(a).index(q) for q in d]; W,V=np.linalg.eig(S[np.ix_(ix,ix)]@Q[np.ix_(d,d)]); W=W.real; o=np.argsort(-W); W=W[o]; V=V.real[:,o]
    f=[1/np.sqrt(w)/2/np.pi if w>1e-300 else float('inf') for w in W]; return f,V,d,dof
if __name__=='__main__':
    np.set_printoptions(precision=5,suppress=False,linewidth=170)
    v='-v' in sys.argv
    for p in sys.argv[1:]:
        if p[0]=='-': continue
        M=read(p)
        if M['op']!=1: 
            q=p[:-4]+'.DTA'; R=[[float(z) for z in l.split(',')] for l in open(q).read().split('\n') if l.strip()] if os.path.exists(q) else None
            fl=bool(R and len(R[1])>3 and R[1][3]) or '-free' in sys.argv; FREF=R[2][0] if R else 1.0; f,V,d,dof=modes(M,fl); print('floating freely' if fl else 'with its supports')
            print(os.path.basename(p),'is a vibration model,',len(dof),'directions ticked,',len(d),'of them free')
            for i in range(min(int(R[1][0]) if R else 6,8)):
                c=np.array([R[2+i][1+dof.index(z)] for z in d]) if R else None
                m=0 if c is None else abs(np.dot(c,V[:,i]))/np.linalg.norm(c)/np.linalg.norm(V[:,i])
                print('  mode %2d  mine %.6g'%(i+1,f[i])+('  CADRE %.7g  same shape %.4f'%(R[2+i][0],m) if R else ''))
            continue
        n,u,R,EL=solve(M); d=p[:-4]+'.DTA'
        D=[float(q) for l in open(d).read().split('\n')[1:] for q in l.split(',') if q.strip()]
        D=np.array(D[:6*n]); print('%-14s nodes %3d  biggest %.6g  worst difference %.2g = %.1g of the biggest'%(os.path.basename(p),n,abs(u).max(),abs(u-D).max(),abs(u-D).max()/abs(u).max()))
        if v:
            for i in range(n): print('  ',M['nodes'][i][3],'CADRE',D[6*i:6*i+6]); print('        mine',u[6*i:6*i+6])
