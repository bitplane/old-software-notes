import sys,os,glob,re
sys.path.insert(0,sys.argv[2]); import mqo
D=sys.argv[1]
Q=[(0,0,0),(100,0,0),(100,100,0),(0,100,0)]
def mv(p,d): return [tuple(a+b for a,b in zip(v,d)) for v in p]
exp={ # name: vertices of the first object, as typed (or worked out from what was typed)
 'empty':[], 'line':[(0,0,0),(100,0,0)], 'line-xyz':[(10,20,30),(40,50,60)], 'line-reversed':[(100,0,0),(0,0,0)],
 'polyline-open':Q[:3], 'polyline-closed':Q[:3]+[(0,0,0)], 'lines-two':[(0,0,0),(100,0,0),(0,50,0),(100,50,0)],
 'triangle':[(0,0,0),(100,0,0),(0,100,0)], 'quad':Q, 'quad-clockwise':[Q[0],Q[3],Q[2],Q[1]], 'quad-back':Q, 'quad-both':Q,
 'quad-negative':[(-x,-y,z) for x,y,z in Q], 'quad-fraction':[(0.12,0.34,0.56),(100.78,0,0),(100.5,99.25,0),(-0.01,100.99,0)],
 'quad-large':[(x*100,y*100,0) for x,y,z in Q], 'quad-small':[(x*.0005,y*.0005,0) for x,y,z in Q],
 'quad-warped':[Q[0],Q[1],(100,100,50),Q[3]], 'quad-moved':mv(Q,(10,20,30)), 'quad-scaled':[(2*x,2*y,0) for x,y,z in Q],
 'quad-scaled-uneven':[(2*x,.5*y,0) for x,y,z in Q], 'profile':[(50,0,0),(100,100,0)], 'view-top':Q,'view-set':Q}
import math
r=math.radians
exp['quad-rot-x90']=[(x,y*math.cos(r(90))+z*math.sin(r(90)),-y*math.sin(r(90))) for x,y,z in Q]
exp['quad-rot-y45']=[(x*math.cos(r(45)),y,x*math.sin(r(45))) for x,y,z in Q]
exp['quad-rot-z30']=[(x*math.cos(r(30))+y*math.sin(r(30)),-x*math.sin(r(30))+y*math.cos(r(30)),z) for x,y,z in Q]
def close(a,b,t=2e-3): return len(a)==len(b) and all(abs(i-j)<=t for p,q in zip(a,b) for i,j in zip(p,q))
n=bad=0
for k,v in exp.items():
    o=mqo.read(D+'/'+k+'.mqo')['objects'][0]; n+=1
    if not close(o['vertices'],v): bad+=1; print('VERTS DIFFER',k,o['vertices'],v)
print('typed vertex lists compared',n,'differ',bad)
# exports: vertices used by faces of the mqo against the vertices in each export
NUM=r'(-?[\d.]+)'
def rd(n,e):
    f='%s/%s.%s'%(D,n,e); s=open(f,'rb').read().decode('latin-1').replace('\r','')
    if e=='dxf':
        L=s.split('\n'); P={}; out=[]
        for c,v in zip(L[0::2],L[1::2]):
            c=c.strip()
            if c in('10','11','12','13'): x=float(v)
            elif c in('20','21','22','23'): y=float(v)
            elif c in('30','31','32','33'): out.append((-x,y,float(v)))
        return out
    if e=='suf':
        out=[]
        for prim in re.findall(r'prim \w+ \((.*?)\)',s,re.S):
            for l in prim.strip().split('\n'):
                t=l.split()
                if len(t)>=3: out.append((float(t[1]),float(t[2]),float(t[0])))
        return out
    if e=='pov': return [(float(a),float(b),-float(c)) for i,(a,b,c) in enumerate(m for t in re.findall(r'triangle \{(.*?)texture',s,re.S) for m in re.findall(r'<%s,%s,%s>'%(NUM,NUM,NUM),t)[0::2 if 'smooth' in s else 1])]
    if e=='rds': return [(float(b)*10,float(c)*10,float(a)*10) for a,b,c in re.findall(r'Posn %s,%s,%s'%(NUM,NUM,NUM),s)]
    if e=='x':
        out=[]
        for m in re.finditer(r'\nMesh[^\n{]*\{\n\s*(\d+);\n',s.split('\nHeader')[-1]):
            body=s.split('\nHeader')[-1][m.end():].split('\n')[:int(m.group(1))]
            out+=[tuple(map(float,l.replace(',',';').split(';')[:3])) for l in body]
        return [(a*100,b*100,-c*100) for a,b,c in out]
def key(p): return tuple(round(c,1)+0.0 for c in p)
res={}
for p in sorted(glob.glob(D+'/*.mqo')):
    nm=os.path.basename(p)[:-4]; d=mqo.read(p)
    want={key(o['vertices'][i]) for o in d['objects'] if o.get('visible',15) for f in o['faces'] if len(f['V'])>2 for i in f['V']}
    for e in ('dxf','suf','pov','rds','x'):
        if not os.path.exists('%s/%s.%s'%(D,nm,e)): res.setdefault((e,'no file'),[]).append(nm); continue
        got={key(q) for q in rd(nm,e)}
        T={'x':1.01,'suf':0.51}.get(e,0.11); tol=lambda a,S: any(max(abs(i-j) for i,j in zip(a,b))<=T for b in S)
        miss=[w for w in want if not tol(w,got)]
        extra=[g for g in got if not tol(g,want)]
        c='same' if not miss and not extra else 'more' if not miss else 'MISSING'
        res.setdefault((e,c),[]).append(nm)
for k,v in sorted(res.items()): print(k,len(v),v if k[1]!='same' else '')
