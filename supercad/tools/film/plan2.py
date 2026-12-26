"""plan2.py - the film's timeline: which piece of the recording and which piece of the voice goes where. Writes timeline.json
Each line has cues: (first words of a piece of the voice or None, from, to in the recording, view, fastest speed). from == to is a still."""
import json,wave,array,os,sys,re,itertools
R=os.path.expanduser('~/tmp/supercad-film/'); TAKE=json.load(open(R+'work/takes.json')); JOINT=json.load(open(R+'takes/joints.json')); GAP=.45; INNER=.1
L={q.split('|')[1]:q.split('|')[2] for q in open(R+'plan/script.txt') if q[0]!='#'}; EV=json.load(open(R+'rec/film2.json'))
END={c[4:].replace('_',' '):a for a,b,c in EV if c.startswith('s:h_') and c not in ('s:h_name','s:h_pointer_left')}; N=list(END); BEG={n:(END[N[i-1]] if i else 0) for i,n in enumerate(N)}
def A(step,what,n=0,end=False,d=0):         # when the n-th movement that starts with WHAT in a step begins (or ends), moved by d
    m=[(a,b) for a,b,c in EV if BEG[step]-.001<=a<END[step] and c.startswith(what)]; return m[n][1 if end else 0]+d
B=BEG.get; E=END.get; F=(2.7,0,0)
def V(z,x,y): assert 0<=x<=640-1920//z and 0<=y<=400-1080//z,(z,x,y); return (z,x,y)
exec(open(R+'cues.py').read())
DROP=[]                                     # choosing a tool again: from the double click on an empty place until the box has gone
for s_ in N:
    if s_ in ('stools','round table'): continue
    m=[(a,b,c) for a,b,c in EV if BEG[s_]-.001<=a<END[s_]]
    for i,(a,b,c) in enumerate(m):
        if c in ('d:606,143','d:600,340'):
            k=next(j for j in range(i,len(m)) if m[j][2]=='k:Return'); DROP.append((a,m[k][1]+.45))
def parts(a,b):
    o=[]
    for x,y in DROP:
        if y<=a or x>=b: continue
        if x>a: o.append((a,x))
        a=max(a,y)
    if b>a+.02: o.append((a,b))
    return o
def voice(l):
    with wave.open(f'{R}takes/{TAKE[l]}.wav') as w: r=w.getframerate(); return r,array.array('h',w.readframes(w.getnframes()))
def quiet(l):
    r,d=voice(l); n=int(.01*r); q=[max(map(abs,d[i:i+n]))<260 for i in range(0,len(d)-n,n)]; out=[]; s=None
    for i,x in enumerate(q+[False]):
        if x and s is None: s=i
        if not x and s is not None:
            if i-s>=3: out.append((s*.01,i*.01))
            s=None
    return out,len(d)/r
def pieces(l):
    q,dur=quiet(l); t=L[l]; w=lambda s: sum(1+(c==',')*3+(c=='.')*5 for c in s); q=[g for g in q if g[0]>.2 and g[1]<dur-.15]; ks=[]; pos=0
    for c in C[l]:
        if c[0] is not None: k=t.index(c[0],pos); pos=k+1; ks.append(k)
    if TAKE[l] in JOINT: assert len(JOINT[TAKE[l]])==len(ks); it=iter(JOINT[TAKE[l]]); return [None if c[0] is None else next(it) for c in C[l]],dur
    m=re.finditer(r'[.] (?=[A-Z])',t); al=sorted({k for k in ks if k}|{x.end() for x in m}); T=[w(t[:k])/w(t)*dur for k in al]
    best=min(itertools.combinations(range(len(q)),len(al)),key=lambda I:sum(abs((q[x][0]+q[x][1])/2-e)-2.5*min(q[x][1]-q[x][0],.4) for x,e in zip(I,T))) if al else ()
    at={k:round(max(q[x][0]+.01,q[x][1]-.05),3) for k,x in zip(al,best)}; at[0]=0.; it=iter(ks)
    return [None if c[0] is None else at[next(it)] for c in C[l]],dur
def build(show=False):
    t=.6; tl=[]; vo=[]
    for l in L:
        P,dur=pieces(l); cu=C[l]; st=[x for x in P if x is not None]+[dur]; n=0; t0=t; assert st==sorted(st) and len(set(st))==len(st),(l,st); sp=[]
        for i,(ph,r0,r1,vw,mx) in enumerate(cu):
            v=0
            if ph is not None: v=st[n+1]-st[n]; vo.append((l,st[n],st[n+1],round(t,3))); n+=1; v+=INNER if i+1<len(cu) and cu[i+1][0] is not None else GAP
            if r0=='*': r=0; D=max(v,r1); tl.append(('*sheet',0,0,t,t+D,vw))
            else:
                assert r1>=r0,(l,ph,r0,r1); G=parts(r0,r1) if r1>r0 else []; r=sum(y-x for x,y in G)
                if r==0: D=max(v,mx)                                  # a still: mx is its least length
                else: D=max(v,r/mx)
                s=min(mx,max(1,r/v)) if v and r else mx; q=r/s if r else 0
                u=t
                for x,y in G: tl.append(('film',x,y,u,u+(y-x)/s,vw)); u+=(y-x)/s
                if r>0: sp.append(round(s,1)); r1=G[-1][1]
                if D>q+1e-6: tl.append(('film',max(r0,r1-.001),max(r0,r1-.001),t+q,t+D,vw))
            t+=D
        if show: print(l,'%d:%04.1f'%divmod(t0,60),'%.1f'%(t-t0),'voice %.1f'%dur,[round(x,2) for x in st],'speeds',sp)
    e=t+3.5; tl[-1]=tl[-1][:4]+(e,)+tl[-1][5:]; tl[0]=tl[0][:3]+(0,)+tl[0][4:]; tl.append(('*card',0,0,e,e+4,F)); return tl,vo,e+4
if __name__=='__main__':
    tl,vo,T=build('-v' in sys.argv); json.dump(dict(tl=tl,voice=vo,length=T),open(R+'timeline.json','w')); print('length %d:%04.1f'%divmod(T,60))
    g=sorted(((round(q[3]-p[3]-p[2]+p[1],1),p[0],q[0]) for p,q in zip(vo,vo[1:])),reverse=True); print('longest gaps',g[:9])
