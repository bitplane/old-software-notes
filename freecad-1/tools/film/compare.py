#!/usr/bin/env python3
"""compare.py - the door's lower edge as the program saved it, against the circles of door.py, at every saved time. Also the least room to the car, header and ceiling."""
import sys,os,math; sys.path.insert(0,os.path.expanduser('~/tmp/freecad-1-learn'))
import freecad1 as f, door
A,B,D=(.025,.45),(.025,1.85),(.85,1.10); CAR=(-5.5,-1.30,.3,.9); CAB=(-4.9,-2.5,.9,1.45)
def gap(p,q,r):   # least distance from the line p-q to a box, by small steps
    m=9
    for i in range(201):
        x,y=p[0]+(q[0]-p[0])*i/200,p[1]+(q[1]-p[1])*i/200; m=min(m,math.hypot(max(r[0]-x,0,x-r[1]),max(r[2]-y,0,y-r[3])))
    return m
for name,cy in(('GARAGE1',1.70),('GARAGE2',1.25)):
    b=f.read((sys.argv[1] if len(sys.argv)>1 else '.')+'/%s.asm'%name); r=b.root; C=(.025,cy)
    part=[p for p in f.items(r['anyParts']) if f.name(p).endswith('Part1')][0]; S=f.series(part); T=f.times(r)
    own=door.solve(A,B,C,D,step=.02,stop=-3); arm=lambda k:(270-math.degrees(math.atan2(door.pt(k,A)[1]-C[1],door.pt(k,A)[0]-C[0])))%360
    armo=[(arm(k),k) for k in own]; worst=0; P=[]
    if armo[0][0]>300: armo[0]=(0,own[0])
    for t,s in zip(T,S):
        o=f.simple(s['rOfO']); m=f.simple(s['aAOf']); q=math.degrees(math.atan2(m[0][1],m[0][0])); P.append((t,o[0],o[1],q)); w=30*t
        i=next((i for i in range(1,len(armo)) if armo[i][0]>=w),None)
        if i is None: continue
        (a0,k0),(a1,k1)=armo[i-1],armo[i]; u=(w-a0)/(a1-a0); worst=max(worst,math.hypot(k0[1]+(k1[1]-k0[1])*u-o[0],k0[2]+(k1[2]-k0[2])*u-o[1]))
    m=min(P,key=lambda p:p[1]); mo=min(own,key=lambda k:k[1])
    print(name,len(P),'pictures; program: farthest out x %.4f y %.4f at %.2f s, picture %d, door leans %.2f'%(m[1],m[2],m[0],P.index(m)+1,m[3]),'| own sums x %.4f y %.4f'%(mo[1],mo[2]),'| worst difference at any picture %.2e m'%worst)
    print('  start x %.4f y %.4f lean %.3f; end x %.4f y %.4f lean %.3f, underside %.3f'%(*P[0][1:],*P[-1][1:],P[-1][2]-.05))
    g=[]; 
    for t,x,y,q in P:
        k=(q,x,y); cs=[door.pt(k,c) for c in((0,0),(0,2.13),(.05,2.13),(.05,0))]
        g.append((min(gap(cs[i],cs[(i+1)%4],CAR) for i in range(4)),t,x,y,min(gap(cs[i],cs[(i+1)%4],(0,.05,2.18,2.44)) for i in range(4)),max(c[1] for c in cs),min(gap(cs[i],cs[(i+1)%4],CAB) for i in range(4))))
    a=min(g); print('  least room to the car %.4f at %.2f s (edge at %.3f, %.3f); header %.3f; highest point %.3f; cab %.3f'%(a[0],a[1],a[2],a[3],min(x[4] for x in g),max(x[5] for x in g),min(x[6] for x in g)))
    i=[p for p in P if p[1]<=-1.30]; 
    if i: print('  first picture past -1.30: %.2f s, picture %d, x %.3f y %.3f; one before x %.3f y %.3f'%(i[0][0],P.index(i[0])+1,i[0][1],i[0][2],*P[P.index(i[0])-1][1:3]))
P=[]
for name in('GARAGEG','GARAGE1'):   # the first half second with gravity against the same without
    b=f.read((sys.argv[1] if len(sys.argv)>1 else '.')+'/%s.asm'%name); part=[p for p in f.items(b.root['anyParts']) if f.name(p).endswith('Part1')][0]; car=[p for p in f.items(b.root['anyParts']) if f.name(p).endswith('Part7')][0]
    P.append([f.simple(s['rOfO']) for s in f.series(part)]); print(name,len(P[-1]),'pictures, the car ends at y %.3f'%f.simple(f.series(car)[-1]['rOfO'])[1])
print('the door with and without gravity: worst difference %.1e m in %d pictures'%(max(math.dist(a,c) for a,c in zip(*P)),min(map(len,P))))
