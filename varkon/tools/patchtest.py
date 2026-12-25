"patchtest.py NAME... - is every point of the curves that Varkon stored for showing a surface on the surface that varkon.py works out? Prints the largest gap for each"
import sys, os, math; B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,B+'/tools'); import varkon as v
def walk(items):
    for e in items:
        if e['kind_']=='part': yield from walk(e['items'])
        elif e['kind_']=='surface': yield e
def gap(q, P):
    best=(1e9,0,0,0)
    for p in P:
        for i in range(9):
            for j in range(9):
                x=v.patch_at(p,i/8,j/8)
                if x is None: return None
                d=math.dist(q,x)
                if d<best[0]: best=(d,p,i/8,j/8)
    d,p,a,b=best; s=1/16
    while s>1e-6 and d>1e-6:
        c=[(math.dist(q,v.patch_at(p,x,y)),x,y) for x in (max(0,a-s),a,min(1,a+s)) for y in (max(0,b-s),b,min(1,b+s))]; m=min(c)
        if m[0]<d: d,a,b=m
        else: s/=2
    return d
for n in sys.argv[1:]:
    r=v.Res(open(f'{B}/save/{n}/{n}.RES','rb').read())
    for e in walk(r.items):
        P=[p for p in e['patches'] if p and p['kind']!=5]; out=[]
        for w in e['wires']:
            g=[gap(q,P) for s in w for q in v.seg_pts(s,3)]; out.append('-' if not g else '?' if None in g else '%.2g'%max(g))
        f=sorted({(p['kind'],p['geo'].get('flag',0),round(p['geo'].get('offset',0),3)) for p in P}); print('%-9s #%-3d kind, flag, offset %s'%(n,e['seq'],f),' gaps',*out)
