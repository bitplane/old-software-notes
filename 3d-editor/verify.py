"""verify.py DIR: the reader over our new scenes, compared with the numbers that were typed"""
import sys,os,importlib.util,re,glob
sp=importlib.util.spec_from_file_location('r',os.path.join(os.path.dirname(os.path.abspath(__file__)),'3d-editor.py')); r=importlib.util.module_from_spec(sp); sp.loader.exec_module(r)
D=sys.argv[1]; bad=[]; n_ok=0
def S(n): return r.Scene(open(f'{D}/{n}.050','rb').read())
def it(s,o=0): return s.objects[o][1]
Q=[(-120,-40,30),(-90,85,30),(65,110,30),(140,-25,30)]
def chk(n,what,got,want):
    global n_ok
    if got!=want: bad.append(f'{n}: {what}: {got} not {want}')
    else: n_ok+=1
def plane(n,pts=Q,col=None,turn=(0,0,0),scale=(1000,1000,1000),pos=(0,0,0),i=0,o=0):
    e=it(S(n),o)[i]; chk(n,'item',(e['kind'],e['points'],e['colour'],e['turn'],e['scale'],e['pos']),(1,pts,col,turn,scale,pos))
def col(n,i,**k):
    c=S(n).colours[i]
    for a,b in k.items(): chk(n,f'colour {i} {a}',c[a],b)
for n,k in dict(diffuse=dict(diffuse=(10,20,30)),mirror=dict(mirror=(20,30,40)),transmit=dict(transmit=(81,82,83)),index=dict(index=1.45),smooth=dict(smooth=1),rename=dict(name='Abcdefghijklmnopqrs')).items():
    plane('colour-'+n,col=1); col('colour-'+n,1,**k)
plane('colour-new'); col('colour-new',4,name='Extra',diffuse=(11,22,33))
plane('painted-moss',col=2)
plane('plane-far',[(-100,-100,0),(-100,100,0),(100000,60000,0),(100,-100,0)])
plane('plane-negative',[(-400,-250,-300),(-390,-100,-300),(-200,-120,-300),(-210,-240,-300)])
plane('scaled',scale=(2000,500,1000)); plane('scaled-fraction',scale=(1234,-500,1000))
plane('turn-negative',turn=(0,0,325)); plane('turn-400',turn=(0,0,40))
P2=[(-300,-200,0),(-300,-100,0),(-200,-100,0),(-200,-200,0)]
chk('two-planes','items',len(it(S('two-planes'))),2); plane('two-planes'); plane('two-planes',P2,i=1)
chk('deleted','items',len(it(S('deleted'))),1); plane('deleted',P2)
plane('fitted',[(-120,-82,28),(-90,171,28),(63,222,28),(138,-52,28)])
def grid(n,kind,w,h,**k):
    e=it(S(n))[0]; chk(n,'kind and size',(e['kind'],e['size']),(kind,(w,h)))
    for a,b in k.items(): chk(n,a,e[a],b)
    return e
e=grid('extrude-circle',9,6,3); chk('extrude-circle','height',sorted(set(p[1] for p in e['points'])),[0,80])
grid('matrix-1x1',2,1,1,points=[(0,0,0),(100,0,0),(0,100,0),(100,100,0)])
e=grid('matrix-400',2,20,20,scale=(200,200,1000)); chk('matrix-400','points',e['points'],[(100*x,100*y,0) for y in range(21) for x in range(21)])
grid('sweep-default',8,10,2); grid('sweep-3faces',8,3,2); grid('sweep-togrid',2,8,2)
e=grid('sweep-spiral',8,20,2); ys=[p[1] for p in e['points'][:21]]; chk('sweep-spiral','y climbs 10 a face',[b-a for a,b in zip(ys,ys[1:])],[10]*20)
s=S('unmeshed'); chk('unmeshed','items',[e['kind'] for e in it(s)],[1,1])
A=[(-150,-50,0),(-150,50,0),(0,50,0),(0,-50,0)]; B=[(0,-50,0),(0,50,0),(120,80,100),(120,-80,100)]
def lowered(P): return [tuple(v-1 if v>0 else v for v in p) for p in P]   # joining lowers numbers above 0 by 1
chk('unmeshed','points',[e['points'] for e in it(s)],[lowered(lowered(A)),lowered(lowered(B))])   # joining and splitting each lower them
s=S('object-empty'); chk('object-empty','objects',[(a,len(b)) for a,b in s.objects],[('Root',0),('Empty',0)])
s=S('object-unplaced'); chk('object-unplaced','objects',[(a,len(b)) for a,b in s.objects],[('Root',0),('Flag',1)]); plane('object-unplaced',pos=(100,0,0),o=1)
def refs(n): return [(e['kind'],e['ref'],e['pos'],e['turn']) for e in it(S(n))]
chk('object-name10','objects',[a for a,b in S('object-name10').objects],['Root','Abcdefghij']); chk('object-name10','items',refs('object-name10'),[(3,1,(0,0,0),(0,0,0))]); plane('object-name10',o=1)
chk('placed-twice','items',refs('placed-twice'),[(3,1,(0,0,0),(0,0,0)),(3,1,(-200,50,0),(0,0,0))])
chk('placed-turnx','items',refs('placed-turnx'),[(3,1,(0,0,0),(35,0,0))])
s=S('make-root'); chk('make-root','objects',[(a,len(b)) for a,b in s.objects],[('Flag',1),('Root',0)]); plane('make-root',pos=(100,0,0))
def lamps(n,*want):
    L=it(S(n)); chk(n,'lamps',len(L),len(want))
    for e,w in zip(L,want):
        for a,b in w.items(): chk(n,a,e[a],b)
base=dict(kind=4,type=0,pos=(-150,120,-200),target=(20,30,40),rgb=(90,80,70),distance=800,radius=600)
lamps('lamp-colour',dict(base,rgb=(10,20,30))); lamps('lamp-distance',dict(base,distance=1234)); lamps('lamp-radius',dict(base,radius=321))
lamps('lamp-angle',dict(base,type=2,angle=45.7)); lamps('lamp-moved',dict(base,pos=(150,-120,200)))
lamps('lamp-two',base,dict(base,type=1,pos=(200,-100,0),target=(20,30,40),rgb=(40,50,60)))
plane('viewed-near'); chk('viewed-near','viewer',tuple(S('viewed-near').viewer),(20,30,-2000))
s=S('pasted'); chk('pasted','items',len(it(s)),2); plane('pasted'); plane('pasted',pos=(100,100,100),i=1)
# every corner of every QRT and BAU export against the reader's own placing
num=lambda t:[float(x) for x in t.split(',')]
worst={}
for f in sorted(glob.glob(f'{D}/*.050')):
    n=os.path.basename(f)[:-4]; s=S(n); F=list(s.flat()); bad+= [f'{n}: {o}' for o in s.odd]
    quad=[p[i] for e,c,p,Q_ in F for q in Q_ for i in q]
    for ext in ('qrt','bau'):
        g=f'{D}/{n}.{ext}'
        if not os.path.exists(g): continue
        t=open(g,encoding='latin1',newline='').read().replace('\r','\n'); B=[]
        if ext=='qrt':
            for k,l,a,b in re.findall(r'(TRIANGLE|PARALLELOGRAM)\s*\(\s*loc =\s*\(([^)]*)\)\s*v1 =\s*\(([^)]*)\)\s*v2 =\s*\(([^)]*)\)',t):
                l,a,b=num(l),num(a),num(b); B+=[tuple(l),tuple(x+y for x,y in zip(l,a)),tuple(x+y for x,y in zip(l,b))]
        else:
            for blk in re.findall(r'point \{(.*?)\}',t,re.S): B+=[tuple(num(x)) for x in blk.split()]
        A=sorted(set(quad)); B=sorted(set(B))
        d=max((min(max(abs(x-y) for x,y in zip(b,a)) for a in A) if A else 1e9 for b in B),default=0)
        if d>0: worst[n+'.'+ext]=round(d,2)
print(n_ok,'checks agree;',len(bad),'do not'); print(*bad,sep='\n'); print('export corners off from the reader (units):',worst)
