"""The reader over every data file, compared with the numbers typed in draw.py. python3 -B -I verify.py FOLDER"""
import sys,math
sys.path.insert(0,'.'); import vu3d
def sq(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def ngon(n,r=30,a0=90,cx=120,cy=72): return [(cx+round(r*math.cos(math.radians(a0+360*i/n))),cy+round(r*math.sin(math.radians(a0+360*i/n)))) for i in range(n)]
def sc(p,k,c): return [(c[0]+(x-c[0])*k,c[1]+(y-c[1])*k) for x,y in p]
S=sq(120,72,160,112); C=(140,92)
def pr(p,z=20): return {0:p,z:p},z
def E(rings,Z,faces,view=(150,1.0,(0,0),'centre left')): return rings,Z,faces,view
def cube(view=(150,1.0,(0,0),'centre left')): return E(*pr(S),6,view)
X={'empty':E({},0,0),'cube':cube(),'cubeopen':E(*pr(S),5),'cube40':E(*pr(S,40),6),'cube1':E(*pr(S,1),6),
'tri':E(*pr([(120,102),(94,57),(146,57)]),5),'penta':E(*pr(ngon(5)),7),'hexa':E(*pr(ngon(6)),8),'gon16':E(*pr(ngon(16,40)),18),
'ell':E(*pr([(100,52),(150,52),(150,72),(120,72),(120,102),(100,102)]),8),
'star':E(*pr([p for o,i in zip(ngon(5,40),ngon(5,16,126)) for p in (o,i)]),12),
'pyramid':E({0:S,20:[C]*4},20,6),'cone':E({0:ngon(12,30),30:[(120,72)]*12},30,14),'flared':E({0:S,20:sc(S,1.4,C)},20,6),
'ball':E({z:sc(ngon(8,12),k,(120,72)) for z,k in ((0,1),(5,1.6),(10,2),(15,2.2),(25,2),(30,1.6),(35,1))},35,50),
'leanx':E({0:S,20:sq(140,72,180,112)},20,6),'leany':E({0:S,20:sq(120,92,160,132)},20,6),'leandl':E({0:S,20:sq(100,52,140,92)},20,6),
'uneven':E({0:sq(60,52,100,92)+sq(140,52,180,92),10:sq(60,52,100,92),30:sq(140,52,180,92)},30,12),
'three':E(*pr(sq(40,52,80,92)+sq(100,52,140,92)+sq(160,52,200,92)),18),
'cup':E({0:sq(100,52,150,102),4:sq(110,62,140,92),30:sq(100,52,150,102)+sq(110,62,140,92)},30,11),
'nest3':E(*pr(sq(80,32,170,122)+sq(95,47,155,107)+sq(110,62,140,92)),18),
'late':E({0:sq(70,52,110,92),10:sq(130,52,170,92),20:sq(70,52,110,92)+sq(130,52,170,92)},20,12),
'big':E(*pr(sq(0,0,240,144)),6),'corner':E(*pr([(0,0),(40,0),(0,40)]),5),'tiny':E(*pr([(120,72),(121,72),(121,73)],1),5),
'deleted':cube(),'abandoned':cube(),
'full':E({z:sc(ngon(16,40),1.2 if z%2 else 1,(120,72)) for z in range(14)},13,209,(310,2.45,(176,120),'centre left')),
'modreduce':E({0:sc(S,.8,C),20:S},20,6),'modmove':E({0:S,20:sq(140,82,180,122)},20,6),
'modfig':E({0:sq(60,52,100,92)+sc(sq(140,52,180,92),1.2,(160,72)),20:sq(60,52,100,92)+sq(140,52,180,92)},20,12),
'modmid':E({0:S,10:sc(S,1.4,C),20:sc(S,1.2,C)},20,10),
'disp':cube(),'rotone':cube((150,1.0,(35,0),'centre left')),'rottwo':cube((150,1.0,(0,35),'centre left')),
'viewmag':cube((150,1.83,(28,28),'centre left')),'viewsmall':cube((150,.37,(28,28),'centre left')),
'near':cube((70,1.0,(28,28),'centre left')),'far':cube((230,1.0,(28,28),'centre left')),'hidden':cube((150,1.0,(28,28),'centre left'))}
for n,l in (('lightal','above left'),('lightac','above centre'),('lightar','above right'),('lightcc','centre centre'),('lightbr','below right')):
    X[n]=cube((150,1.83,(28,28),l))
bad=0
for name,(rings,Z,nf,view) in X.items():
    (hdr,m),=vu3d.files(sys.argv[1]+'/'+name+'.tzx'); v,f,vw=vu3d.model(m); err=[]
    if hdr!=name: err.append('header '+hdr)
    got={}
    for a,b,c in v: got.setdefault(Z//2-1-c,[]).append((b+116,62-a))
    if sorted(got)!=sorted(rings): err.append('planes %s wanted %s'%(sorted(got),sorted(rings)))
    else:
        worst=0
        for z in rings:
            a,b=sorted(rings[z]),sorted(got[z])
            if len(a)!=len(b): err.append('plane %d: %d points wanted %d'%(z,len(b),len(a))); continue
            worst=max([worst]+[min(math.dist(p,q) for q in b) for p in a])
        if worst>1.5: err.append('off by %.1f'%worst)
    if len(f)!=nf: err.append('faces %d wanted %d'%(len(f),nf))
    g=(vw['distance'],vw['magnify'],tuple(vw['rotation']),vw['light'])
    if g!=view: err.append('view %s wanted %s'%(g,view))
    if any(i<0 or i>=len(v) for F in f for i in F): err.append('bad index')
    bad+=bool(err)
    print(name,len(v),len(f),'OK' if not err else err)
print(len(X),'files,',bad,'differ')
