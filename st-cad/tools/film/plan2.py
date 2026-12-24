"""plan2.py - the film's timeline: which piece of the recording and which piece of the voice goes where. Writes timeline.json
Each line has cues: (first words of a piece of the voice or None, seconds into the line's recording, fastest speed allowed)."""
import json,wave,array,os,sys,re,itertools
R=os.path.expanduser('~/tmp/st-cad-film/'); TAKE=json.load(open(R+'work/takes.json')); JOINT=json.load(open(R+'takes/joints.json')); HAND=dict(f1={'Then Alt':3.98},h2={'Each one':6.6}); FAST=2.4; GAP=.45; INNER=.12
L={q.split('|')[1]:q.split('|')[2] for q in open(R+'plan/script.txt') if q[0]!='#'}; SC=json.load(open(R+'rec/film1.json')); REC={k:(a,b) for (k,a),(_,b) in zip(SC,SC[1:])}; REC['g3']=(REC['g3'][0],REC['g4'][1]); T=1.12
C=dict(
a2=[('This',0)],
a3=[("It's",0),('If you',2.6),("That's",4.45)],
b1=[('Datei',0),('Say',2.4),('That',3.95)],
b2=[('Now',0),('The first',3.2),('Then Maß',5.7),('One to',6.8),('From here',8.2)],
b3=[('Next',0),('Fang',3.2),('Set it',4.6)],
c1=[('The cap',0),('Return brings',0),('Take the',1.0)],
c2=[('Linienzug',0),('This is',5.5),('The right',8.0)],
c3=[('A tank',0),('The second',0),('Runden',1.9),('L is',4.3),('Then touch',5.8)],
c4=[('Once',0)],
c5=[('The tubes',0),("They're",8.7),('Run them',12.5)],
c6=[('Trimmen',0),('Click the',3.0)],
c7=[('Next',0),('and a plate',7.0)],
c8=[('Bogen',0),('For the',1.7),('The two',4.8)],
c9=[('A collar',0),('then the',9.2),('and the rim',16.4)],
d1=[('To mark',0,T),('Fenster',2.0,T),('It takes',3.9,T),('The right',5.7,T)],
d2=[('Alt',0,T),('Click',.9,T),('It asks',2.6,T),('Nein',3.3,T)],
d3=[('What you',0),('Then rub',3.5),("It's done",8.4)],
e1=[('Put a',0),('The fourth',0),('Pick',2.0),('Those',4.6),('A filled',6.6)],
e2=[('Weak',0),('Then a',3.0)],
e3=[('The flame',0),('For a point',16.3)],
e4=[('A bit',0),('Then Control',14.0),('Pick two',14.8),("That's what",17.6),('Zoom',19.3)],
f1=[('The heat',0),('Draw one',5.0),('Then Alt',14.6),('Four more',17.0)],
f2=[('A round',0),('The wire',9.8),('A black',19.8),('and a little',27.2)],
g1=[('From the side',0),('Konz',0),('Click once',5.3)],
g2=[('One hole',0),('Alt and R',14.5,T),('Click the',15.6,T),('Type a',16.6,T),('Twelve',18.5,T),(None,20.9)],
g3=[('One air',0),("It's Alt",15.4),('That makes',19.7),('Then the',25.4)],
h1=[('The tank',0),('Half of',0),('Mark the',4.0),('The rest',10.4),('It only',11.6)],
h2=[('Alt',0),('It finds',3.5),('Keep the',5.0),('Each one',6.4)],
i1=[('The sizes',0),('Neu',4.2),('Give it',5.6)],
i2=[('A ring',0),('The third',8.3),('Click the',10.6),('Sixty',17.3)],
i3=[(None,0),('The rim',4.0),('The round',14.0)],
i4=[('Then the',0),('The top',4.2),('Thirty',8.2)],
i5=[('Letters',0),('On my',1.9),('The shop',7.6)],
j1=[('Datei',0),("That's what",3.1),('More than',5.4),(None,5.8)],
j2=[('Sichern',0),("Don't",2.6),('Twice',3.9),('Both',6.5)],
j3=[('The layer',0),('Pick it',4.0),('It warns',6.4),("That's",7.4),(None,9.0,1.0),(None,12.8),('Ein',17.4)])
def voice(l):
    with wave.open(f'{R}takes/{TAKE[l]}.wav') as w: r=w.getframerate(); return r,array.array('h',w.readframes(w.getnframes()))
def quiet(l):          # the pauses in a take: (from, to)
    r,d=voice(l); n=int(.01*r); q=[max(map(abs,d[i:i+n]))<260 for i in range(0,len(d)-n,n)]; out=[]; s=None
    for i,x in enumerate(q+[False]):
        if x and s is None: s=i
        if not x and s is not None:
            if i-s>=4: out.append((s*.01,i*.01))
            s=None
    return out,len(d)/r
def pieces(l):         # the voice of a line cut at pauses: every sentence end, and every cue, gets a pause of its own, in order
    q,dur=quiet(l); t=L[l]; w=lambda s: sum(1+(c==',')*3+(c=='.')*5 for c in s); q=[g for g in q if g[0]>.2 and g[1]<dur-.15]
    ks=[]; pos=0
    for c in C[l]:
        if c[0] is not None: k=t.index(c[0],pos); pos=k+1; ks.append(k)
    if '.p.' in TAKE[l]: st=[m.end() for m in re.finditer(r', ' if l=='c9' else r'[.] (?=[A-Z])',t)]; at=dict(zip([0]+st,JOINT[TAKE[l]])); it=iter(ks); return [None if c[0] is None else at[next(it)] for c in C[l]],dur
    m=re.finditer(r'[.] (?=[A-Z])',t); al=sorted({k for k in ks if k}|{x.end() for x in m}); E=[w(t[:k])/w(t)*dur for k in al]
    best=min(itertools.combinations(range(len(q)),len(al)),key=lambda I:sum(abs((q[x][0]+q[x][1])/2-e)-2.5*min(q[x][1]-q[x][0],.4) for x,e in zip(I,E)))
    hand=HAND.get(l,{})
    at={k:round(max(q[x][0]+.01,q[x][1]-.05),3) for k,x in zip(al,best)}; at[0]=0.; at.update({t.index(x):y for x,y in hand.items()}); it=iter(ks)
    return [None if c[0] is None else at[next(it)] for c in C[l]],dur
def build(show=False):
    t=.6; tl=[]; vo=[]; _,d=quiet('a1'); vo.append(('a1',0,d,t)); t+=d+.45; tl.append(('*sheet',0,0,0,t))
    for l in L:
        if l not in C: continue
        a,b=REC[l]; P,dur=pieces(l); cu=C[l]; st=[x for x in P if x is not None]+[dur]; n=0; t0=t; assert st==sorted(st) and len(set(st))==len(st),(l,st)
        for i,c in enumerate(cu):
            r0=a+c[1]; r1=a+cu[i+1][1] if i+1<len(cu) else b; mx=c[2] if len(c)>2 else FAST; last=i+1==len(cu)
            v=0
            if c[0] is not None: v=st[n+1]-st[n]; vo.append((l,st[n],st[n+1],round(t,3))); n+=1; v+=GAP if last else INNER
            r=r1-r0; s=min(mx,max(1,r/v)) if v else mx; D=max(v,r/s)
            if r>0: tl.append(('film1',r0,r1,t,t+r/s))
            if D>r/s+1e-6: tl.append(('film1',r1-.001,r1-.001,t+r/s,t+D))
            t+=D
        if show: print(l,'%d:%04.1f'%divmod(t0,60),'%.1f'%(t-t0),[round(x,2) for x in st])
    for l in ('j4','j5'): _,d=quiet(l); vo.append((l,0,d,t)); t+=d+.5
    e=t+4.5; tl.append(('*sheet',0,0,vo[-3][3]+vo[-3][2]-vo[-3][1]+GAP if 0 else tl[-1][4],e)); tl.append(('*card',0,0,e,e+4)); return tl,vo,e+4
if __name__=='__main__':
    tl,vo,E=build('-v' in sys.argv); json.dump(dict(tl=tl,voice=vo,length=E),open(R+'timeline.json','w')); print('length %d:%04.1f'%divmod(E,60))
    g=sorted(((round(q[3]-p[3]-p[2]+p[1],1),p[0],q[0]) for p,q in zip(vo,vo[1:])),reverse=True); print('longest gaps',g[:9])
