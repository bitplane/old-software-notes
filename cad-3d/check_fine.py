"""python3 -B check_fine.py FINE_FOLDER - reads every drawing of the fine set and compares it with the numbers that were typed"""
import sys,os,math
from itertools import product
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from c3d import read,volume,open_edges
from ani import read as ani
F=sys.argv[1]; bad=[]; done=set()
def load(n):
    done.add(n+'.3d'); return read(open(f'{F}/{n}.3d','rb').read())
def ok(n,what,c):
    if not c: bad.append(f'{n}: {what}')
def box(x0,x1,y0,y1,z0=-6,z1=6): return list(product((x0,x1),(y0,y1),(z0,z1)))
def near(a,b,t=.02): return len(a)==len(b) and all(any(max(abs(i-j) for i,j in zip(p,q))<=t for q in b) for p in a)
LIGHTS=[1,0,0, 7,4,3, 0,2,1, 1,2,0, 2,1,0]
def obj(n,k,name,np_,nf,col=7,pts=None,vol=None,tol=.02,count=1,lights=LIGHTS):
    h,o,rest=load(n); ok(n,f'{len(o)} objects',len(o)==count); ok(n,f'lights {h}',h==lights); ok(n,'bytes after the end',not rest)
    nm,p,f,_=o[k]; nm=nm.split(b'\0')[0].decode()
    ok(n,f'name {nm}',nm==name); ok(n,f'{len(p)} points {len(f)} triangles',(len(p),len(f))==(np_,nf))
    ok(n,f'colour {sorted({t[4] for t in f})}',{t[4] for t in f}=={col} if isinstance(col,int) else {t[4] for t in f}==col)
    if pts: ok(n,f'points {p[:8]}',near(p,pts,tol))
    if vol is not None: ok(n,f'volume {volume(p,f)} not {vol}',abs(volume(p,f)-vol)<=max(.01,vol*.001))
    return p,f
B=box(-8,8,-4,4); c,s=math.cos(math.radians(30)),math.sin(math.radians(30))
def turn(i,j,sign=1):
    out=[]
    for p in B:
        q=list(p); q[i]=p[i]*c+p[j]*s*sign; q[j]=-p[i]*s*sign+p[j]*c; out.append(q)
    return out
def moved(k=1,d=(0,0,0)): return [[v*k+w for v,w in zip(p,d)] for p in B]
for n,pts in (('box',B),('box-view-changed',B),('box-turn-top30',turn(0,1)),('box-turn-top-minus30',turn(0,1,-1)),('box-turn-right30',turn(1,2)),('box-turn-front30',turn(0,2)),
 ('box-scale60',moved(.6)),('box-scale130',moved(1.3)),('box-drag-horizontal',moved(d=(100/3,0,0))),('box-drag-vertical',moved(d=(0,20,0))),('box-drag-omni',moved(d=(100/3,20,0)))):
    obj(n,0,'BOX',8,12,pts=pts)
obj('box-shade4',0,'BOX',8,12,col=4,pts=B); obj('box-colour2',0,'BOX',8,12,col=14,pts=B)
obj('box-light-a0',0,'BOX',8,12,pts=B,lights=LIGHTS[:3]+[0]+LIGHTS[4:]); obj('box-lights-off',0,'BOX',8,12,pts=B,lights=[0]+LIGHTS[1:])
obj('box-10segments',0,'SEG10',44,84,vol=1536); obj('box-50segments',0,'EXTMAX',204,404,vol=1536)
def prism(q): return [(x,y,z) for x,y in q for z in (-6,6)]
def area(q): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1])))/2
for n,nm,q in (('prism','PRISM',[(-8,-4),(0,8),(8,-4)]),('offgrid','OFFGRID',[(-7.3,-3.8),(1.3,8.8),(9.1,-5.2)]),('tiny','TINY',[(0,-.1),(0,.2),(.3,-.1)])):
    obj(n,0,nm,6,8,pts=prism(q),vol=area(q)*12)
star=[]
for i in range(50):
    r=14.4 if i%2==0 else 10.4; a=math.pi/2-2*math.pi*i/50
    star.append((round(r*math.cos(a)/0.8)*0.8, round(r*math.sin(a)/0.8)*0.8))
obj('extrude-50points',0,'STAR50',100,196,pts=prism(star),vol=area(star)*12)
def spun(n,nm,profile,seg):
    axis=sum(r==0 for r,z in profile); np_=(len(profile)-axis)*seg+axis
    nf=2*seg*((len(profile)-axis) if not axis else len(profile)-axis)
    p,f=obj(n,0,nm,np_,nf)
    for r,z in profile:
        ring=[q for q in p if abs(q[2]-z)<.02 and abs(math.hypot(q[0],q[1])-r)<.02]; ok(n,f'ring {r},{z}: {len(ring)}',len(ring)==(seg if r else 1))
spun('spin-cone','CONE',[(0,8),(6.4,-4),(0,-4)],12)
for n,nm,seg in (('spin-3segments','SPIN3',3),('spin-32segments','SPIN32',32)): spun(n,nm,[(4,4),(8,4),(8,-4),(4,-4)],seg)
spun('spin-48segments','SPINMAX',[(4,0),(8,4),(8,-4)],48)
for n,nm,np_,nf in (('sphere1','SPHERE1',26,48),('sphere2','SPHERE2',114,224),('sphere3','SPHERE3',482,960)):
    p,_=obj(n,0,nm,np_,nf); ok(n,'radius',all(abs(math.dist(q,(0,0,0))-9)<.11 for q in p))
obj('torus',0,'TORUS',512,1024); obj('cube',0,'CUBE',8,12,pts=box(-6,6,-6,6),vol=1728); obj('wedge',0,'WEDGE',6,8,vol=576)
O=box(8,16,8,12)
for n,pts in (('off',O),('off-turn-universe',box(8,12,-16,-8)),('off-turn-group',box(10,14,6,14)),('off-scale-universe',box(4.8,9.6,4.8,7.2,-3.6,3.6)),('off-scale-group',box(9.6,14.4,8.8,11.2,-3.6,3.6)),('off-home',box(-4,4,-2,2))):
    obj(n,0,'OFF',8,12,pts=pts)
A=box(-16,-8,-4,4); Bb=box(8,16,-4,4)
for n in ('two-boxes','merge'): obj(n,0,'AAA',8,12,pts=A,count=2); obj(n,1,'BBB',8,12,col=14,pts=Bb,count=2)
for n in ('two-boxes-deleted','two-boxes-save-group','box-a'): obj(n,0,'AAA',8,12,pts=A)
obj('box-b',0,'BBB',8,12,col=14,pts=Bb)
obj('merge-same-name',0,'AAA',8,12,pts=A,count=2); obj('merge-same-name',1,'COPY',8,12,pts=A,count=2)
BIG=box(-12,12,-12,12); 
def pin(z0,z1): return [(x,y,z) for x,y in ((3.2,0),(0,3.2),(-3.2,0),(0,-3.2)) for z in (z0,z1)]+[(0,0,z0),(0,0,z1)]
for n,z,col in (('hole-before',(-8,8),7),('pocket-before',(0,9.6),10)):
    obj(n,0,'BIG',8,12,pts=BIG,vol=6912,count=2); p,_=obj(n,1,'PIN',10,16,col=col,count=2)
    ok(n,'pin',all(abs(q[2]-z[0])<.01 or abs(q[2]-z[1])<.01 for q in p) and abs(max(q[0] for q in p)-3.2)<.02)
obj('hole',0,'HOLE',28,56,vol=6912-2*3.2**2*12); obj('pocket',0,'POCKET',23,42,col={7,10},vol=6912-2*3.2**2*6)
for n,way,tri in (('wire-all-lines',0,[12]),('wire-edges',0,[12]),('six-pictures',2,[6,6,4,6,6,4])):
    done.add(n+'.ani'); s_,m,_,pics=ani(open(f'{F}/{n}.ani','rb').read()); ok(n,f'screen {s_} way {m} {[len(q) for q in pics]}',(s_,m,[len(q) for q in pics])==(2,way,tri))
left={f for f in os.listdir(F) if f.endswith(('.3d','.ani'))}-done
print(len(done),'files read;','not checked: '+str(sorted(left)) if left else 'all files checked;',len(bad),'differences'); print('\n'.join(bad))
