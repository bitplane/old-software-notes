import math
L=open(__file__.rsplit('/',1)[0]+'/upright.facet').read().split('\n')
F=[]
for l in L[4:]:
    t=l.split()
    if len(t)>=4:
        v=list(map(float,t[1:])); F.append([tuple(v[i:i+3]) for i in range(0,len(v),3)])
def proj(p, E=(45,45,115), f=683.2):
    d=math.sqrt(sum(e*e for e in E)); n=[-e/d for e in E]
    r=(-1/2**.5, 1/2**.5, 0)
    u=(n[1]*r[2]-n[2]*r[1], n[2]*r[0]-n[0]*r[2], n[0]*r[1]-n[1]*r[0])
    if u[2]<0: u=tuple(-q for q in u)
    depth=d+sum(p[i]*n[i] for i in range(3))
    return (round(510+f*sum(p[i]*r[i] for i in range(3))/depth), round(383-f*sum(p[i]*u[i] for i in range(3))/depth))
def cen(n): f=F[n-1]; return tuple(sum(p[i] for p in f)/len(f) for i in range(3))
