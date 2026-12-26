"""plan.py [-v] - the film's timeline: which piece of which recording and which piece of the voice goes where. Reads cues.py, writes timeline.json.
A cue is (first words of a piece of the voice or None, recording, from, to, view, how). from == to is a still.
how: a number is the fastest speed; the piece is stretched to the time of its words, never slower than it was, and then its last picture stays. 'true' plays at 1 from FROM for as long as the words take.
('for',s) gives a cue a fixed length of s seconds. Cues without words share the time of the words before them."""
import json,wave,array,os,sys,re,itertools
R=os.path.expanduser('~/tmp/freecad-1-film/'); TAKE=json.load(open(R+'work/takes.json')); GAP=.45
Q=[q.rstrip('\n').split('|') for q in open(R+'plan/script.txt') if q[0]!='#']; L={q[1]:q[2] for q in Q}; MORE={q[1]:float(q[3]) for q in Q}; CH={q[1]:q[0] for q in Q}
T0={n:float(open(R+f'rec/{n}.t0').read()) for n in ('main','near','flip','num') if os.path.exists(R+f'rec/{n}.t0')}
EV={n:[[a-T0[n],b-T0[n],s,w] for a,b,s,w in map(json.loads,open(R+f'rec/{n}.ev'))] for n in T0}
def ev(s,src='main'): m=[e for e in EV[src] if e[2]==s]; assert m,s; return m
def B(s,d=0,src='main'): return ev(s,src)[0][0]+d
def E(s,d=0,src='main'): return ev(s,src)[-1][1]+d
def A(s,what,n=0,end=False,d=0,src='main'):          # when the n-th word that starts with WHAT in a step begins (or ends), moved by d
    m=[e for e in ev(s,src) if e[3].startswith(what)]; assert len(m)>abs(n)-(n<0),(s,what,n,[e[3] for e in ev(s,src)]); return m[n][1 if end else 0]+d
def V(w,x,y): h=w*9/16; assert x>=2 and x+w<=1440 and y>=2 and y+h<=810,(w,x,y,h); return (w,x,y)
def Z(cx,cy,w): h=w*9/16; return V(w,min(max(2,cx-w/2),1440-w),min(max(2,cy-h/2),809.5-h))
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
def pieces(l):                                       # where in the take each cue's first words begin
    q,dur=quiet(l); t=L[l]; w=lambda s: sum(1+(c==',')*3+(c=='.')*5 for c in s); q=[g for g in q if g[0]>.25 and g[1]<dur-.15]; ks=[]; pos=0
    for c in C[l]:
        if c[0] is not None: k=t.index(c[0],pos); pos=k+1; ks.append(k)
    m=re.finditer(r'[.?] (?=[A-Z])',t); al=sorted({k for k in ks if k}|{x.end() for x in m}); T=[w(t[:k])/w(t)*dur for k in al]
    best=min(itertools.combinations(range(len(q)),len(al)),key=lambda I:sum(abs((q[x][0]+q[x][1])/2-e)-2.5*min(q[x][1]-q[x][0],.4) for x,e in zip(I,T))) if al else ()
    at={k:round(max(q[x][0]+.01,q[x][1]-.05),3) for k,x in zip(al,best)}; at[0]=0.; return [at[k] for k in ks],dur
def build(show=False):
    t=.6; tl=[]; vo=[]; AT={}                      # AT: how far each round has been played, for 'true' with None: go on from there
    for l in L:
        st,dur=pieces(l); st.append(dur); assert st==sorted(st) and st[0]==0,(l,st); G=[]; t0=t; note=[]
        for c in C[l]: G.append([c]) if c[0] is not None else G[-1].append(c)
        for j,g in enumerate(G):
            last=j+1==len(G); v=st[j+1]-st[j]+((GAP+MORE[l]) if last else 0); vo.append((l,st[j],st[j+1],round(t,3)))
            how=[c[5] for c in g]; r=[c[3]-(c[2] or 0) for c in g]; assert min(r)>=0,(l,g); fix=[h[1] if isinstance(h,tuple) else None for h in how]; free=v-sum(f for f in fix if f)
            least=[f if f else (x/h if x and h!='true' else 0.) for f,x,h in zip(fix,r,how)]; want=sum(m for m,f in zip(least,fix) if not f)
            if want>free+1e-6: note.append('%.1f s of silence added'%(want-free)); free=want
            open_=[i for i,(f,x,h) in enumerate(zip(fix,r,how)) if not f and (x==0 or h=='true')]; D=[f or 0 for f in fix]; mov=[i for i in range(len(g)) if not fix[i] and i not in open_]
            if mov:
                s=sum(r[i] for i in mov); room=free if not open_ else max(want,min(free*.7,s))
                k=max(0,min(1,(room-want)/max(1e-9,s-want)))              # between the fastest and the true speed
                for i in mov: D[i]=least[i]+(r[i]-least[i])*k
            rest=free-sum(D[i] for i in mov)
            for i in open_: D[i]=rest/len(open_)
            for i,c in enumerate(g):
                a,b=c[2],c[3]; d=D[i]
                if c[5]=='true': a=AT.get(c[1],0) if a is None else a; b=a+d; AT[c[1]]=b; assert b<=c[3]+.02,(l,'too short',b,c[3])
                tl.append((c[1],round(a,3),round(b,3),round(t,3),round(t+d,3),c[4])); t+=d
                if b>a: note.append('x%.2f'%((b-a)/d))
                else: note.append('still %.1f'%d)
            if not open_ and rest>1e-3: tl.append((g[-1][1],round(g[-1][3],3),round(g[-1][3],3),round(t,3),round(t+rest,3),g[-1][4])); t+=rest; note.append('stays %.1f'%rest)
        if show: print(l,'%d:%04.1f'%divmod(t0,60),'%.1f'%(t-t0),[round(x,2) for x in st],*note)
    e=t+.6; s=tl[-1]; tl[-1]=(s[0],s[1],s[2]+(e-s[4] if s[2]>s[1] else 0),s[3],e,s[5]); s=tl[0]; tl[0]=(s[0],s[1],s[2],0,s[4],s[5]); tl.append(('*card',0,0,e,e+4,F)); return tl,vo,e+4
F=V(1434,2,2)
if __name__=='__main__':
    exec(open(R+'cues.py').read()); tl,vo,T=build('-v' in sys.argv); json.dump(dict(tl=tl,voice=vo,length=T),open(R+'timeline.json','w')); print('length %d:%04.1f'%divmod(T,60))
    print('longest gaps',sorted(((round(q[3]-p[3]-p[2]+p[1],1),p[0],q[0]) for p,q in zip(vo,vo[1:])),reverse=True)[:9])
