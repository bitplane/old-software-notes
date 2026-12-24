"""plan2.py - the film's timeline: which piece of the recording and which piece of the voice goes where. Writes timeline.json
Each line has cues: (first words of a piece of the voice or None, seconds into the line's recording, fastest speed allowed)."""
import json,wave,array,os,sys,re,itertools
R=os.path.expanduser('~/tmp/cadkey-film/'); TAKE=json.load(open(R+'work/takes.json')); HAND={}; FAST=2.5; GAP=.45; INNER=.12
L={q.split('|')[1]:q.split('|')[2] for q in open(R+'plan/script.txt') if q[0]!='#'}; SC=json.load(open(R+'rec/film1.json'))['marks']; REC={k:(a,b) for (k,a),(_,b) in zip(SC,SC[1:])}; T=1.12
C=dict(
a3=[('This',0),('I saved',0,T)],
b1=[('The menu',0),('After',0),('One, one',0,T),("That's",2.0,T),('Alt and',3.4,T)],
b2=[('Start',0),('One, three',0,T),('Type',.5,T),('Thirty',2.3,T)],
b3=[('A cover',0),('Draw',0,T),('Four',3.2,T),('Five',5.8,T)],
b4=[("That's",0),('Six',0),('Alt and',0,T),('But do',.8,T)],
b5=[('The foot',0),('The left',3.0)],
b6=[('The neck',0),("That's",0),('Click',.6,T)],
c1=[('The view',0),('This is',3.0)],
c2=[('One',0,T),('Ten',.6,T),('Then',1.3,1.3)],
c3=[('Now',0),('Every',12.0),('Control',19.6)],
c4=[('Edges',0),('Alt and T',0,1.3),('Alt and X',.8,1.3),('Control',1.65)],
c5=[('Four',0,T),('Put',.55,T),('It takes',3.6,T)],
c6=[('The oil',0),('It goes',2.5)],
c7=[('Center',0),('A click',5.5),('If the',13.0)],
d1=[('The third',0),("It's the",2.4),('First',8.0)],
d2=[('The top',0),('Draw',9.4)],
d3=[('Cut',0),('Three',2.3,T),('The spacing',3.3,T),('In mill',4.6,T),('Then a',7.7,T)],
d4=[('It asks',0),('Return',0,T),('The two',.65,T)],
d5=[('Now',0),('Line',0),('Three',2.4),('In the',6.3),('Then three',13.5)],
e1=[('Three',0,1.5),('No dec',4.2,1.8)],
e2=[('Three',0),('Type',.5,1.8),('The program',5.3)],
e3=[('Three',0),('Fifty',1.9,1.6),('If that',5.2)],
e4=[('For a',0)],
e5=[('The bore',0,2.2),('Five',9.0,2.2),('Now',19.4,T),('The shaft',20.9,T)],
e6=[("What's",0),('Which',2.0),('F six',31.2,1.5)],
e7=[('Save',0,1.4),('For people',4.0,1.6)],
f1=[('The pattern',0),('Open',0)],
f2=[('Round',0)],
f3=[('Four',0,T),('Nothing',1.1,T),('From',3.25,T),('Alt',3.3,T)],
f4=[('View',0),('Here',1.4),('The third',3.1),('The boss',6.2)],
f5=[('A window',0,1.6)],
f6=[('A round',0),('I add',.75)],
f7=[('The neck',0),('Both',10.4),('Four',10.45),('Then',16.2)],
f8=[("That's",0,T)],
f9=[('View',0,T),('It stands',2.4,T),("I'll",4.6,T)],
g1=[('Six',0,T),('From',4.7,T)],
g2=[('Alt and',0,T),('Now draw',1.75,T)],
g3=[('Save',0,T)])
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
    m=re.finditer(r'[.] (?=[A-Z])',t); al=sorted({k for k in ks if k}|{x.end() for x in m}); E=[w(t[:k])/w(t)*dur for k in al]
    best=min(itertools.combinations(range(len(q)),len(al)),key=lambda I:sum(abs((q[x][0]+q[x][1])/2-e)-2.5*min(q[x][1]-q[x][0],.4) for x,e in zip(I,E)))
    hand=HAND.get(l,{})
    at={k:round(max(q[x][0]+.01,q[x][1]-.05),3) for k,x in zip(al,best)}; at[0]=0.; at.update({t.index(x):y for x,y in hand.items()}); it=iter(ks)
    return [None if c[0] is None else at[next(it)] for c in C[l]],dur
def build(show=False):
    t=.6; tl=[]; vo=[]
    for l,k in (('a1','*four'),('a2','*sheet')): d=quiet(l)[1]; vo.append((l,0,d,t)); a0=t if tl else 0; t+=d+.45; tl.append((k,0,0,a0,t))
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
    d=quiet('g4')[1]; vo.append(('g4',0,d,t)); e=t+d+3; tl.append(('*four',0,0,t,e)); tl.append(('*card',0,0,e,e+4)); return tl,vo,e+4
if __name__=='__main__':
    tl,vo,E=build('-v' in sys.argv); json.dump(dict(tl=tl,voice=vo,length=E,still={'*four':REC['g3'][1]+1.5,'*sheet':REC['f1'][0]-.1}),open(R+'timeline.json','w')); print('length %d:%04.1f'%divmod(E,60))
    g=sorted(((round(q[3]-p[3]-p[2]+p[1],1),p[0],q[0]) for p,q in zip(vo,vo[1:])),reverse=True); print('longest gaps',g[:9])
