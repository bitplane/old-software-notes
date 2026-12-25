#!/usr/bin/env python3
"""sheetlightning.py - reads the designs of Sheet Lightning (.GRD, .GRP) and its parameter lists (.PAR), to the last line.

  sheetlightning.py FILE...              one line about each file, or what is wrong with it
  sheetlightning.py -l FILE              lists what is in it
  sheetlightning.py -p FILE OUT.png      draws the wires, as the program shows them before a cut
  sheetlightning.py -c FILE OUT.png      the same with straight pipes and cones cut where they meet
  sheetlightning.py -f FILE              corners of the flat patterns: pipes and cones cut where they meet, pieces with corners uncut
"""
import math,sys
STAR='*'
class Bad(Exception): pass
KINDS={1:'pipe',2:'cone',3:'regular',5:'rectangle',6:'adapter',8:'oval',9:'rectangle with a root radius'}
LINKS={2:'crosses',3:'joined at the end to',4:'tees off',5:'carries the tee'}

class Lines:
    def __init__(s,path):
        raw=open(path,'rb').read()
        if raw[-1:]==b'\x1a': raw=raw[:-1]
        if not raw.endswith(b'\r\n'): raise Bad('does not end with a new line')
        s.L=raw.decode('cp437').split('\r\n')[:-1]; s.n=0
    def text(s):
        if s.n>=len(s.L): raise Bad('ends too early')
        s.n+=1; return s.L[s.n-1]
    def real(s):
        t=s.text()
        try: return float(t)
        except ValueError: raise Bad(f'line {s.n}: number wanted, {t!r} found')
    def whole(s):
        t=s.text()
        try: return int(t)
        except ValueError: raise Bad(f'line {s.n}: whole number wanted, {t!r} found')
    def unused(s,n):
        for _ in range(n):
            t=s.text()
            if t.strip()!=STAR: raise Bad(f'line {s.n}: star wanted, {t!r} found')
    def want(s,what,ok):
        if not ok: raise Bad(f'line {s.n}: {what} not known, {s.L[s.n-1]!r}')

def read(path):
    f=Lines(path)
    f.text(); f.want('signature',f.L[0]=='GRD')
    d=dict(version=float(f.text()),room=[f.real() for _ in range(3)],parts=[],state=[],sheet=[])
    for _ in range(f.whole()):
        p=dict(id=f.whole(),name=f.text(),kind=f.whole()); f.want('kind of piece',p['kind'] in KINDS)
        p['D']=[f.real(),f.real()]; p['sides']=f.whole(); p['seam']=f.real()
        p['P']=[[f.real() for _ in range(3)] for _ in range(3)]
        a=[float(x) for x in f.text().split()]; f.want('range of angles',len(a)==3 and a[0]==0 and abs(a[1]-2*math.pi)<1e-9); p['step']=a[2]
        p['colour']=[f.whole(),f.whole(),f.whole()]; p['flags']=[f.whole(),f.whole(),f.whole()]
        f.want('flags',all(x in(0,1) for x in p['flags'])); f.unused(8)
        if p['flags'][0]:
            n=f.whole(); f.want('number of corners',n==4)
            p['root']=[f.text().strip(),f.text().strip()]; r=[f.text().strip(),f.text().strip()]; f.unused(2)
            p['round']=[None if x==STAR else float(x) for x in r]; p['corners']=[]
            for _ in range(n+1):
                p['corners'].append((f.real(),f.real())); one=(f.real(),f.real()); f.want('scale of a corner',one==(1,1)); f.unused(4)
        if d['version']>=2.3:
            m=[f.real() for _ in range(7)]; f.want('matching',m[2]==0 and m[3] in(1,2) and m[4:]==[0,1,1]); p['matched']=[int(m[0]),int(m[1])]; p['m4']=int(m[3])
        p['links']=[]
        for place in(0,1,2):
            for _ in range(f.whole()):
                k,o,e=f.whole(),f.whole(),f.whole(); at,z=f.real(),f.real(); f.want('link',k in LINKS and e in(0,1,2) and z==0); f.unused(4)
                p['links'].append(dict(place=place,kind=k,other=o,end=e,at=at))
        f.want('end of a piece',f.text()==''); d['parts'].append(p)
    for p in d['parts']: d['state'].append(f.whole()); f.want('state',d['state'][-1] in(1,2,3,4)); f.unused(4)
    f.unused(8)
    for _ in range(f.whole()):
        v=[f.real() for _ in range(12)]; f.unused(8)
        d['sheet'].append(dict(piece=int(v[0]),section=int(v[1]),x=v[2],y=v[3],turn=v[4],a=v[5],b=v[6]))
    if f.n!=len(f.L): raise Bad(f'{len(f.L)-f.n} lines left over')
    d['lines']=f.n; return d

def read_par(path):
    L=open(path,encoding='cp437',newline='').read().split('\r\n')
    if L[-1]=='': L.pop()
    if not L or not L[0].startswith('Title:'): raise Bad('no title')
    g=[]
    for n,l in enumerate(L[1:],2):
        if l=='': continue
        k,_,v=l.partition(':')
        if k=='Group': g.append((v,[]))
        elif k=='Field' and g: g[-1][1].append(v)
        else: raise Bad(f'line {n}: {l!r}')
    return dict(title=L[0][6:],groups=g)

# ---- shape -----------------------------------------------------------------
def sub(a,b): return [x-y for x,y in zip(a,b)]
def add(a,b,k=1): return [x+k*y for x,y in zip(a,b)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def size(a): return math.sqrt(dot(a,a))
def unit(a): n=size(a); return [x/n for x in a]
def frame(p):
    "axis, up and side of a piece, side being to the left when looking along the axis. Up is z, seen along the axis. An upright piece counts as leaning a little towards x"
    a=unit(sub(p['P'][1],p['P'][0])); z=[0,0,1]
    u=sub(z,[dot(a,z)*x for x in a])
    u=[-1 if a[2]>0 else 1,0,0] if size(u)<1e-6 else unit(u)
    return a,u,cross(u,a)
def section(p,e):
    """the outline of end e (0 or 1), as (up, side) for each ruling. Ruling n of one end belongs to ruling n of the other.
    With corners: from the middle of the top, half a flat, a corner, half a flat to the middle of the side, and so on."""
    R=p['D'][e]/2
    if not p['flags'][0]:
        if not p['sides']: n=max(3,round(2*math.pi/p['step'])); return [(R*math.cos(p['seam']+2*math.pi*j/n),R*math.sin(p['seam']+2*math.pi*j/n)) for j in range(n)]
        h=math.pi/p['sides']; q=[]      # flat side on top. Each flat is divided by angle, step by step from its first corner
        w=[0]+[x for x in(-h+j*p['step'] for j in range(int(2*h/p['step']-1e-9)+1)) if x>1e-9]+[h]
        for k in range(p['sides']+1):
            t=p['seam']+2*h*k; f=w if k==0 else [-h+j*p['step'] for j in range(int(2*h/p['step']-1e-9)+1)]+[h]
            if k==p['sides']: f=[x for x in f if x<-1e-9]
            q+=[(R*math.cos(h)*(math.cos(t)-math.tan(x)*math.sin(t)),R*math.cos(h)*(math.sin(t)+math.tan(x)*math.cos(t))) for x in f]
        return q
    r=p['round'][e]*R; q=math.pi/2; n=max(1,round(q/p['step'])); m=n//2; out=[]
    c=[((R-r)*math.cos(p['corners'][k][e]),(R-r)*math.sin(p['corners'][k][e])) for k in range(1,5)]
    for k in range(4):
        a,b=c[k-1],c[k]; t=k*q; out_=(math.cos(t),math.sin(t))
        mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
        half=((b[0]-a[0])/2,(b[1]-a[1])/2)
        flat=[math.tan(j*p['step']) for j in range(m)]+[1]
        def at(x): return (mid[0]+half[0]*x+r*out_[0],mid[1]+half[1]*x+r*out_[1])
        def corner(k,t0): return [(c[k][0]+r*math.cos(t0+j*q/n),c[k][1]+r*math.sin(t0+j*q/n)) for j in range(n+1)]
        out.append(((at(0)),[at(x) for x in flat[1:]],corner(k,t),[at(-x) for x in flat[:0:-1]]))
    pts=[]
    for k in range(4):
        pts.append(out[k][0]); pts+=out[k][1][:-1]; pts+=out[k][2]; pts+=out[(k+1)%4][3][1:]
    return pts
def ends(p):
    a,u,s=frame(p); q=[]
    for e,c in((0,p['P'][0]),(1,p['P'][2])): q.append([add(add(c,u,x),s,y) for x,y in section(p,e)])
    return q

def wire(p):
    A,B=ends(p); n=len(A); L=[]
    for q in(A,B): L+=[(q[i],q[(i+1)%n]) for i in range(n)]
    if p['sides'] and not p['flags'][0]:
        same=lambda P,i:math.dist(P[i],P[(i+1)%n])<1e-9
        return L+[(A[i],B[i]) for i in range(n) if i==0 or same(A,i)]
    k=len(A)//4 if p['flags'][0] else 0; m=(k-1-max(1,round(math.pi/2/p['step'])))//2 if k else 0   # flats are drawn without rulings, but for the seam
    return L+[(a,b) for i,(a,b) in enumerate(zip(A,B)) if not k or i==0 or m<i%k<k-m]

# ---- cuts and flat patterns, for straight pipes and cones -------------------
def rulings(p,n=None):
    "point at end 1 and at end 2 for each ruling, and once more for the first, so that both sides of the seam are there"
    A,B=ends(p); return [(A[i%len(A)],B[i%len(A)]) for i in range(len(A)+1)]
def inside(p):
    "f(x) < 0 inside the endless pipe or cone p, along with what is needed to cut a line with it"
    a,_,_=frame(p); L=size(sub(p['P'][1],p['P'][0])); k=(p['D'][1]-p['D'][0])/2/L; R=p['D'][0]/2; o=p['P'][0]
    def cut(A,B):
        "the places on the line A..B, as parts of its length, where it goes through p"
        d=sub(B,A); w=sub(A,o); wa,da=dot(w,a),dot(d,a)
        q2=dot(d,d)-da*da-k*k*da*da; q1=2*(dot(w,d)-wa*da-k*da*(R+k*wa)); q0=dot(w,w)-wa*wa-(R+k*wa)**2
        if abs(q2)<1e-12: return [-q0/q1] if abs(q1)>1e-12 else []
        D=q1*q1-4*q2*q0
        if D<-1e-6*abs(q1*q1): return []
        D=math.sqrt(max(0,D)); return sorted([(-q1-D)/2/q2,(-q1+D)/2/q2])
    return cut
def cutplane(p,q,ep,eq):
    "the plane where two equal ends meet: point and normal. ep, eq: 0 or 1, the ends"
    a=frame(p)[0]; b=frame(q)[0]
    if ep==0: a=[-x for x in a]      # both point towards the joint
    if eq==0: b=[-x for x in b]
    return p['P'][2] if ep else p['P'][0],sub(a,b)
def trimmed(d,p):
    "for each ruling the parts of its length that are left: [(from,to)...], 0 at end 1 and 1 at end 2"
    by={q['id']:q for q in d['parts']}; out=[]
    for A,B in rulings(p):
        lo,hi=0.0,1.0; holes=[]
        for l in p['links']:
            q=by[l['other']]
            if l['kind']==3:
                o,n=cutplane(p,q,l['place']-1,l['end']-1); m=dot(sub(B,A),n)
                if abs(m)<1e-9: continue
                t=dot(sub(o,A),n)/m
                if not p['D'][0]==p['D'][1]==q['D'][0]==q['D'][1]:      # cones: where the ruling really meets the other surface, near that plane
                    c=inside(q)(A,B)
                    if c: t=min(c,key=lambda x:abs(x-t))
                if l['place']==1: lo=t
                else: hi=t
            elif l['kind']==4:      # this piece ends on the side of the other
                c=inside(q)(A,B)
                if not c: raise Bad('a tee that is wider than what it stands on')
                if l['place']==1: lo=max(x for x in c if x<1) if len(c)>1 else c[0]
                else: hi=min(x for x in c if x>0) if len(c)>1 else c[0]
            elif l['kind']==5:      # the other one leaves a hole here
                c=inside(q)(A,B)
                if len(c)==2:
                    m=add(A,sub(B,A),(c[0]+c[1])/2); base=q['P'][0] if l['end']==1 else q['P'][2]; far=q['P'][2] if l['end']==1 else q['P'][0]
                    if dot(sub(m,base),sub(far,base))>-1e-9: holes.append(tuple(c))
        out.append((lo,hi,holes))
    return out
def flat(d,p):
    """where the points of a round piece go in the pattern: at(ruling number, part of the length) -> (x,y), and the size of a ruling.
    Width of a pipe is pi times its diameter. A cone is part of a ring around the origin."""
    n=len(rulings(p))-1; L=size(sub(p['P'][1],p['P'][0])); r,R=p['D'][0]/2,p['D'][1]/2; S=math.hypot(L,R-r)
    if abs(R-r)<1e-9: return (lambda i,t:(2*math.pi*r*i/n,t*L)),L
    f=2*math.pi*abs(R-r)/S      # angle of the whole pattern
    return (lambda i,t:(lambda q,w:(q*math.sin(w),q*math.cos(w)))((r+(R-r)*t)*S/abs(R-r),f*(i/n-.5))),S
def edge(points):
    return sum(math.dist(a,b) for a,b in zip(points,points[1:]))
def flat_sided(p):
    """pattern of a piece with corners, uncut: two lists of (x,y), for the outline of end 1 and of end 2.
    It's laid out in triangles between neighbouring rulings. A step round a corner counts as an arc, not as a chord."""
    T=rulings(p); k=(len(T)-1)//4; n=max(1,round(math.pi/2/p['step'])); m=(k-1-n)//2
    def step(e,i):
        c=i%k
        if m<c<=m+n: return p['round'][e]*p['D'][e]/2*math.pi/2/n
        return math.dist(T[i][e],T[i+1][e])
    def third(P,Q,a,b):     # the corner that is a from P and b from Q, on the right of P->Q
        c=math.dist(P,Q); x=(a*a-b*b+c*c)/2/c; y=math.sqrt(max(0,a*a-x*x)); ex=((Q[0]-P[0])/c,(Q[1]-P[1])/c)
        return P[0]+x*ex[0]+y*ex[1],P[1]+x*ex[1]-y*ex[0]
    A=[(0,0)]; B=[(0,math.dist(*T[0]))]
    for i in range(len(T)-1):
        d1=math.sqrt(math.dist(T[i][0],T[i+1][1])**2+step(0,i)*step(1,i)-math.dist(T[i][0],T[i+1][0])*math.dist(T[i][1],T[i+1][1])); B2=third(A[-1],B[-1],d1,step(1,i))
        A2=third(A[-1],B2,step(0,i),math.dist(*T[i+1])) if step(0,i)>1e-12 else A[-1]
        A.append(A2); B.append(B2)
    return A,B

# ---- command line ------------------------------------------------------------
def listing(path):
    d=read(path); n=lambda x:f'{x:g}'; print(f"{path}: version {d['version']}, room {' x '.join(map(n,d['room']))}")
    for p,st in zip(d['parts'],d['state']):
        a,b,c=p['P']; print(f"{p['id']} {KINDS[p['kind']]} {p['name']}".rstrip()+f": diameter {n(p['D'][0])} to {n(p['D'][1])}, from {', '.join(map(n,a))} to {', '.join(map(n,c))}, length {n(math.dist(a,b))}, seam {n(math.degrees(p['seam']))}, step {n(math.degrees(p['step']))}"+(' oblique' if p['flags'][2] else '')+(f", {p['sides']} sides" if p['sides'] and not p['flags'][0] else '')+(' (construction line)' if st==1 else ''))
        if p['flags'][0]:
            for e in(0,1):
                r=p['round'][e] or 0; t=p['corners'][1][e]; print(f"   end {e+1}: {n(p['D'][e]*((1-r)*math.sin(t)+r))} wide, {n(p['D'][e]*((1-r)*math.cos(t)+r))} high, corners {n(r*p['D'][e])} across")
        for l in p['links']: print(f"   {'side' if not l['place'] else 'end %d'%l['place']} {LINKS[l['kind']]} {l['other']}, {'side' if not l['end'] else 'end %d'%l['end']}, at {l['at']:g}")
    for s in d['sheet']: print(f"on the sheet: {'all' if not s['piece'] else 'piece %d'%s['piece']} at {n(s['x'])}, {n(s['y'])}, turned {n(math.degrees(s['turn']))}")
def picture(path,out,cut=False,W=900,H=700):
    "wires seen from the corner of the room, as in the program. Round pieces are cut where they meet, if cut is set"
    from PIL import Image,ImageDraw
    d=read(path); L=[]; COL={4:(190,20,20),3:(0,120,130),2:(20,120,40),14:(150,110,0),15:(60,60,60)}; X=lambda v:((v[1]-v[0])*.8783,(v[0]+v[1])*.5075-v[2])
    for p,st in zip(d['parts'],d['state']):
        c=COL.get(p['colour'][0],(0,0,0))
        if st==1: L.append((p['P'][0],p['P'][2],c)); continue
        if cut and not p['flags'][0] and not p['sides']:
            R=rulings(p); T=trimmed(d,p); at=lambda i,t:add(R[i][0],sub(R[i][1],R[i][0]),t)
            for i,(lo,hi,h) in enumerate(T):
                e=[lo]+[x for a,b in sorted(h) for x in(a,b)]+[hi]; L+=[(at(i,a),at(i,b),c) for a,b in zip(e[::2],e[1::2])]
                if i: L+=[(at(i-1,T[i-1][k]),at(i,T[i][k]),c) for k in(0,1)]
        else: L+=[(a,b,c) for a,b in wire(p)]
    if not L: raise Bad('nothing to draw')
    q=[X(v) for l in L for v in l[:2]]; x0,x1=min(v[0] for v in q),max(v[0] for v in q); y0,y1=min(v[1] for v in q),max(v[1] for v in q)
    k=min((W-40)/max(x1-x0,1e-9),(H-40)/max(y1-y0,1e-9)); im=Image.new('RGB',(W*2,H*2),'white'); g=ImageDraw.Draw(im)
    f=lambda v:tuple(2*(o+(a-(lo+hi)/2)*k) for a,lo,hi,o in zip(X(v),(x0,y0),(x1,y1),(W/2,H/2)))
    for a,b,c in L: g.line([f(a),f(b)],fill=c,width=3)
    im.resize((W,H),Image.LANCZOS).save(out)
def patterns(path):
    "for every round piece: (id, outline of end 1, outline of end 2)"
    d=read(path); q=[]
    for p in d['parts']:
        if p['flags'][0]: A,B=flat_sided(p)
        elif p['sides'] or p['flags'][2]: continue
        else: at,_=flat(d,p); T=trimmed(d,p); A=[at(i,t[0]) for i,t in enumerate(T)]; B=[at(i,t[1]) for i,t in enumerate(T)]
        q.append((p['id'],A,B))
    return q
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: sys.exit(__doc__)
    try:
        if a[0]=='-l': [listing(x) for x in a[1:]]
        elif a[0] in('-p','-c'): picture(a[1],a[2],a[0]=='-c')
        elif a[0]=='-f':
            for i,A,B in patterns(a[1]):
                print(f'piece {i}: end 1 {edge(A):.3f} long, end 2 {edge(B):.3f}')
                for e in(A,B): print('  ',' '.join(f'{x:.3f},{y:.3f}' for x,y in e))
        else:
            for x in a:
                try:
                    if x.upper().endswith('.PAR'): d=read_par(x); print(f"{x}: {d['title']!r}, {len(d['groups'])} groups, {sum(len(v) for _,v in d['groups'])} sizes")
                    else: d=read(x); print(f"{x}: version {d['version']}, {len(d['parts'])} pieces, {sum(len(p['links']) for p in d['parts'])//2} joints, {len(d['sheet'])} on the sheet, {d['lines']} lines")
                except Bad as e: print(f'{x}: {e}')
    except Bad as e: sys.exit(f'{a[-1]}: {e}')
