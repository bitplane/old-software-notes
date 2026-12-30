import math,itertools,sys
G=int(sys.argv[1])
# target half outline (x along body from tail, y half width)
T=[(0,0),(2,40),(12,88),(40,133),(75,156),(110,163),(150,155),(195,130),(230,110),(262,102),(295,105),(330,119),(360,125),(390,120),(417,100),(433,68),(440,30)]
def cr(p0,p1,p2,p3,t):
    return tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3))
E=[(2,-40)]+T+[(445,0)]; C=[]
for i in range(1,len(E)-2):
    for k in range(20): C.append(cr(E[i-1],E[i],E[i+1],E[i+2],k/20))
C.append(T[-1])
cand={}
for x in range(0,445,G):
    for y in range(0,175,G):
        d,i=min((math.dist((x,y),c),i) for i,c in enumerate(C))
        if d<4.2 : cand[(x,y)]=i
P=sorted(cand,key=cand.get)
def circ(a,b,c):
    d=2*(a[0]*(b[1]-c[1])+b[0]*(c[1]-a[1])+c[0]*(a[1]-b[1]))
    if abs(d)<1e-6: return None
    s=[p[0]**2+p[1]**2 for p in(a,b,c)]
    ux=(s[0]*(b[1]-c[1])+s[1]*(c[1]-a[1])+s[2]*(a[1]-b[1]))/d
    uy=(s[0]*(c[0]-b[0])+s[1]*(a[0]-c[0])+s[2]*(b[0]-a[0]))/d
    return ux,uy,math.hypot(a[0]-ux,a[1]-uy),(-1 if d<0 else 1)
arcs={}
for a,b,c in itertools.combinations(P,3):
    if math.dist(a,c)<55 : continue
    q=circ(a,b,c)
    if not q: continue
    ux,uy,r,s=q
    if r<60 or r>900: continue
    a0=math.atan2(a[1]-uy,a[0]-ux);a1=math.atan2(c[1]-uy,c[0]-ux); sw=(s*(a1-a0))%(2*math.pi)
    if sw>2.4: continue
    dev=0
    lo,hi=cand[a],cand[c]
    for k in range(1,8):
        t=a0+s*sw*k/8;p=(ux+r*math.cos(t),uy+r*math.sin(t))
        dev=max(dev,min(math.dist(p,C[i]) for i in range(max(0,lo-6),min(len(C),hi+7),2)))
    if dev>7: continue
    ta=math.degrees(a0)+s*90; tc=math.degrees(a1)+s*90
    arcs.setdefault(a,[]).append((c,b,ta%360,tc%360,dev,r))
print(len(P),sum(map(len,arcs.values())))
ang=lambda a,b:abs((a-b+180)%360-180)
best=[]
beam=[(0,(0,0),90.0,[])]
res=[]
for n in range(5):
    new=[]
    for cost,p,t,path in beam:
        for c,b,ta,tc,dev,r in arcs.get(p,[]):
            k=ang(ta,t)
            if k>5: continue
            new.append((cost+k*k+dev*.15,c,tc,path+[(p,b,c,round(r),round(k,1))]))
    new.sort(key=lambda z:z[0])
    for z in new:
        if z[1]==(440,30): res.append((n+1,z))
    # keep per endpoint
    cnt={};beam=[]
    for z in new:
        if cnt.get(z[1],0)<25: cnt[z[1]]=cnt.get(z[1],0)+1;beam.append(z)
for n in (4,5):
    for z in [z for m,z in res if m==n][:4]: print(n,round(z[0],1),z[3])
