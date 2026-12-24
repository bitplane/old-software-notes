"""check.py FILE... - reads Hullform hulls (.HUD) and works out the volume below height 0, to compare with what the program says"""
import sys
def load(f):
    w=open(f,encoding='latin1').read().replace('\x1a','').split(); n=int(w[4]); k=1+4*n; b=w[6:]
    S=[[float(x) for x in b[i:i+k]] for i in range(0,len(b)-k+1,k)]
    return w[:6],n,[(s[0],[tuple(s[1+4*j:5+4*j]) for j in range(n)]) for s in S],len(b)%k
def curve(L,m=24):
    P=[L[0][:2]]; d=(0,1)
    for a,b in zip(L,L[1:]):
        zc=b[1]+b[3]*(a[1]-b[1]); yc=a[0]+(d[0]/d[1]*(zc-a[1]) if abs(d[1])>1e-9 else 0)+b[2]
        P+=[((1-t)**2*a[0]+2*t*(1-t)*yc+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*zc+t*t*b[1]) for t in (i/m for i in range(1,m+1))]
        e=(b[0]-yc,b[1]-zc)
        if abs(e[0])+abs(e[1])>1e-9: d=e
    return P
def wet(P,g=lambda y,z:y):
    """the integral of g(y,z) over the height, below 0"""
    a=0
    for (y0,z0),(y1,z1) in zip(P,P[1:]):
        if z0<=0 and z1<=0: continue
        if z0<0: y0,z0=y0+(y1-y0)*(0-z0)/(z1-z0),0
        if z1<0: y1,z1=y0+(y1-y0)*(0-z0)/(z1-z0),0
        a+=(g(y0,z0)+g(y1,z1))/2*(z1-z0)
    return a
def at(P,z):
    for (y0,z0),(y1,z1) in zip(P,P[1:]):
        if min(z0,z1)<=z<=max(z0,z1) and z0!=z1: return y0+(y1-y0)*(z-z0)/(z1-z0)
    return P[-1][0] if z>P[-1][1] else P[0][0]
def volume(S):
    C=[(x,curve(L)) for x,L in S]; A=[2*wet(P) for x,P in C]
    V=sum((A[i]+A[i+1])/2*(C[i+1][0]-C[i][0]) for i in range(1,len(C)-1))
    stem=C[0][1]; V+=wet(C[1][1],lambda y,z:y*(C[1][0]-C[0][0]+at(stem,z)))      # from the stem, a side view, straight back to the second section
    wrong=sum((A[i]+A[i+1])/2*(C[i+1][0]-C[i][0]) for i in range(len(C)-1))
    return V,wrong
if __name__=='__main__':
    for f in sys.argv[1:]:
        h,n,S,rest=load(f); V,w=volume(S); print(f'{f.split("/")[-1]:14} head {" ".join(h):45} sections {len(S):2} left over {rest}  volume {V:.4f} as a section {w:.4f}')
