"""table.py FILE.dw - a table of the solids, in feet and inches: place, size along the piece, angle"""
import sys,math; sys.path.insert(0,sys.path[0]); from dwread import read
def fi(v):
    v=round(v*12*16)/16; s='-' if v<0 else ''; v=abs(v); a,b=divmod(v,12); w=int(b); f=b-w; t=''
    if f: n,d=int(round(f*16)),16
    while f and n%2==0: n//=2; d//=2
    if f: t=(f' {n}/{d}' if w else f'{n}/{d}'); w=w or ''
    return f"{s}{int(a)}'{w}{t}\"" if a else f'{s}{w}{t}"'
D=read(sys.argv[1]); P={i+1:p[0] for i,p in enumerate(D['phases'])}; n=0
for o in D['objects']:
    if o['kind']=='Group': continue
    n+=1; v=o['verts']; e=[math.dist(v[0],v[i]) for i in (1,3,4)]; m=[min(q[i] for q in v) for i in range(3)]; print(n,P[int(o['Phase'])] if 'Phase' in o else o.keys(),'|',', '.join(fi(x) for x in v[0]),'|',' x '.join(fi(x) for x in e),'|',o.get('UVW'),o.get('Mat'))
