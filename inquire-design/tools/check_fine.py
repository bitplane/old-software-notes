import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from readproj import read
D=sys.argv[1]; bad=[]; n=0
def items(node):
    for c in node.get('children',[]):
        if c['kind']=='item': yield c
        yield from items(c)
cube=[(0,1),(0,1),(0,1)]
def box(a,b,c): return [a,b,c]
r=0.5+(math.cos(math.pi/6)+math.sin(math.pi/6))/2
E={}
def e(name,count=1,boxes=(cube,),mat={},names=None,fit=None,typ=None,tol=0.0015): E[name]=dict(count=count,boxes=boxes,mat=mat,names=names,fit=fit,typ=typ,tol=tol)
e('base',names=['Cube1'])
for nm,k,v in [('colour-diffuse-blue','diffuse',(0,0,1)),('colour-diffuse-green','diffuse',(0,1,0)),('colour-ambient-red','ambient',(1,0,0)),('colour-specular-yellow','specular',(1,1,0)),('colour-emissive-magenta','emissive',(1,0,1)),('shininess-max','shininess',1),('shininess-zero','shininess',0),('transparency-max','transparency',1),('transparency-half','transparency',0.5)]: e(nm,mat={k:v})
e('fitness-max',fit=1.0); e('fitness-zero',fit=0.0)
e('name-plain',names=['Box 7']); e('name-accents',names=['W\u00fcrfel \u00e9t\u00e9 \u00e7a']); e('name-long',names=['abcdefghij'*30]); e('name-empty',names=['']); e('type-wall',typ='Wall')
e('move-negative',boxes=(box((-3,-2),(-2,-1),(-1,0)),)); e('move-large',boxes=(box((100000,100001),(0,1),(0,1)),))
e('move-fraction',boxes=(box((.125,1.125),(-.25,.75),(.375,1.375)),)); e('move-tiny',boxes=(box((.001,1.001),(.002,1.002),(.003,1.003)),),tol=0.0002)
e('scale-uneven',boxes=(box((-.5,1.5),(.25,.75),(-1,2)),)); e('scale-small',boxes=(box((.495,.505),(.495,.505),(.495,.505)),)); e('scale-large',boxes=(box((-499.5,500.5),(-499.5,500.5),(-499.5,500.5)),))
e('scale-x-minus1',boxes=(box((.4995,.5005),(0,1),(0,1)),),tol=0.0002)
rr=(0.5-(r-0.5),r)
e('rotate-x30',boxes=(box((0,1),rr,rr),)); e('rotate-y30',boxes=(box(rr,(0,1),rr),)); e('rotate-z-minus30',boxes=(box(rr,rr,(0,1)),))
sph=box((-.5,.5),(-.5,.5),(-.5,.5))
e('empty',count=0,boxes=()); e('all-deleted',count=0,boxes=()); e('delete-saved',count=0,boxes=()); e('duplicate-deleted')
e('duplicate',count=2,boxes=(cube,box((.1,1.1),(-.1,.9),(.1,1.1)))); e('copy-paste',count=2,boxes=(cube,cube))
e('two-one-blue',count=2,boxes=(cube,sph)); e('group-regrouped',count=3,boxes=None); e('group-ungrouped',count=2,boxes=None); e('model-added',count=2,boxes=(cube,sph)); e('modelset-added',count=2,boxes=(cube,sph))
e('view-front-wireframe'); e('many-16',count=16,boxes=None); e('many-256',count=256,boxes=None); e('milestones-3',boxes=(box((2,3),(2,3),(0,1)),))
e('glue-two',boxes=(box((-.5,1),(-.5,1),(-.5,1)),)); e('units-mm-move',boxes=(box((1,2),(0,1),(0,1)),)); e('mixed',count=3,boxes=(box((2,3),(2,3),(0,1)),box((-.5,.5),(1.5,2.5),(-.5,.5)),box((-.75,.75),(-.75,.75),(-.25,.25))),names=['Base','Sphere1','Torus2'])
for name,x in E.items():
    f=D+'/'+name+'.ipf'
    if not os.path.exists(f): bad.append(name+': no file'); continue
    n+=1; p=read(f); it=list(items(p['tree'])); err=[]
    if len(it)!=x['count']: err.append('count %d'%len(it))
    ms=[p['meshes'][i['id']] for i in it]
    if x['boxes'] is not None and len(ms)==len(x['boxes']):
        for m,b in zip(ms,x['boxes']):
            if any(abs(m['box'][a][s]-b[a][s])>x['tol'] for a in range(3) for s in(0,1)): err.append('box %s'%[tuple(round(v,4) for v in q) for q in m['box']])
    for k,v in x['mat'].items():
        got=ms[0]['material'][k]; got=got if isinstance(got,tuple) else (got,); v=v if isinstance(v,tuple) else (v,)
        if any(abs(a-b)>0.005 for a,b in zip(got,v)): err.append('%s %s'%(k,got))
    if x['names'] is not None and [i.get('name') for i in it]!=x['names']: err.append('names %r'%[i.get('name') for i in it])
    if x['fit'] is not None and it[0].get('fitness')!=x['fit']: err.append('fitness %s'%it[0].get('fitness'))
    if x['typ'] and p['types'].get(it[0].get('type'))!=x['typ']: err.append('type')
    if err: bad.append(name+': '+'; '.join(err))
print(n,'read,',len(E),'expected,',len(bad),'wrong'); print('\n'.join(bad))
