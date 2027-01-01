#!/usr/bin/python3 -I
# check.py FINE - compare what the reader finds in every drawing with the numbers that were typed (or follow from them by geometry)
import sys,os,glob,math as m
h=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[h,os.path.dirname(h)]; import isoptikon as I
F=sys.argv[1]; D={os.path.basename(f)[:-4]:I.read(open(f,'rb').read()) for f in glob.glob(F+'/*.iso')}
bad=[];done=set()
def near(a,b,t=0.025):
    if isinstance(a,(list,tuple)): return len(a)==len(b) and all(near(i,j,t) for i,j in zip(a,b))
    return a==b if isinstance(a,str) else abs(a-b)<=t
def E(n,i,t=0.025,**kw):
    done.add(n)
    o=D[n][i]
    for k,v in kw.items():
        got=o['class'] if k=='cls' else o[k]
        if not near(got,v,t): bad.append('%s object %d %s: %s, expected %s'%(n,i,k,got,v))
def count(n,c):
    done.add(n)
    if len(D[n])-1!=c: bad.append('%s: %d objects, expected %d'%(n,len(D[n])-1,c))
S=[(-4,-1),(4,2)]
for n,kw in dict(seg={},**{'seg-active':dict(active=1),'seg-red':dict(colour='#ff0000'),'seg-w1':dict(width=1),'seg-w1-dotted':dict(width=1,dash=2),'seg-w6':dict(width=6)}).items():
    base=dict(cls='CSegmentObj',points=S,colour='#000080',width=2,dash=0,active=0,frame=1); base.update(kw); E(n,1,**base); count(n,1)
E('seg-reversed',1,points=S[::-1]); E('seg-moved',1,points=[(-3,0),(5,3)]); E('seg-deleted',1,points=[(-4,-3),(4,-3)]); count('seg-deleted',1)
E('line',1,cls='CLine',points=[(7.6,3.35),(-7.6,-2.35)])
R=[(-3,-2),(-3,2),(3,2),(3,-2)]
E('rect',1,points=R,fill=0,frame=1,kind='upright rectangle'); E('rect-fill',1,points=R,fill=1,frame=1,fillcolour='#ffff00'); E('rect-noframe',1,points=R,fill=1,frame=0,fillcolour='#ffff00')
E('triangle',1,cls='CTriangle',points=[(-3,-2),(3,-2),(0,3)])
E('parallelogram',1,points=[(-4,-2),(1,-2),(3,2),(-2,2)],kind='parallelogram')
s=m.hypot(2,4); E('rhombus',1,points=[(-4,-2),(-4+s,-2),(-2+s,2),(-2,2)],kind='rhombus')
E('trapezium',1,points=[(-4,-2),(3,-2),(1,2),(-2,2)],kind='trapezium')
E('angle',1,cls='CAngle',points=[(3,-2),(-3,-2),(0,3)])
h=m.pi/2; r8=m.sqrt(8)
E('arc-ccw',1,radius=3,sweep=h,points=[(0,0),(3,0),(0,3),(3/m.sqrt(2),)*2]); E('arc-cw',1,radius=3,sweep=-h,points=[(0,0),(3,0),(0,-3),(3/m.sqrt(2),-3/m.sqrt(2))])
E('arc-across0',1,radius=r8,sweep=h,points=[(0,0),(2,-2),(2,2),(r8,0)]); E('arc-half',1,radius=3,sweep=m.pi,points=[(0,0),(3,0),(-3,0),(0,3)])
def poly(k,r): return [(r*m.cos(2*m.pi*i/k),r*m.sin(2*m.pi*i/k)) for i in range(k)]
for n,k,r in (('polygon3',3,3),('polygon12',12,3),('polygon-many',100,4)): E(n,1,cls='CPolyObj',points=poly(k,r),centre=(0,0))
E('point',1,cls='CPointObj',points=[(2,1),(2.08,1)],mark=2)
for n,c,r in (('circle',(0,0),2),('circle-negative',(-5,-3),2),('circle-small',(1,1),.4),('circle-zero',(1,1),0),('axes-red',(0,0),2)):
    E(n,1,cls='CCircleObj',points=[c,(c[0]+r,c[1])],radius=r); count(n,1)
E('axes-red',0,colour='#ff0000')
T=dict(cls='CTextObj',text='Oak lid 12',size=12,align=0,bold=0,italic=0,underline=0,strike=0,colour='#000000',font='Courier New')
for n,kw in {'text':{},'text-bold':dict(bold=1),'text-italic':dict(italic=1),'text-underline':dict(underline=1),'text-strike':dict(strike=1),'text-centre':dict(align=1),
   'text-right':dict(align=2),'text-size20':dict(size=20),'text-red':dict(colour='#ff0000'),'text-font':dict(font='Tahoma'),'text-accents':dict(text='Café Müller, 25° ± ½, ærø'),
   'text-lines':dict(text='Oak lid\r\nturn it once\r\noil it twice'),'text-empty':dict(text='<Enter text here.>'),'text-cleared':dict(text=''),
   'text-long':dict(text=' '.join(['The lid of the churn is an oak disc of nine inches and a half.']*5))}.items():
    k=dict(T); k.update(kw); E(n,1,**k); count(n,1)
    E(n,1,box=(-6,4,6,-3) if n=='text-long' else (-6,3,1,0) if n=='text-lines' else (-6,3,1,1))
def sheet(n,origin=(380,500),unit=(50,50),size=(760,1000),marks=(2,2),c=(0,0),r=2):
    E(n,0,origin=origin,unit=unit,size=size,marks=marks,show=2); E(n,1,t=0.0005 if r<1 else 0.025,points=[c,(c[0]+r,c[1])],radius=r)
sheet('circle'); sheet('sheet-units-10',unit=(10,10),r=10); sheet('sheet-units-10000',unit=(10000,10000),r=.01)
sheet('sheet-origin',origin=(280,400),c=(2,-2)); sheet('sheet-size',origin=(450,300),size=(900,600)); sheet('sheet-marks',marks=(1,5))
# constructions
def seg(n,i,a,b): E(n,i,cls='CSegmentObj',points=[a,b])
def foot(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy); return (a[0]+t*dx,a[1]+t*dy)
seg('seg-perpendicular',2,foot((1,3),(-5,-3),(5,-1)),(1,3)); seg('seg-parallel',2,(-2,1),(3,2))
E('seg-midline',2,cls='CLine',points=[(-2.5,10),(2.5,-10)])
for k in range(1,5): E('divide-segment',1+k,cls='CPointObj',points=[(-5+2*k,0),(-5+2*k+.08,0)])
count('divide-segment',5); count('divide-circle',7)
got=sorted(tuple(round(v,2) for v in o['points'][0]) for o in D['divide-circle'][2:])
if not near(got,sorted(tuple(round(v,2) for v in p) for p in [(3*m.cos(h+i*m.pi/3),3*m.sin(h+i*m.pi/3)) for i in range(6)])): bad.append('divide-circle points %s'%got)
A,B,C=(-4,-3),(4,-3),(-1,3)
mid=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2)
L=lambda p,q:m.dist(p,q)
a,b,c=L(B,C),L(C,A),L(A,B); area=abs((B[0]-A[0])*(C[1]-A[1]))/2; per=a+b+c
seg('tri-medians',2,A,mid(B,C)); seg('tri-medians',3,B,mid(C,A)); seg('tri-medians',4,C,mid(A,B))
seg('tri-heights',2,A,foot(A,B,C)); seg('tri-heights',3,B,foot(B,C,A)); seg('tri-heights',4,C,foot(C,A,B))
div=lambda p,q,u,v:((p[0]*v+q[0]*u)/(u+v),(p[1]*v+q[1]*u)/(u+v))
seg('tri-bisectors',2,A,div(B,C,c,b)); seg('tri-bisectors',3,B,div(C,A,a,c)); seg('tri-bisectors',4,C,div(A,B,b,a))
inc=((a*A[0]+b*B[0]+c*C[0])/per,(a*A[1]+b*B[1]+c*C[1])/per)
count('tri-incircle',5); E('tri-incircle',5,radius=2*area/per,points=[inc,(inc[0]+2*area/per,inc[1])])
rr=sorted(o['radius'] for o in D['tri-incircle'][2:]); ex=sorted([2*area/per]+[2*area/(per-2*x) for x in (a,b,c)])
if not near(rr,ex): bad.append('tri-incircle radii %s %s'%(rr,ex))
O=(0,-1.25); Rr=L(O,A); H=(A[0]+B[0]+C[0]-2*O[0],A[1]+B[1]+C[1]-2*O[1]); N=mid(O,H)
E('tri-circumcircle',2,points=[O,(O[0]+Rr,O[1])],radius=Rr); E('tri-euler-circle',2,points=[N,(N[0]+Rr/2,N[1])],radius=Rr/2)
y=lambda x:O[1]+(H[1]-O[1])*(x-O[0])/(H[0]-O[0]); E('tri-euler-line',2,cls='CLine',points=[(7.6,y(7.6)),(-7.6,y(-7.6))])
V=(-3,-2); a0=m.atan2(5,4)
for i,o in enumerate(D['angle-divided'][2:],1):
    p,q=o['points']; done.add('angle-divided')
    if not(near(p,V) and near(m.atan2(q[1]-V[1],q[0]-V[0]),a0*i/3,0.01)): bad.append('angle-divided segment %d %s'%(i,o['points']))
count('angle-divided',3); E('angle-viewing',1,cls='CAngle',points=[(-2,-1),(0,2.4),(2,-1)])
count('intersection',4)
k=3/10; q=(-1--5*k,0)
P=[]; b0=-1+5*k; A2,B2,C2=1+k*k,2*k*b0,b0*b0-9
for sg in (-1,1):
    x=(-B2+sg*m.sqrt(B2*B2-4*A2*C2))/(2*A2); P.append((x,k*x+b0))
got=sorted(o['points'][0] for o in D['intersection'][3:])
if not near(got,P): bad.append('intersection %s %s'%(got,P))
count('tangents-point',3)
for o in D['tangents-point'][2:]:
    p,q=o['points']; ends=[p,q]; t=p if not near(p,(3,2)) else q
    if not any(near(e,(3,2)) for e in ends) or abs(L(t,(-2,0))-2)>.02 or abs((t[0]+2)*(3-t[0])+t[1]*(2-t[1]))>.05: bad.append('tangents-point %s'%ends)
rh=m.hypot(3.3,1)
E('hyperbolic-line',1,cls='CArcObj',radius=rh,sweep=m.pi); E('hyperbolic-segment',1,cls='CArcObj',radius=rh,sweep=m.atan2(3,1.7)-m.atan2(1,-3.3))
def lines(p,q,r):   # angle of the lines pq, pr, 0..pi
    return (m.atan2(r[1]-p[1],r[0]-p[0])-m.atan2(q[1]-p[1],q[0]-p[0]))%m.pi
for n,s1,s2 in (('isoptic-cubic',((-3,2),(-1,2.5)),((1,-1),(1.5,1))),('isoptic-parallel',((-2,1),(-1,2)),((1,.5),(2,1.5))),('isoptic-conic',((-2,0),(-1,0)),((1,2),(2,2))),
                 ('isoptic-singular',((-2,2),(-1,0)),((-1,0),(2,1))),('isoptic-axes',((-2,1),(-1,2)),((1,.5),(2,1.5)))):
    done.add(n); o=[x for x in D[n][1:] if 'pieces' in x][0]; worst=0; N_=0
    for piece in o['pieces']:
        for p in piece:
            if min(L(p,e) for e in s1+s2)<.05: continue
            u,v=lines(p,*s1),lines(p,*s2); d=min((u-v)%m.pi,(v-u)%m.pi,(u+v)%m.pi,(-u-v)%m.pi); worst=max(worst,d); N_+=1
    print('%s: %s, %d points, angles equal or supplementary to %.2g rad'%(n,o['class'],N_,worst))
    if worst>1e-4: bad.append(n+' points off the curve')
E('tri-base',1,points=[(1,0),(4,0),(2,2)]); Q=[(1,0),(4,0),(2,2)]
co,si=m.cos(m.pi/6),m.sin(m.pi/6)
for n,f in (('tri-rotated',lambda x,y:(co*x-si*y,si*x+co*y)),('tri-homothety',lambda x,y:(1.5*x,1.5*y)),('tri-duplicate',lambda x,y:(x+.5,y-.3)),('tri-pasted',lambda x,y:(x,y))):
    E(n,1,points=Q); E(n,2,points=[f(*p) for p in Q]); count(n,2)
E('tri-mirrored',3,points=[(-x,y) for x,y in Q]); seg('tri-mirrored',2,(0,-4),(0,4))
d2=20; kk=9/(d2-1); E('circle-inverted',3,radius=kk,points=[(4*kk,2*kk),(5*kk,2*kk)],t=.01)
E('order-drawn',1,colour='#ff0000'); E('order-drawn',2,colour='#0000ff'); E('order-front',1,colour='#0000ff'); E('order-front',2,colour='#ff0000')
count('points-many',301)
pts=[o['points'][0] for o in D['points-many'][1:] if o['class']=='CPointObj']
on=sum(near(p,(-6+12*i/150,4),.02) for i,p in zip(range(1,150),pts[:149])); oc=sum(abs(L(p,(0,-1.5))-4)<.02 for p in pts[149:])
if (on,oc)!=(149,150): bad.append('points-many %d %d'%(on,oc))
count('mixed',8)
for i,(cl,k) in enumerate((('CCircleObj',dict(radius=1.5)),('CRectObj',dict(points=[(1,1),(1,3),(5,3),(5,1)])),('CTriangle',dict(fill=1,fillcolour='#ffff00')),('CSegmentObj',dict(points=[(-7,4),(7,4)],colour='#ff0000',dash=1,width=1)),
        ('CArcObj',dict(radius=2,sweep=h)),('CPointObj',{}),('CPolyObj',{}),('CTextObj',dict(text='Everything'))),1): E('mixed',i,cls=cl,**k)
print(len(D),'drawings read,',len(done),'compared')
for n in sorted(set(D)-done): print('not compared:',n)
print('\n'.join(bad) or 'no differences')
