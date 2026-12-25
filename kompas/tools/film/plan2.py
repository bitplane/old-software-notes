"""plan2.py - the film's timeline: which piece of the recording and which piece of the voice goes where. Writes timeline.json
Each line has cues: (first words of a piece of the voice or None, from, to in the recording, view, fastest speed[, recording]). from == to is a still, and the speed is then its least length."""
import json,wave,array,os,sys,re,itertools
R=os.path.expanduser('~/tmp/kompas-film/'); TAKE=json.load(open(R+'work/takes.json')); GAP=.45; INNER=.1
L={q.split('|')[1]:q.split('|')[2] for q in open(R+'plan/script.txt') if q[0]!='#'}; MORE={q.split('|')[1]:float(q.split('|')[3]) for q in open(R+'plan/script.txt') if q[0]!='#'}
MORE.update(f2=.9,g4=1.0,i1=.9)                     # air after these
T0={n:float(open(R+f'rec/{n}.t0').read()) for n in ('main','spin')}
EV=[[a-T0[n],b-T0[n],s,w] for n in ('main','spin') for a,b,s,w in map(json.loads,open(R+f'rec/{n}.ev')) if w!='turn']
TURN={s:(a-T0['spin']+.35,b-T0['spin']-.9) for a,b,s,w in map(json.loads,open(R+'rec/spin.ev')) if w=='turn'}
def ev(s): m=[e for e in EV if e[2]==s]; assert m,s; return m
def B(s,d=0): return ev(s)[0][0]+d
def E(s,d=0): return ev(s)[-1][1]+d
def A(s,what,n=0,end=False,d=0):                    # when the n-th movement that starts with WHAT in a step begins (or ends), moved by d
    m=[e for e in ev(s) if e[3].startswith(what)]; assert len(m)>n,(s,what,n); return m[n][1 if end else 0]+d
def V(w,x,y): h=w*9/16; assert ((0<=x and x+w<=1026) or w>1026) and 48<=y and y+h<=792.5,(w,x,y); return (w,x,y)
def Z(cx,cy,w=352): h=w*9/16; return V(w,min(max(0,cx-w/2),1026-w),min(max(48,cy-h/2),792-h))
F,TOP,LOW=V(1024,0,126),V(1024,0,48),V(1184,-80,126)
exec(open(R+'cues.py').read())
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
        if c[0] not in (None,'*pair'): k=t.index(c[0],pos); pos=k+1; ks.append(k)
    m=re.finditer(r'[.?] (?=[A-Z])',t); al=sorted({k for k in ks if k}|{x.end() for x in m}); T=[w(t[:k])/w(t)*dur for k in al]
    best=min(itertools.combinations(range(len(q)),len(al)),key=lambda I:sum(abs((q[x][0]+q[x][1])/2-e)-2.5*min(q[x][1]-q[x][0],.4) for x,e in zip(I,T))) if al else ()
    at={k:round(max(q[x][0]+.01,q[x][1]-.05),3) for k,x in zip(al,best)}; at[0]=0.; it=iter(ks)
    return [None if c[0] in (None,'*pair') else at[next(it)] for c in C[l]],dur
def least(r,mx): return r/mx if r else mx                       # shortest time a segment may take
def most(c,r): return 1e9 if r==0 else max(r,least(r,c[4])*1.25) if c[4]>=1 else least(r,c[4])*1.6
def build(show=False):
    """a cue without words belongs to the words before it: the pictures of such a group share the time of its voice, and only what doesn't fit adds silence"""
    t=.6; tl=[]; vo=[]
    for l in L:
        P,dur=pieces(l); cu=C[l]; st=[x for x in P if x is not None]+[dur]; n=0; t0=t; assert st==sorted(st) and len(set(st))==len(st),(l,st); sp=[]; G=[]
        for c in cu:
            if c[0]=='*pair': G.append(['*pair']); continue
            if c[0] is not None or not G: G.append([c])
            else: G[-1].append(c)
        for j,g in enumerate(G):
            if g[0]=='*pair': tl.append(('*pair',ct,c3,t,t+3,SEC)); t+=3; continue       # the first and the last section side by side
            v=0
            if g[0][0] is not None: v=st[n+1]-st[n]; vo.append((l,st[n],st[n+1],round(t,3))); n+=1; v+=GAP if j+1==len(G) or G[j+1][0]=='*pair' else INNER
            if j+1==len(G): v+=MORE[l]
            R_=[c[2]-c[1] for c in g]; assert min(R_)>=0,(l,g); m=[least(r,c[4]) for r,c in zip(R_,g)]; M=[most(c,r) for r,c in zip(R_,g)]; x=v-sum(m); D=m[:]
            if x>0:
                room=[p-q for p,q in zip(M,m)]; inf=[i for i,p in enumerate(room) if p>1e6]
                if inf: 
                    fin=sum(p for p in room if p<=1e6); f=min(1,x*.5/fin) if fin else 0
                    D=[q+(p*f if p<=1e6 else 0) for q,p in zip(m,room)]; rest=v-sum(D); D=[q+(rest/len(inf) if i in inf else 0) for i,q in enumerate(D)]
                else: f=min(1,x/sum(room)) if sum(room) else 0; D=[q+p*f for q,p in zip(m,room)]
            for i,(c,r,d) in enumerate(zip(g,R_,D)):
                src=c[5] if len(c)>5 else 'main'; tl.append((src,c[1],c[2],t,t+d,c[3])); t+=d
                if r: sp.append(round(r/d,1))
            if v>sum(D)+1e-6: tl.append((src,c[2],c[2],t,t+v-sum(D),c[3])); t+=v-sum(D)
        if show: print(l,'%d:%04.1f'%divmod(t0,60),'%.1f'%(t-t0),'voice %.1f'%dur,[round(x,2) for x in st],'speeds',sp)
    e=t+1; tl[-1]=tl[-1][:4]+(e,)+tl[-1][5:]; tl[0]=tl[0][:3]+(0,)+tl[0][4:]; tl.append(('*card',0,0,e,e+4,F)); return tl,vo,e+4
if __name__=='__main__':
    tl,vo,T=build('-v' in sys.argv); json.dump(dict(tl=tl,voice=vo,length=T),open(R+'timeline.json','w')); print('length %d:%04.1f'%divmod(T,60))
    g=sorted(((round(q[3]-p[3]-p[2]+p[1],1),p[0],q[0]) for p,q in zip(vo,vo[1:])),reverse=True); print('longest gaps',g[:9])
