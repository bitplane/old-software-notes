"""plan2.py [-v] - the film's timeline: which piece of the recording and of the voice goes where. Writes timeline.json
A cue: (first words of a piece of the voice or None, part, from, to, view, fastest speed, [arrows], [(words, view, arrows)...]). from == to is a still; its speed is then its least length.
The last list changes the view in the middle of a piece, without a pause in the voice."""
import json,wave,array,os,sys,re,itertools
R=os.path.expanduser('~/tmp/cad-3d-film/'); TAKE=json.load(open(R+'work/takes.json')); GAP=.45; INNER=.1
L={q.split('|')[1]:q.split('|')[2] for q in open(R+'plan/script.txt') if q[0]!='#'}; EV={k:dict(json.load(open(f'{R}rec/part{k}.json'))) for k in (1,2,3,4,5)}
def V(z,x,y): assert 0<=x<=640-1920//z and 0<=y<=400-1080//z,(z,x,y); return (z,x,y)
def E(k,n,d=0): return (k,EV[k][n]+d)
def Q(ph,a,b,v,mx=5,ar=(),sub=()): assert a[0]==b[0]; return (ph,a[0],a[1],b[1],v,mx,list(ar),list(sub))
def S(ph,a,v,ar=(),sub=(),least=.1): return Q(ph,a,a,v,least,ar,sub)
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
W=lambda s: sum(1+(c==',')*3+(c=='.')*5 for c in s)
def pieces(l):
    q,dur=quiet(l); t=L[l]; q=[g for g in q if g[0]>.2 and g[1]<dur-.15]; ks=[]; pos=0
    for c in C[l]:
        if c[0] is not None: k=t.index(c[0],pos); pos=k+1; ks.append(k)
    m=re.finditer(r'[.] (?=[A-Z])',t); al=sorted({k for k in ks if k}|{x.end() for x in m}); T=[W(t[:k])/W(t)*dur for k in al]
    best=min(itertools.combinations(range(len(q)),len(al)),key=lambda I:sum(abs((q[x][0]+q[x][1])/2-e)-2.5*min(q[x][1]-q[x][0],.4) for x,e in zip(I,T))) if al else ()
    at={k:round(max(q[x][0]+.01,q[x][1]-.05),3) for k,x in zip(al,best)}; at[0]=0.; at[len(t)]=dur
    def soft(k): lo=max(x for x in at if x<=k); hi=min(x for x in at if x>k); return at[lo]+(at[hi]-at[lo])*W(t[lo:k])/W(t[lo:hi])
    it=iter(ks); return [None if c[0] is None else at[next(it)] for c in C[l]],dur,soft
def build(show=False):
    t=.6; tl=[]; vo=[]
    for l in L:
        P,dur,soft=pieces(l); cu=C[l]; st=[x for x in P if x is not None]+[dur]; n=0; t0=t; sp=[]; assert st==sorted(st) and len(set(st))==len(st),(l,st)
        for i,(ph,k,r0,r1,vw,mx,ar,sub) in enumerate(cu):
            v=0
            if ph is not None: v=st[n+1]-st[n]; vo.append((l,st[n],st[n+1],round(t,3))); n+=1; v+=INNER if i+1<len(cu) and cu[i+1][0] is not None else GAP
            r=r1-r0; assert r>=0,(l,ph)
            if r==0: D=max(v,mx); q=0
            else: s=min(mx,max(1,r/v)) if v else mx; q=r/s; D=max(v,q); sp.append(round(s,1))
            cutsat=[(0,vw,ar,(k,r0))]+[(soft(L[l].index(w,0))-st[n-1],a,b,src) for w,a,b,src in sub]+[(D,None,None,None)]
            for (x,a,b,src),(y,*_) in zip(cutsat,cutsat[1:]):
                assert y>x,(l,ph,x,y)
                if r==0: tl.append((*src,src[1],t+x,t+y,a,b)); continue
                for u0,u1 in ((x,min(y,q)),(max(x,q),y)):
                    if u1>u0+1e-6: tl.append((k,r0+(r*u0/q if q else 0) if u0<q else r1,r0+r*u1/q if q and u1<=q else r1,t+u0,t+u1,a,b))
            t+=D
        if show: print(l,'%d:%04.1f'%divmod(t0,60),'%.1f'%(t-t0),'voice %.1f'%dur,[round(x,2) for x in st],'speeds',sp)
    e=t+2.5; tl[-1]=tl[-1][:4]+(e,)+tl[-1][5:]; tl[0]=tl[0][:3]+(0,)+tl[0][4:]; tl.append((0,0,0,e,e+4,[3,0,0],[])); return tl,vo,e+4
if __name__=='__main__':
    tl,vo,T=build('-v' in sys.argv); json.dump(dict(tl=tl,voice=vo,length=T),open(R+'timeline.json','w')); print('length %d:%04.1f'%divmod(T,60))
    g=sorted(((round(q[3]-p[3]-p[2]+p[1],1),p[0],q[0]) for p,q in zip(vo,vo[1:])),reverse=True); print('longest gaps',g[:9])
