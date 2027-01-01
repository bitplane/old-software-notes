# the drawings: name -> typed input model and the steps done in the program
import math
SPECS={}
ISO=((8,-6,5),(2,1.5,1),(2,1.5,1))
TOP=((2,1.5,10),(2,1.5,0),(2,1.5,0))
def num(v): return ('%.7f'%v).rstrip('0').rstrip('.') if v else '0'
def text(view,points,faces):
    L=[' '.join(num(c) for c in t) for t in view]
    L+=[f'{no} '+' '.join(num(c) for c in p) for no,p in points]
    L.append('9999 0 0 0')
    L+=[' '.join(str(i) for i in [o]+ring+[ring[0]]) for o,ring in faces]
    L.append('9999')
    return '\n'.join(L)+'\n'
def model(view,pts,faces,start=1,nos=None):
    """pts: list of xyz; faces: (obj,[indices from 0]) in the order to be written"""
    nos=nos or list(range(start,start+len(pts)))
    return text(view,list(zip(nos,pts)),[(o,[nos[i] for i in f]) for o,f in faces])
def add(name,m=None,**kw):
    SPECS[name]=dict(model=m,**kw)

TRI=[(0,0,0),(2,3,0),(4,0,0)]            # clockwise seen from above
add('TRI',model(TOP,TRI,[(1,[0,1,2])]))

def ngon(n,r=1.5,c=(2,1.5),z=0):      # clockwise seen from above
    return [(c[0]+r*math.cos(-2*math.pi*i/n),c[1]+r*math.sin(-2*math.pi*i/n),z) for i in range(n)]
def flat(name,pts,faces,**kw): add(name,model(TOP,pts,faces),**kw)
def sub(a,b): return [a[i]-b[i] for i in range(3)]
def cross(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def cen(ps): return [sum(p[i] for p in ps)/len(ps) for i in range(3)]
def orient(pts,faces,obj=1):          # convex solid: clockwise from outside
    m=cen(pts); out=[]
    for f in faces:
        P=[pts[i] for i in f]; n=[0,0,0]
        for a,b in zip(P,P[1:]+P[:1]): n=[n[k]+v for k,v in enumerate(cross(a,b))]
        d=sum(x*y for x,y in zip(n,sub(cen(P),m)))
        out.append((obj,f if d<0 else [f[0]]+f[1:][::-1]))
    return pts,out
def join(*solids):
    P=[]; F=[]
    for k,(p,f) in enumerate(solids):
        F+=[(k+1,[i+len(P) for i in r]) for _,r in f]; P+=p
    return P,F
QUADS=[[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
def box(x0=0,y0=0,z0=0,dx=4,dy=3,dz=2):
    p=[(x0,y0,z0),(x0+dx,y0,z0),(x0+dx,y0+dy,z0),(x0,y0+dy,z0)]
    return orient(p+[(x,y,z+dz) for x,y,z in p],QUADS)
def solid(name,s,view=ISO,**kw):
    add(name,model(view,s[0],s[1]),**kw)
    return name
H=dict(view=[('key','k:Control_L+h')],undo=[('key','k:Control_L+h')])
def hid(src,**kw): add(src[:7]+'H',per=False,src=src,load=src+'.PER',**H,**kw)
def exp(name,src,keys,undo): add(name,per=False,src=src,load=src+'.PER',view=[('key',k) for k in keys],undo=[('key',k) for k in undo])

# flat, seen from above
add('EMPTY',model(TOP,[],[]))
PTS=[(0,0,0),(4,0,0),(4,3,0),(0,3,0),(2,1.5,0)]
flat('DOTS',PTS,[])
exp('PENTAP','PENTA',['t:p'],['t:p'])
flat('PENTA',ngon(5),[(1,list(range(5)))])
flat('POLY12',ngon(12),[(1,list(range(12)))])
flat('POLY64',ngon(64),[(1,list(range(64)))])
ZZ=[(0,0,0),(1,3,0),(2,0,0),(3,3,0),(4,0,0)]
flat('ZIGZAG',ZZ,[(1,[i,i+1]) for i in range(4)])
flat('CONCAVE',[(0,0,0),(0,3,0),(1,3,0),(1,1,0),(4,1,0),(4,0,0)],[(1,list(range(6)))])
hid('CONCAVE')
flat('BOWTIE',[(0,0,0),(4,3,0),(4,0,0),(0,3,0)],[(1,[0,1,2,3])])
flat('TWICE',[(0,0,0),(4,3,0)],[(1,[0,1]),(1,[0,1])])

# solids
hid(solid('TETRA',orient([(0,0,0),(4,0,0),(2,3,0),(2,1,2.5)],[[0,1,2],[0,1,3],[1,2,3],[2,0,3]])))
hid(solid('BOX',box()))
hid(solid('PYRAMID',orient([(0,0,0),(4,0,0),(4,3,0),(0,3,0),(2,1.5,3)],[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]])))
hid(solid('PRISM',orient([(0,0,0),(0,3,0),(0,1.5,2),(4,0,0),(4,3,0),(4,1.5,2)],[[0,1,2],[3,4,5],[0,1,4,3],[1,2,5,4],[2,0,3,5]])))
OCT=[(4,1.5,1),(0,1.5,1),(2,3.5,1),(2,-.5,1),(2,1.5,3),(2,1.5,-1)]
hid(solid('OCTA',orient(OCT,[[a,b,c] for a in (0,1) for b in (2,3) for c in (4,5)])))
n=16; P=ngon(n)+ngon(n,z=2)
hid(solid('CYL16',orient(P,[list(range(n)),list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)])))
nm,nl=12,6
P=[(2,1.5,-1)]+[(2+2*math.sin(math.pi*j/nl)*math.cos(2*math.pi*i/nm),1.5+2*math.sin(math.pi*j/nl)*math.sin(2*math.pi*i/nm),1-2*math.cos(math.pi*j/nl)) for j in range(1,nl) for i in range(nm)]+[(2,1.5,3)]
r=lambda j,i:1+(j-1)*nm+i%nm
F=[[0,r(1,i),r(1,i+1)] for i in range(nm)]+[[r(j,i),r(j,i+1),r(j+1,i+1),r(j+1,i)] for j in range(1,nl-1) for i in range(nm)]+[[r(nl-1,i),r(nl-1,i+1),len(P)-1] for i in range(nm)]
hid(solid('SPHERE',orient(P,F),wait=5),wait=5)
g=(1+5**.5)/2
V=[(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]+[v for a in(-1,1) for b in(-1,1) for v in((0,a/g,b*g),(a/g,b*g,0),(a*g,0,b/g))]
F=[]
for nv in [v for a in(-1,1) for b in(-1,1) for v in((0,a*g,b),(b,0,a*g),(a*g,b,0))]:
    d=[sum(x*y for x,y in zip(v,nv)) for v in V]; ids=[i for i in range(20) if d[i]>max(d)-1e-6]
    c=cen([V[i] for i in ids]); u=sub(V[ids[0]],c); w=cross(nv,u)
    ids.sort(key=lambda i:math.atan2(sum(x*y for x,y in zip(sub(V[i],c),w))/math.dist(nv,(0,0,0)),sum(x*y for x,y in zip(sub(V[i],c),u))))
    F.append(ids)
hid(solid('DODECA',orient([(2+x*1.2,1.5+y*1.2,1+z*1.2) for x,y,z in V],F)))

# hidden-line pairs
p,f=box(); f=list(f); f[2]=(1,[f[2][1][0]]+f[2][1][1:][::-1])
solid('BOXREV',(p,f)); hid('BOXREV')
W=[(0,1.5,0),(0,1.5,2),(4,1.5,2),(4,1.5,0)]
BEHIND=((-4,9,5),(2,1.5,1),(2,1.5,1))
solid('WALL1',(W,[(1,[0,1,2,3])]),BEHIND); hid('WALL1')
solid('WALL2',(W,[(1,[0,1,2,3]),(2,[0,3,2,1])]),BEHIND); hid('WALL2')
def door(y):
    p,f=box(); d=[(1.5,y,0),(1.5,y,1.2),(2.5,y,1.2),(2.5,y,0)]
    return p+d,f+[(2,[8,9,10,11])]
solid('DOORIN',door(0)); hid('DOORIN')
solid('DOOROUT',door(-.05)); hid('DOOROUT')
O=[(0,0,0),(0,0,3),(4,0,3),(4,0,0)]; I=[(1,0,1),(1,0,2),(3,0,2),(3,0,1)]
solid('FRAME',(O+I,[(1,[0,1,5,4]),(1,[1,2,6,5]),(1,[2,3,7,6]),(1,[3,0,4,7])])+()); hid('FRAME')
solid('BEHINDB',join(box(0,0,0,2,1,2),box(1,2,0,2,1,3))); hid('BEHINDB')
solid('CROSS',join(box(0,1,0.5,4,1,1),box(1.5,0,0,1,3,2))); hid('CROSS')

# numbers
def scaled(k,off=(0,0,0)): return tuple(tuple(c*k+off[i] for i,c in enumerate(t)) for t in ISO)
solid('NEG',box(-6,-5,-4),scaled(1,(-6,-5,-4)))
solid('FRAC',orient([(0.000001,0.0000005,0),(3.141593,0.1234567,0),(1.4142136,2.7182818,0.3333333),(1.7320508,1.0000001,2.2360680)],[[0,1,2],[0,1,3],[1,2,3],[2,0,3]]))
solid('FAR',box(1000000,2000000,0),scaled(1,(1000000,2000000,0)))
solid('HUGE',box(0,0,0,40000,30000,20000),scaled(10000))
solid('TINY',box(0,0,0,.004,.003,.002),scaled(.001))
p,f=box()
add('PNOHI',model(ISO,p,f,start=32001))
add('PNOGAP',model(ISO,p,f,nos=[3000,10,200,4,5000,60,7,800]))
add('PNONEG',model(ISO,p,f,nos=list(range(-8,0))))
add('OBJSIX',model(ISO,p,[(k+1,r) for k,(_,r) in enumerate(f)]))
add('OBJODD',model(ISO,p,[(o,r) for o,(_,r) in zip([0,-5,30000,32767,40000,100000],f)]))

# transformations on a wedge
def wedge(view=ISO):
    return model(view,*orient([(0,0,0),(4,0,0),(4,1,0),(0,1,0),(0,0,2),(0,1,2)],[[0,1,2,3],[0,1,4],[3,2,5],[0,3,5,4],[1,2,5,4]]))
add('WEDGE',wedge())
def tr(name,a=None,b=None,d=None,x=None,y=None,z=None,view=ISO): add(name,wedge(view),steps=[('tr',a,b,d,x,y,z)])
tr('TRA30',a=30); tr('TRB30',b=30); tr('TRD30',d=30); tr('TRA270',a=270)
tr('TRMOVE',x=1.5,y=-2,z=.25)
tr('TRABD',30,30,30)
tr('TRALL',30,30,30,1.5,-2,.25)
tr('TRCEN',a=90,view=((8,-6,5),(2,1.5,1),(0,0,0)))

# things the program does itself
add('OFF500',wedge(),steps=[('offset','00500')])
add('OFFNEG',model(ISO,*box(),start=101),steps=[('offset','-0100')])
J=dict(extra={'J1.PER':model(ISO,*box(5,0,0,2,2,3))})
add('JOINOK',wedge(),steps=[('offset','00100'),('join','J1.PER')],**J)
add('JOINBAD',wedge(),steps=[('join','J1.PER')],**J)
add('VOGEL',wedge(),steps=[('key','t:v')])
add('MITTE',wedge(((8,-6,5),(4,0,2),(2,1.5,1))),steps=[('key','t:=')])
add('PARS',wedge(),steps=[('par','s',-3.5,-4.25,6.125)])
add('PARB',wedge(),steps=[('par','b',3,.5,.5)])
add('PARM',wedge(),steps=[('par','m',3,.5,.5)])
exp('ZOOMIN','WEDGE',['t:<','t:<'],['t:0'])
exp('ZOOMOUT','WEDGE',['t:>','t:>'],['t:0'])
exp('ZOOMOFF','WEDGE',['t:<']*8,['t:0'])
exp('PANLEFT','WEDGE',['k:Left'],['k:Right'])
solid('NEAR',([(0,0,0),(4,0,0),(2,1.5,1),(14,-10.5,9)],[(1,[0,1]),(1,[2,3])]))

# many and mixed
G=[box(i*1.5,j*1.5,0,1,1,.5+((i+j)%4)*.25) for i in range(10) for j in range(5)]
gp,gf=join(*G)
add('GRID50',model(((-6,-10,10),(7,3,0),(7,3,0)),gp,gf),big=True,wait=2)
add('GRID50H',per=False,src='GRID50',load='GRID50.PER',big=True,wait=2,view=[('key','k:Control_L+h')],undo=[('key','k:Control_L+h')])
p,f=join(box(0,0,0,2,2,1),orient([(3,0,0),(5,0,0),(4,2,0),(4,1,2)],[[0,1,2],[0,1,3],[1,2,3],[2,0,3]]),
         orient([(0,3,0),(2,3,0),(2,5,0),(0,5,0),(1,4,2)],[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]]))
p=p+[(6,0,0),(6,0,4),(6,5,0)]; n=len(p)
f=f+[(9,[n-3,n-2]),(9,[n-3,n-1])]
solid('MIX',(p,f),((11,-9,8),(2.5,2,1),(2.5,2,1))); hid('MIX')
flat('SEG',[(0,0,0),(4,3,0)],[(1,[0,1])])
hid('SEG'); hid('ZIGZAG')
