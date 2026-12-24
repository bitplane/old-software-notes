"""timeline.py - works out the film: which moment of which recording is on the screen when, and where each sentence starts. Writes timeline.json"""
import array,json,wave
GAP,LINE,FMAX=.25,.36,2.15; KEEP=.2; IDLE=json.load(open('rec/idle.json'))        # waits when nothing moves are cut down to KEEP at the shortest
SPLIT={'e4.2':[1.25,1.95,2.62,3.98],'f1.1':[1.05],'g3.0':[1.7],'g3.1':[1.5]}; PAUSE={'e4.2':.45}
PLAN={'b1':[('rulers',0,0),('two',1,.1),('zoom',2,0),('mesh',3,.2),('floor',4,.2)],
'b2':[('snap',0,0),('xy',1,0),('rulers',2,.8)],
'c1':[('thick',0,0),('click',1,0),('gaps',2,3.1),('window',2,4.35)],
'c2':[('miss',0,0),('drop',0,1.75),('over',0,3.9),('done',2,0)],
'c3':[('window',0,0),('door',1,0),('arc',2,0),('hinge',3,.4),('latch',3,1.3),('bring',3,2.0)],
'd1':[('bed',0,-.4),('pillow',0,3.5),('group',1,0),('one',2,0)],
'd2':[('desk',0,-1.0),('lamp',0,2.1),('group',1,0),('part',2,0),('disk',2,2.3),('ok',3,2.3)],
'd3':[('wardrobe',0,-.5),('dashed',1,0),('group',2,0)],
'd4':[('move',0,0),('wall',1,0),('no',3,.8),('wardrobe',4,.2),('yes',4,2.8),('put',5,0),('gaps',6,.3),('redraw',7,0)],
'e1':[(.6,0,0),(1.4,1,.7),(3.0,1,2.55),('desk2',2,.2),('four',2,1.25),('door',2,2.6),('sum',2,3.9)],
'e2':[('save',0,0)],'e3':[('rotate',0,0),('click',1,0),('turned',1,2.7),(8.2,2,0)],
'e4':[('move',0,0),('add',1,0),('six',2,0),('door',3,0),('more',4,0),('four',5,0),('bed',6,0),('eleven',7,.2)],
'f1':[('room',0,0),('open',1,0),('hangs',2,0),(9.5,3,0),('snap',4,0),('turn',5,0)],
'g1':[('save',0,0),('ok',1,1.0)],'g2':[('line',0,0),('group',1,2.4)],
'g3':[('clone',0,0),('turn',1,0),('size',2,0),('pull',3,0),('ticks',4,0)],
'h1':[('cursor',0,0),('return',1,0),('back',2,0)],'h2':[('GO',0,0),('title',1,0),('off',2,0)],
'i1':[('save',0,0),('ok',0,3)],'i2':[('arrow',0,0),('careful',1,0),('offers',2,0),('change',3,0)],
'i3':[('print',0,-2.6),('one',0,.4),('file',1,1.8)]}
FAST={'d2':1.7,'f1':1.7}; TAIL={'e4':1.1}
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
voice=[]; pic=[]; T=0; CH={}; where={}       # pic: (recording, from, to, starts, ends)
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
# the opening: the finished plan, the title picture, the empty program
t=.8
for p in pieces('a1'): voice.append((p[0],p[1],p[2],t)); t+=p[2]-p[1]+GAP
t+=LINE-GAP; pic.append(('*still',0,0,0,t-.2)); s=t-.2; T=t; P=pieces('a2')
for p in P[:2]: voice.append((p[0],p[1],p[2],t)); t+=p[2]-p[1]+GAP
m=dict(json.load(open('rec/a2.json'))); a=t+.2; pic.append(('*title',0,0,s,a-1.0)); T=a-1.0; voice.append((P[2][0],P[2][1],P[2][2],a)); said=a+P[2][2]; where['a1']=0; where['a2']=s
show('a2',m['seven']-.8,m['end']-.5,max(said-T+.2,(m['end']-.5-m['seven']+.8)/1.3),[])
for l,A in PLAN.items():
    M=json.load(open(f'rec/{l}.json')); m={}
    for n,x in M: m.setdefault(n,x)
    if l=='h2': m['GO']+=.02
    cuts=[]; c=None
    for n,x in M:
        if n=='CUT': c=x
        if n=='GO' and c is not None: cuts.append((c,x)); c=None
    P=pieces(l); S={}; T0=T; where[l]=T; said_=said; r0=None
    for i,(n,k,o) in enumerate(A+[('end',None,0)]):
        r=m[n] if isinstance(n,str) else n
        if i==0: S[k]=max(said+LINE,T-min(o,0)+(0 if o<0 else .1)); F=S[k]+o; show(l,r,r,max(0,F-T),cuts); r0=r; nxt=k+1; e=S[k]+P[k][2]-P[k][1]; n0=n; continue
        R=length(r0,r,merge(l,cuts,KEEP)); least=T+R/FAST.get(l,FMAX)
        while nxt<(len(P) if k is None else k): S[nxt]=e+P[nxt][3]; e=S[nxt]+P[nxt][2]-P[nxt][1]; nxt+=1       # sentences with no picture of their own
        if k is None: F=max(least,e+TAIL.get(l,.15))
        elif k in S: F=S[k]+o
        else: S[k]=max(e+P[k][3],least-o); F=S[k]+o; e=S[k]+P[k][2]-P[k][1]; nxt=k+1
        D=F-T; f=show(l,r0,r,D,cuts)
        if f>FAST.get(l,FMAX)+.05 or D<=0: print(f'  fast: {l} {n0} to {n}: {f:.2f} ({D:.2f} s)')
        r0=r; n0=n
    for k,x in S.items(): voice.append((P[k][0],P[k][1],P[k][2],x))
    said=e; print(f'{l} {T0:6.1f} to {T:6.1f}  = {T-T0:4.1f}, spoken {sum(p[2]-p[1] for p in P):4.1f}')
T_=T; T=max(T,said+.1); pic.append(('*page',0,0,T_,T+2.2)); T+=2.2; where['i4']=T; pic.append(('*still',0,0,T,T+1)); t=max(said+LINE,T+.3)
for p in pieces('i4'): voice.append((p[0],p[1],p[2],t)); t+=p[2]-p[1]+GAP
pic[-1]=('*still',0,0,T,t-GAP+3.0); T=t-GAP+3.0; pic.append(('*card',0,0,T,T+4)); T+=4
voice.sort(key=lambda v:v[3]); g=sorted(((round(b[3]-a[3]-a[2]+a[1],1),a[0],b[0]) for a,b in zip(voice,voice[1:])),reverse=True); print('length %d:%04.1f'%divmod(T,60),'longest silences',g[:8]); assert g[-1][0]>=0 and all(abs(a[4]-b[3])<.002 for a,b in zip(pic,pic[1:]))
json.dump(dict(length=T,pic=pic,voice=voice,where=where),open('timeline.json','w'))
