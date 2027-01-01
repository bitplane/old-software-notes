# check.py FINEDIR: compares what gvf.py reads with the numbers that were typed
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import gvf
F=sys.argv[1]; bad=[]; seen=0
C=lambda a:math.cos(math.radians(a)); S=lambda a:math.sin(math.radians(a))
def close(P,Q,e=2e-4): return len(P)==len(Q) and all(abs(a-b)<=e for p,q in zip(P,Q) for a,b in zip(p,q))
def load(n):
    b=open(f'{F}/{n}.GVF','rb').read(); R=gvf.read(b); S_=[(k,f,[r[2] for r in rows]) for k,f,rows in R if k!='end']
    return b,gvf.header(b),[s for s in S_ if s[2]]
def want(n,cond,what):
    if not cond: bad.append(f'{n}: {what}')
def r4(a=(-6,-4),b=(6,4),z=0): return [(a[0],a[1],z),(b[0],a[1],z),(b[0],b[1],z),(a[0],b[1],z),(a[0],a[1],z)]
L=[(-6,-4,0),(6,4,0)]
def arc(a,e,n,rx=5,ry=5): return [(rx*C(a+(e-a)*i/n),ry*S(a+(e-a)*i/n),0) for i in range(n+1)]
def part(f): return [f(u,v) for u,v in((-.5,-.5),(.5,-.5),(.5,-.25),(-.25,-.25),(-.25,.5),(-.5,.5))]
base=dict(col=14,style='FFFF',fg=4,bg=0,pat=0,layer=1)
# name: [(kind, changed fields, points or None)]
E={'LINE':[(31,{},L)],'LINERED':[(31,dict(col=4),L)],'LINEDASH':[(31,dict(style='F0F0'),L)],'LINEZ':[(31,{},[(-6,-4,0),(6,4,5)])],
'LINELOOS':[(32,{},L)],'LINELAY2':[(31,dict(layer=2),L)],'LAYOFF':[(31,dict(layer=2),L)],'LAYNAME':[(31,{},L)],'LINEDEL':[(61,{},L)],
'RECT':[(30,{},r4())],'RECTFILL':[(30,dict(fg=1),r4())],'RECTPAT':[(30,dict(pat=2),r4())],'RECTBG':[(30,dict(pat=2,bg=2),r4())],'RECTZ':[(30,{},r4(z=3))],
'RECTOPEN':[(31,{},r4())],'RECTMOVE':[(30,{},r4((-4,-3),(8,5)))],
'RECTTURN':[(30,{},[(x*C(30)-y*S(30),x*S(30)+y*C(30),0) for x,y,z in r4()])],
'RECTTIP':[(30,{},[(x,y*C(60),y*S(60)) for x,y,z in r4()])],
'RECTBIG':[(30,{},r4((-9,-6),(9,6)))],'RECTCOPY':[(30,{},r4()),(30,{},r4((-5,-2),(7,6),3))],'RECTCOL':[(30,dict(col=4),r4())],
'ORDER1':[(30,{},r4((-6,-4),(2,2))),(30,dict(fg=1),r4((-2,-2),(6,4)))],'ORDER2':[(30,dict(fg=1),r4((-2,-2),(6,4))),(30,{},r4((-6,-4),(2,2)))],
'TRI':[(30,{},[(-6,-4,0),(6,-4,0),(0,5,0),(-6,-4,0)])],
'CIRCLE':[(30,{},arc(0,360,24))],'CIRCLE8':[(30,{},arc(0,360,8))],'ARC90':[(32,{},arc(0,90,6))],'ARCWRAP':[(32,{},arc(300,540,8))],
'ARCBACK':[(32,{},arc(90,360,6))],'ARCREV':[(32,{},arc(90,150,6))],'ARCCROSS':[(32,{},arc(300,420,8))],'ELLIPSE':[(30,{},arc(0,360,24,7,3))],
'PART1':[(31,{},part(lambda u,v:(-2+8*u,-.5+7*v,0)))],'PARTMIRR':[(31,{},part(lambda u,v:(-2-8*u,-.5+7*v,0)))],
'PARTSLNT':[(31,{},part(lambda u,v:(15*u*.8-v*.6,.5+15*u*.6+v*.8,0)))],'PARTUNEV':[(31,{},part(lambda u,v:(12*u,3*v,0)))],
'NUMBERS':[(31,{},[(-7.125,-.001,0),(3.333,2.5,-4.75),(.0625,-6,12.345)])],
'HUGE':[(30,{},r4((-40000,-30000),(40000,30000)))],'TINY':[(30,{},r4((-.03,-.02),(.03,.02)))],
'CMUNITS':[(30,{},r4((-15/2.54,-10/2.54),(15/2.54,10/2.54)))],'MUNITS':[(30,{},r4((-6/2.54,-4/2.54),(6/2.54,4/2.54)))]}
names=open(os.path.dirname(os.path.abspath(__file__))+'/names.txt').read().split()
for n in names:
    b,H,R=load(n); seen+=1
    want(n,not any(isinstance(k,str) for k,f,r in gvf.read(b) if k!='end'),'reader stopped')
    if n in E:
        want(n,len(R)==len(E[n]),f'{len(R)} surfaces, not {len(E[n])}')
        for (k,f,rows),(wk,ch,P) in zip(R,E[n]):
            want(n,k==wk,f'code {k} not {wk}')
            for a,v in {**base,**ch}.items(): want(n,f[a]==v,f'{a} {f[a]} not {v}')
            want(n,len(rows)==1 and close(rows[0],P),f'points {rows[0][:6]} not {[tuple(round(c,4) for c in p) for p in P[:6]]}')
    u=H['general']['units']; want(n,u=={'CMUNITS':30,'MUNITS':35,'TINY':16}.get(n,14),f'units code {u}')
def pts(n): return [p for k,f,rows in load(n)[2] for r in rows for p in r]
def count(n,k): return sum(1 for s in load(n)[2] if s[0]==k)
def ext(n): P=pts(n); return [(round(min(p[i] for p in P),3),round(max(p[i] for p in P),3)) for i in range(3)]
P=load('SPLINE')[2]; want('SPLINE',len(P)==1 and len(P[0][2][0])==19 and close([P[0][2][0][i] for i in(0,6,12,18)],[(-8,-3,0),(-3,3,0),(2,-3,0),(7,3,0)],1e-3),'spline does not pass the typed points at every 6th')
for n,c,o,ex in(('BOX',6,0,[(-4,4),(-3,3),(0,3)]),('BOXTURN',6,0,[(-4,4),(-3,3),(0,3)]),('BOXPERSP',6,0,[(-4,4),(-3,3),(0,3)]),('PRISM',5,0,[(-6,2),(-4,3),(0,4)]),
    ('FRUSTUM',10,0,[(-5,5),(-5,5),(0,4)]),('BALL',96,13,[(-5,5),(-5,5),(-5,5)]),('TORUS',601,0,[(-9,9),(-2,2),(-9,9)])):
    want(n,(count(n,30),count(n,31))==(c,o),f'{count(n,30)} closed, {count(n,31)} open, not {c}, {o}')
    want(n,close(ext(n),ex,1e-3),f'extent {ext(n)} not {ex}')
for n,m in(('DIMH',3),('DIMA',3),('DIMARROW',3)): want(n,count(n,31)==m,f'{count(n,31)} open surfaces')
for n in names:
    if n.startswith('TEXT'): want(n,count(n,31)==1 and len(load(n)[2])==1,'not one open surface')
h=lambda n:H_(n)
def H_(n): return load(n)[1]['windows'][0]
want('BOXTURN',close([H_('BOXTURN')['rot']],[(298.3,333.054,13.712)],1e-2) and H_('BOXTURN')['proj']==1,'view')
w=H_('BOXPERSP'); want('BOXPERSP',w['proj']==2 and w['view']==[0,0,40] and w['vanish']==[5,35],f"view {w['proj']} {w['view']} {w['vanish']}")
for n,l in(('LAYOFF',['No name X','Second -']),('LAYNAME',['Walls X']),('LINELAY2',['No name X','Second X']),('LINE',['No name X'])):
    t=open(f'{F}/{n}.LYR','rb').read().decode('latin1'); got=''.join(t.replace('\x1a','').split()); want(n,got==''.join(''.join(l).split()),f'LYR {got!r}')
for n in('TEXT1','TEXTBIG','TEXTBOLD','TEXTFAST','TEXTSLNT','TEXTLONG','TEXTSYM','DIMH','DIMA','DIMARROW','SPLINE'): print(n,'extent',ext(n),'rows',[len(r) for k,f,rows in load(n)[2] for r in rows][:12])
for n in('HUGE','TINY','CMUNITS','MUNITS'): g=load(n)[1]['general']; print(n,g['units'],g['suf'],g['div'][0],g['limits'],g['step'])
print(seen,'files;',len(bad),'differences'); print('\n'.join(bad))
