# compare.py DIR : the reader's numbers against the numbers that we typed (freeCAD 1 test drawings of January 2027)
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import freecad1 as F
D=sys.argv[1]; n_ok=0; bad=[]
def eq(what,got,want,tol=1e-6):
    global n_ok
    g=flat(got); w=flat(want)
    if len(g)==len(w) and all(abs(a-b)<=tol*max(1,abs(b)) for a,b in zip(g,w)): n_ok+=1
    else: bad.append('%s: got %s want %s'%(what,g,w))
def flat(v):
    v=F.simple(v)
    return [x for e in v for x in flat(e)] if isinstance(v,(list,tuple)) else [v]
def R(x=0,y=0,z=0):
    def m(a,i):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        return {0:[[1,0,0],[0,c,-s],[0,s,c]],1:[[c,0,s],[0,1,0],[-s,0,c]],2:[[c,-s,0],[s,c,0],[0,0,1]]}[i]
    mul=lambda a,b:[[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    return mul(mul(m(x,0),m(y,1)),m(z,2))
def load(n): return F.read(os.path.join(D,n+'.asm')).root
def parts(r): return sorted(F.items(r['anyParts']),key=F.name)
def feat(p): return F.items(p['featureOrder']['features'])[0]
def graphic(p): return F.items(feat(p)['sketch']['graphics'])[0]
def rect(n,ox,oy,lx,ly,z0=0,z1=.4,rot=0,k=0,plane=None):
    p=parts(load(n))[k]; g=graphic(p)
    eq(n+' corner',g['refFrame']['rFfF'],(ox,oy,0)); eq(n+' size',[g['xLength'],g['yLength']],(lx,ly)); eq(n+' turn',g['refFrame']['aAFf'],R(z=rot))
    eq(n+' heights',[feat(p)['zStart'],feat(p)['zEnd']],(z0,z1)); eq(n+' volume',p['solidModel']['momentsOfVolume']['m1'],lx*ly*(z1-z0))
    if plane is not None: eq(n+' plane',feat(p)['sketch']['refFrame']['aAFf'],plane)
def ell(n,cx,cy,rx,ry,rot=0,k=0,plane=None,z1=.4):
    p=parts(load(n))[k]; g=graphic(p)
    eq(n+' centre',g['refFrame']['rFfF'],(cx,cy,0)); eq(n+' radii',[g['xRadius'],g['yRadius']],(rx,ry)); eq(n+' turn',g['refFrame']['aAFf'],R(z=rot))
    eq(n+' volume',p['solidModel']['momentsOfVolume']['m1'],8*math.sin(math.pi/8)*rx*ry*z1)
    if plane is not None: eq(n+' plane',feat(p)['sketch']['refFrame']['aAFf'],plane)
XZ,YZ=R(x=-90),R(y=90)
rect('RECTNEG',-2.5,-1.5,1.25,.75); rect('RECTFRAC',.123456789,.000123,1.000001,.333333333333,0,.142857142857)
rect('ZDOWN',.5,.25,1.25,.75,0,-.4); rect('ZREV',.5,.25,1.25,.75,.4,0); rect('BIG',-150,-75,300,150,0,100); rect('TINY',0,0,.001,.002,0,.0005)
rect('RECTMIRR',.5,.25,-1.25,.75); rect('RECTTURN',.5,.25,1.25,.75,rot=-150); rect('RECTDRAG',.5,.25,1.25,.75)
ell('CIRCLE0',0,0,.6,.6); ell('CIRCLER',1,.8,.3,.3); ell('ELLIPSE0',1,.8,.9,.4); ell('CIRCLEXZ',1,.8,.6,.6,plane=XZ); ell('ELLIPSEYZ',1,.8,.9,.4,30,plane=YZ)
def place(n,pos,mat,k=0):
    p=parts(load(n))[k]; eq(n+' part at',p['refFrame']['rFfF'],pos); eq(n+' part turn',p['refFrame']['aAFf'],mat)
place('MOVEX',(1,0,0),R()); place('MOVENEG',(-1.5,-.75,-2),R()); place('ROTX',(0,0,0),R(30)); place('ROTY',(0,0,0),R(0,30)); place('ROTZ',(0,0,0),R(0,0,30)); place('ROTBIG',(0,0,0),R(180,-90,270))
s=2**-.5; place('DIRPOS',(1,.5,.25),[[0,s,s],[0,-s,s],[1,0,0]])
for n,v,w in(('VELLIN',(1,2,3),(0,0,0)),('VELANG',(0,0,0),(10,20,30)),('VELNEG',(-1.25,0,0),(0,0,-720))):
    f=parts(load(n))[0]['refFrame']; eq(n+' speed',F.ev(f,'getvOfO'),v); eq(n+' turning',F.ev(f,'getomeOfO'),[math.radians(a) for a in w])
eq('ACCENT names',0 if (F.name(load('ACCENT')),F.name(parts(load('ACCENT'))[0]))==('Grue à flèche €','Bärenarm öse ß') else 1,0)
eq('LONGNAME lengths',[len(F.name(load('LONGNAME'))),len(F.name(parts(load('LONGNAME'))[0]))],[127,121])
r=load('NAMES'); eq('NAMES',0 if sorted(F.name(x) for x in F.items(r['constraintSets'])+F.items(r['markers']))==['Hinge','Pivot','Winch'] and F.name(r)=='Crane' else 1,0)
rect('TWOPARTS',.5,.25,1.25,.75); ell('TWOPARTS',-1,.5,.4,.4,k=1,z1=.2); rect('SAMETWICE',.5,.25,1.25,.75,k=1)
rect('PLANES3',-1.75,.25,.75,.5,0,.2,k=1,plane=XZ); ell('PLANES3',-1,-1,.4,.4,k=2,plane=YZ,z1=.3)
def markers(n,want,part=False):
    r=load(n); ms=sorted(F.items((parts(r)[0] if part else r)['markers']),key=F.name)
    eq(n+' markers',len(ms),len(want))
    for m,(pos,mat) in zip(ms,want): eq(n+' marker at',m['refFrame']['rFfF'],pos); eq(n+' marker turn',m['refFrame']['aAFf'],mat)
markers('MARKPOS',[((.25,.75,0),R())]); markers('MARKX',[((.25,.75,0),R(90))]); markers('MARKY',[((.25,.75,0),R(0,45))]); markers('MARKNEG',[((-1,-.5,.25),R(0,0,-135))])
markers('MARKMANY',[((x,-1,0),R(0,0,30*(x+1))) for x in(-1,-.5,0,.5,1,1.5)]); markers('MARKCUT',[((0,0,0),R())]); markers('MARKCUT',[],True)
markers('MARKSIDE',[((.5,1,0),R(-90,0,-90))],True); markers('MARKCIRC',[((1,.8,.4),R())],True)
def cons(n,key='constraintSets'):
    r=load(n); v=r[key] if key=='constraintSets' else F.ev(r,key); return sorted(F.items(v),key=lambda c:c.name)
def coeffs(f):
    while not hasattr(f,'name') or f.name!='StMPolynomial': f=F.simple(f)[0] if isinstance(F.simple(f),list) else f['terms'][0]
    return F.items(f['coeffs'])
def motion(n,kind,key,a,b):
    m=[c for c in cons(n) if c.name==kind][0]; p=F.simple(m[key]); c=[x['value'] if isinstance(x,F.Obj) else x for x in F.items(p['coeffs'])]; c=c+[0]*(2-len(c)); eq(n+' motor',c[:2],(a,b))
motion('MROT30','GEORotationalMotion','phiIJ',math.radians(30),0); motion('MROTSL','GEORotationalMotion','phiIJ',math.radians(30),math.radians(90)); motion('MROTNEG','GEORotationalMotion','phiIJ',0,math.radians(-90))
motion('MTRA','GEOTranslationalMotion','zIJ',.1,.2); motion('NAMES','GEORotationalMotion','phiIJ',0,math.radians(90))
def force(n,**k):
    f=cons(n,'getForcesTorques')[0]
    for key,v in k.items(): eq(n+' '+key,f[key],v)
force('FSPRING60',setForce=12,setLength=.5,stiffness=60,damping=4); force('FSPRREV',setForce=12,setLength=.5,stiffness=30,damping=4)
force('TSPRNEG',setTorque=-12,setAngle=math.radians(-45),stiffness=30*180/math.pi,damping=4*180/math.pi); force('SPRING2P',setForce=0,setLength=1,stiffness=100,damping=0)
def dens(n,rho,vol): p=parts(load(n))[0]; m=F.ev(p,'getMassMarker'); eq(n+' density',m['density'],rho); eq(n+' mass',m['mass'],rho*vol)
dens('CIRCDENS',1000,8*math.sin(math.pi/8)*.36*.4); dens('ELLDENS',1000,8*math.sin(math.pi/8)*.36*.4); dens('DENS15',1.5,.375)
m=F.ev(parts(load('MASSROT'))[0],'getMassMarker'); eq('MASSROT mass',[m['mass'],m['aJppx'],m['aJppy'],m['aJppz']],(3,1,2,3)); eq('MASSROT centre',m['refFrame']['rFfF'],(1,.5,.2)); eq('MASSROT axes',m['refFrame']['aAFf'],[[0,s,s],[0,-s,s],[1,0,0]])
eq('GRAVZERO',F.ev(load('GRAVZERO'),'getGravity')['gXYZ'],(0,0,0)); eq('GRAVDEF',F.ev(load('GRAVDEF'),'getGravity')['gXYZ'],(0,-9.81,0))
for n,k in(('JREVREV',1),): c=cons(n)[0]; eq(n+' order',0 if F.name(c['markerI'])=='Assembly1Part1Marker1' else 1,0)
print(n_ok,'numbers agree,',len(bad),'do not'); print('\n'.join(bad))

dens('ZDOWNDENS',1000,-.375)
a=F.ev(load('ANIM'),'getAnimationData'); eq('ANIM',[a['istart'],a['iend'],a['framesPerSecond'],int(bool(a['isForward']))],(3,8,5,0))
for n,t0,t1,h,tol,rows in(('FREEFALL',0,1,.1,1e-6,11),('DOUBLE',0,1,.05,1e-6,21),('SWING25',0,1,.25,1e-6,5),('SWINGLATE',.5,1.5,.25,1e-6,5),('SWINGTOL',0,1,.25,1e-3,5),('SWINGCUR',0,.5,.25,1e-6,3),('SPRQUASI',0,1,.5,1e-6,None),('MOTSIM',0,1,.25,1e-6,5),('MTRASIM',0,1,.25,1e-6,5),('MIXED',0,1,.1,1e-6,11)):
    r=load(n); sd=F.ev(r,'getSimulationData'); eq(n+' settings',[sd['tstart'],sd['tend'],sd['hout'],sd['corAbsTol']],(t0,t1,h,tol))
    if rows: eq(n+' saved times',len(F.items(F.ev(parts(r)[0],'getDataSeries'))),rows)
ps={F.name(p):p for p in parts(load('MANY'))}; eq('MANY parts',len(ps),20)
for j in range(4):
    for i in range(5):
        p=ps['Assembly1Part%d'%(j*5+i+1)]; g=graphic(p); x,y=-3+.75*i,-1.5+.5*j; round_=(i+j)%5==4
        eq('MANY %d%d place'%(i,j),g['refFrame']['rFfF'],(x+.2,y+.15,0) if round_ else (x,y,0))
        eq('MANY %d%d size'%(i,j),[g['xRadius'],g['yRadius']] if round_ else [g['xLength'],g['yLength']],(.15,.15) if round_ else (.5,.3))
        if not round_: eq('MANY %d%d turn'%(i,j),g['refFrame']['aAFf'],R(z=3*(i+j)))
        eq('MANY %d%d height'%(i,j),feat(p)['zEnd'],.1+.05*i)
for n,rho in(('Arm',100),('Bob',200),('Wheel',50)): eq('MIXED '+n,F.ev([p for p in parts(load('MIXED')) if F.name(p)==n][0],'getMassMarker')['density'],rho)

# the plot window's tables against the places in the .asm, and the free fall against a formula
def pts(part,local):
    out=[]
    for d in F.items(F.ev(part,'getDataSeries')):
        o,A=flat(d['rOfO']),[flat(r) for r in F.items(d['aAOf'])]
        out.append([o[i]+sum(A[i][k]*local[k] for k in range(3)) for i in range(3)])
    return out
import glob
for f in sorted(glob.glob(os.path.join(D,'*.txt'))):
    n=os.path.basename(f)[:-4]
    if not os.path.exists(os.path.join(D,n+'.asm')): continue
    rows=[[float(x) for x in l.split()] for l in open(f).read().split('\n')[1:] if l.strip()]
    xyz=[r[2:5] for r in rows]; best=1e9
    for p in parts(load(n)):
        for m in [F.ev(p,'getMassMarker')]+F.items(p['markers']):
            q=pts(p,flat(m['refFrame']['rFfF']))
            if len(q)==len(xyz): best=min(best,max(abs(a-b) for u,v in zip(q,xyz) for a,b in zip(u,v)))
    print('%s.txt: %d rows, largest difference from the .asm %.2g'%(n,len(rows),best))
r=load('FREEFALL'); c=(1.125,.625,.2); w=math.pi/2
q=pts(parts(r)[0],c); v=(2-w*c[1],3+w*c[0])
print('FREEFALL: largest difference from x=x0+v*t, y=y0+v*t-9.81*t*t/2: %.2g'%max(max(abs(p[0]-(c[0]+v[0]*i/10)),abs(p[1]-(c[1]+v[1]*i/10-9.81*(i/10)**2/2))) for i,p in enumerate(q)))
print("in all:",n_ok,"numbers agree,",len(bad),"do not"); print("\n".join(bad))
