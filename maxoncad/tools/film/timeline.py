"""timeline.py - works out the film: which moment of which recording is on the screen when, where each sentence starts, and where the camera looks. Writes timeline.json"""
import array,json,wave
GAP,LINE,FMAX=.25,.36,2.2; KEEP=.2; IDLE=json.load(open('rec/idle.json'))        # waits when nothing moves are cut down to KEEP at the shortest
SPLIT={}; PAUSE={}
PLAN={'a1':[('ring',0,0)],
'a2':[('ring',0,0),('green',0,2.6),('yellow',0,4.3),('between',1,.2)],
'a3':[('empty',0,0),('open-Zeichnen',1,-.4),('Zeichnung ausgeben',2,.6),('Zeichnung speichern',2,2.3)],
'b1':[('go',0,0),('k1',1,0),('r',2,1.1),('c80',3,1.6),('c95',3,3.2)],
'b2':[('pen',0,0),('c130',1,.8),('lines',2,1.0)],
'b3':[('zoom',0,-.5),('green',0,1.0),('yellow',2,-.3),('wide',3,-.6),('done',3,2.2)],
'b4':[('point',0,0),('ms',0,1.6),('value',1,0)],'c1':[('still',0,0)],
'c2':[('go',0,0),('menu',0,1.2),('drehen',1,.1),('pick',2,0),('mid',2,1.4),('angle',2,2.6),('turned',2,4.5)],
'c3':[('ms',0,0),('value',1,-.1)],
'c4':[('go',0,-3.0),('value',0,1.6)],
'c5':[('go',0,0),('box',1,-.4),('copy',1,.8),('eight',1,4.6)],
'd1':[('draw',0,0),('trace',1,.5),('down',1,2.1),('marks',2,0)],
'd2':[('zoom',0,-.6),('poly',0,.4),('closed',0,4.3),('left',1,0),('right',1,1.5),('thread',2,-.6),('axis',2,3.4)],
'd3':[('zoom',0,-1.0),('one',0,0),('two',0,1.4),('lines',1,-.4),('head',2,0)],
'd4':[('edges',0,-4.2),('rim',0,.3),('pocket',1,.9)],
'd5':[('go',0,0),('in0',0,1.4),('rest',1,.2),('all',1,2.4)],
'e1':[('zoom',0,-1.8),('twenty',0,-.3),('three',0,2.3),('four',1,1.9)],
'e2':[('zoom',0,-1.0),('one',0,0),('two',1,3.4),('rest',2,2.2)],
'e3':[('zoom',0,-.5),('line',1,-.2),('edge',1,2.0),('eleven',2,-.2)],
'e4':[('zoom',0,-.5),('angle',0,.7),('twenty',1,-.1)],
'f1':[('zoom',0,-.5),('motor',1,0),('side',2,0),('in',2,1.4)],
'f2':[('zoom',0,-.8),('up',0,.4),('other',1,0),('in',1,1.8)],
'f3':[('wide',0,-.3),('around',1,0),('shaft',2,0)],
'f4':[('point',0,0),('deep',1,-.3),('wide',1,1.2)],
'g1':[('go',0,0),('dense',0,2.8),('turn',1,0),('max',1,1.2),('print',1,3.0)]}
FAST={'c2':3,'b1':2.6,'b2':2.6,'b3':3,'c4':3,'c5':2.6,'d1':3,'d2':4,'d3':4.5,'d4':4.5,'d5':3,'e1':3,'e2':4,'e3':3,'e4':3.2,'f1':2.6,'f2':2.6,'f4':3}; TAIL={'g1':.4,'a3':.3,'c2':.5,'e1':.7,'f4':.9,'c5':.5}; LAST={'c5':'eight'}; QUICK={('d4','edges'):8}        # LAST: a line that ends before its recording does. QUICK: one stretch that may go faster than its line
# the camera: what part of the picture is seen, (left, top, width) in the program's own points; the height follows. It moves in 0.8 s, from the mark on
WIDE=(-144,-6,928); SHEET=(-94,62,790); TURN=(104,26,460); MENU=(84,0,560)
CAM={'a1':[('ring',0,WIDE)],'a2':[('between',-.6,(70,110,340))],'a3':[('empty',-1,WIDE)],
'b3':[('green',-.3,(60,84,560)),('done',-1.5,(60,60,560))],'b4':[('point',-.6,TURN)],'c2':[('menu',-.3,MENU),('pick',-.2,TURN)],'c4':[('go',0,MENU),('turned',-.3,TURN)],
'c5':[('go',0,WIDE)],'d2':[('poly',-.6,SHEET)],'d4':[('edges',0,WIDE),('rim',-1.2,SHEET)],'d5':[('rest',0,WIDE)],
'e1':[('twenty',-.6,SHEET)],'e2':[('zoom',0,WIDE),('one',0,(130,28,480)),('two',-1.2,SHEET)],
'e3':[('zoom',0,WIDE),('line',-.6,(0,56,480))],'e4':[('zoom',0,WIDE),('angle',-.4,(10,84,560))],'f1':[('zoom',0,WIDE),('motor',-.8,SHEET)],
'f3':[('wide',0,WIDE),('around',-.5,(66,100,480))],'f4':[('point',0,WIDE),('deep',-.6,(60,250,460)),('wide',-.6,(-10,86,460)),('end',-1.0,WIDE)],'g1':[('dense',-.6,(-70,14,760))]}
V=json.load(open('voice/list.json'))
def quiet(f,t):
    """the quietest moment close to t"""
    with wave.open(f) as w: r=w.getframerate(); a=array.array('h',w.readframes(w.getnframes()))
    n=r//50; return min((sum(x*x for x in a[i:i+n]),(i+n/2)/r) for i in range(int((t-.12)*r),int((t+.12)*r),n//4))[1]
def pieces(l):
    o=[]
    for k,(_,n) in enumerate(V[l]):
        c=[0]+[quiet(f'voice/{l}.{k}.wav',t) for t in SPLIT.get(f'{l}.{k}',[])]+[n]; o+=[(f'{l}.{k}',a,b,PAUSE.get(f'{l}.{k}',.12) if i else GAP) for i,(a,b) in enumerate(zip(c,c[1:]))]
    return o
voice=[]; pic=[]; cam=[]; T=0; where={}; said=.8-LINE       # pic: (recording, from, to, starts, ends)
def merge(k,cuts,keep):
    o=list(cuts)
    for a,b in IDLE.get(k,[]):
        if b-a>keep+.05: o.append((a+keep/2,b-keep/2))
    r=[]
    for a,b in sorted(o):
        if r and a<=r[-1][1]: r[-1]=(r[-1][0],max(b,r[-1][1]))
        else: r.append((a,b))
    return r
def show(k,a,b,D,cuts):
    """the recording from a to b in D seconds, without the parts in cuts, never slower than it was; then the last picture stays"""
    global T
    for keep in (9,3,2,1.5,1,.8,.6,.5,.4,.3,.25,KEEP):
        if D<=0 or length(a,b,merge(k,cuts,keep))/D<=1.15: break
    cuts=merge(k,cuts,keep); run=[]; x=a
    for p,q in cuts:
        if q<=x or p>=b: continue
        if p>x: run.append((x,p))
        x=max(x,q)
    if x<b: run.append((x,b))
    R=sum(q-p for p,q in run); f=max(1,R/D) if D>0 else 1; t=T
    for p,q in run: pic.append((k,p,q,t,t+(q-p)/f)); t+=(q-p)/f
    if T+D-t>.001: e=run[-1][1]-.02 if run else b; pic.append((k,e,e,t,T+D))
    T+=D; return f
def length(a,b,cuts): return b-a-sum(max(0,min(b,q)-max(a,p)) for p,q in cuts)
def seen(l,r):
    "when a moment of a recording is in the film"
    L=[p for p in pic if p[0]==l]
    for k,a,b,s,e in L:
        if r<=b+.001: return s if r<=a else s+(r-a)/(b-a)*(e-s) if b>a else s
    return L[-1][4]
for l,A in PLAN.items():
    M=json.load(open(f'rec/{l}.json')); m={}
    for n,x in M: m.setdefault(n,x)
    cuts=[]; c=None
    for n,x in M:
        if n=='CUT': c=x
        if n=='GO' and c is not None: cuts.append((c,x)); c=None
    P=pieces(l); S={}; T0=T; where[l]=T; r0=None
    if l in LAST: m['end']=m[LAST[l]]+.1
    for i,(n,k,o) in enumerate(A+[('end',None,0)]):
        r=m[n]
        if i==0: S[k]=max(said+LINE,T-min(o,0)+(0 if o<0 else .1)); F=S[k]+o; show(l,r,r,max(0,F-T),cuts); r0=r; nxt=k+1; e=S[k]+P[k][2]-P[k][1]; n0=n; continue
        R=length(r0,r,merge(l,cuts,KEEP)); least=T+R/QUICK.get((l,n0),FAST.get(l,FMAX))
        while nxt<(len(P) if k is None else k): S[nxt]=e+P[nxt][3]; e=S[nxt]+P[nxt][2]-P[nxt][1]; nxt+=1       # sentences with no picture of their own
        if k is None: F=max(least,e+TAIL.get(l,.15))
        elif k in S: F=S[k]+o
        else: S[k]=max(e+P[k][3],least-o); F=S[k]+o; e=S[k]+P[k][2]-P[k][1]; nxt=k+1
        F=max(F,least,T+.01); D=F-T; f=show(l,r0,r,D,cuts)
        if f>1.6: print(f'  {l} {n0} to {n}: {f:.2f} times ({D:.1f} s)')
        r0=r; n0=n
    for k,x in S.items(): voice.append((P[k][0],P[k][1],P[k][2],x))
    for n,o,b in CAM.get(l,[]): cam.append((max(T0,seen(l,m[n])+o),'scr',b))
    said=e; print(f'{l} {T0:6.1f} to {T:6.1f}  = {T-T0:4.1f}, spoken {sum(p[2]-p[1] for p in P):4.1f}')
# the page: from the front view slowly to the section, then close to the eleven
where['g2']=T; t=max(said+LINE,T+.7)
for p in pieces('g2'): voice.append((p[0],p[1],p[2],t)); t+=p[2]-p[1]+GAP
a=T; cam+=[(a,'page',(0,20,2300)),(a+1.6,'page',(890,20,2300),t-GAP-a-1.6)]; where['g3']=t; t+=LINE; cam.append((t-.3,'page',(760,60,1000),2.0))
for p in pieces('g3'): voice.append((p[0],p[1],p[2],t)); t+=p[2]-p[1]+GAP
T_=T; T=t-GAP+3.0; pic.append(('*page',0,0,T_,T)); where['card']=T; cam.append((T,'card',None)); pic.append(('*card',0,0,T,T+4)); T+=4
voice.sort(key=lambda v:v[3]); g=sorted(((round(b[3]-a[3]-a[2]+a[1],1),a[0],b[0]) for a,b in zip(voice,voice[1:])),reverse=True); print('length %d:%04.1f'%divmod(T,60),'longest silences',g[:8]); assert g[-1][0]>=0 and all(abs(a[4]-b[3])<.002 for a,b in zip(pic,pic[1:]))
cam.sort(key=lambda c:c[0]); json.dump(dict(length=T,pic=pic,voice=voice,where=where,cam=cam),open('timeline.json','w'))
