"""plan.py - works out the film's timeline: which moment of which recording is on screen when, and where each line is said.
PLAN: scene by scene. Each line has the moments of the recording it goes with, and how far into the line each is said."""
import array,json,os,wave
R=os.path.expanduser('~/tmp/pc-dogs-film/'); GAP=.45; HOLD=.25; FASTEST=2.6; TAKE=json.load(open(R+'work/takes.json'))
FAST={}
MAXF={}; SLACK={}               # line -> the most it may be sped up, and how long its work may go on after its last word
LAPSE=set()                  # many strokes in a row: only the moments between two strokes are shown
MARKS={}                     # more moments to tie words to, found by looking at the recordings: scene -> [(name, seconds, speed)]
PAUSES={}
EXTRA={}
CAPS={}; CLOSE=[]
HOLDS={}                     # how long a line may be held up at a pause, if more than 2.2 s
PLAN=[]; LIGHT=[]; LOOKS=[]; STILL={}; PAIR=None; TAKES=['t1']; TAKE_N=os.environ.get('TAKE','t1')
TRUE=set()                   # work that's shown at its true speed: the rebuilding of the drawing
exec(open(R+"film/scenes.txt").read()) if os.path.exists(R+"film/scenes.txt") else None
def dur(l):
    with wave.open(f'{R}takes/{TAKE[l]}.wav') as w: return w.getnframes()/w.getframerate()
def cuts(l,th=350,least=.14):
    """the pauses in a line, where it can be held up a little so the picture keeps pace"""
    with wave.open(f'{R}takes/{TAKE[l]}.wav') as w: r=w.getframerate(); a=array.array('h',w.readframes(w.getnframes()))
    n=r//100; e=[max(map(abs,a[k:k+n]),default=0)<th for k in range(0,len(a),n)]; o=[0.]; k=0
    while k<len(e):
        j=k
        while j<len(e) and e[j]: j+=1
        if j-k>=least*100 and k>20 and j<len(e): o.append((k+j)/200)
        k=max(j,k+1)
    return sorted(o+PAUSES.get(l,[]))+[len(a)/r]
def marks(j,sc): return sorted(j['marks']+[(n if k==1 else f'{n}~{k}',a) for n,a,k in MARKS.get(sc,[])],key=lambda x:x[1])
def sections(sc):
    """cuts a recording at its marks: [name, [(from,to,speed),...], seconds]"""
    m=marks(json.load(open(f'{R}rec/{sc}.json')),sc); o=[]
    for (n,a),(_,b) in zip(m,m[1:]):
        name,_,k=n.partition('~'); k=float(k or 1)*FAST.get(sc+':'+name,FAST.get(name,1)); o.append([name,[(a,b,k)] if k else [],(b-a)/k if k else 0.])
    return o
def lapses(sc):
    j=json.load(open(f'{R}rec/{sc}.json')); m=marks(j,sc); return [(a,b,[a]+[t for t in j['notes'] if a<t<b]) for (n,a),(_,b) in zip(m,m[1:]) if n.partition('~')[0] in LAPSE]
def build(T=0.,said=0.,verbose=True,only=None):
    out=[]; voice=[]          # out: (scene, from, to, starts, ends) on the film. voice: (line, from, to, starts)
    for sc,lines in PLAN:
        if not os.path.exists(f'{R}rec/{sc}.json') or only and sc not in only: continue
        S=sections(sc); names=[s[0] for s in S]; want={}; C={l:cuts(l) for l in lines}
        for l,ms in lines.items():
            seen=set()
            for n,(mk,o) in enumerate(ms):
                assert mk in names,(sc,mk,names); c=C[l]; q=max(i for i in range(len(c)-1) if c[i]<=max(o,0)+.06); want[names.index(mk)]=(l,o,n==0,q,q not in seen); seen.add(q)
        V={}; at={}; k=0; cur=None
        def finish(l):           # the rest of a line, once nothing more is tied to it
            for q in range(len(C[l])-1):
                if (l,q) not in at: at[l,q]=V[l]+C[l][q]
        while k<len(S):
            if k in want:
                l,o,first,q,opens=want[k]
                if first: V[l]=max(said+GAP,T-o); said=V[l]+C[l][-1]+EXTRA.get(l,0)
                A=V[l]+o
                if T<A and out: s=out[-1]; out.append((s[0],s[2],s[2],T,A)); T=A       # hold the picture
                elif T<A: out.append((sc,S[k][1][0][0] if S[k][1] else 0,S[k][1][0][0] if S[k][1] else 0,T,A)); T=A
                moved=0
                if opens and q and T-A>.25:                                       # hold up the voice at its pause
                    moved=min(T-A-.15,HOLDS.get(l,2.2))
                    for i in range(q): at.setdefault((l,i),V[l]+C[l][i])
                    V[l]+=moved; said+=moved; A+=moved
                late=T-A
                if verbose: print(f'{l:3} {S[k][0]:12} film {T:7.2f}  said {A:7.2f}  '+(f'paused {moved:.2f}  ' if moved else '')+('LATE %.2f'%late if late>.6 else ''))
                if not any(w[0]==l for i,w in want.items() if i>k): finish(l)
            cur=want[k][0] if k in want else cur; e=k+1
            while e<len(S) and e not in want: e+=1
            need=sum(s[2] for s in S[k:e]); f=1.
            if (k in want or e<len(S)) and (cur or need):
                l2,o2,first2,*_=want[e] if e<len(S) else (cur,0,True)
                if not first2:
                    room=V[l2]+o2-T
                    if need>room: f=min(MAXF.get(cur,FASTEST),need/room) if room>0 else MAXF.get(cur,FASTEST)
                else:                    # the rest of the work after the line's last moment: done soon after its last word
                    room=max(.4,V[cur]+C[cur][-1]+SLACK.get(cur,max(1.2,EXTRA.get(cur,0)))-T); f=max(1.,min(MAXF.get(cur,FASTEST),need/room))
            if S[k][0] in TRUE: f=1.
            for s in S[k:e]:
                for x,y,sp in s[1]: d=(y-x)/sp/f; out.append((sc,x,y,T,T+d)); T+=d
            if verbose and need/f>12: print(f'     long: {S[k][0]} to {S[e-1][0]} {need/f:.1f} s, at {T:.1f}')
            k=e
        for (l,q),v in at.items(): voice.append((l,C[l][q],C[l][q+1],v))
        if out and HOLD: out.append((sc,out[-1][2],out[-1][2],T,T+HOLD)); T+=HOLD
    return out,voice,T,said
if __name__=='__main__':
    import stills; tl,v,T=stills.whole_film(True); print('%d:%04.1f'%divmod(T,60)); w=sorted((t,t+b-a,l) for l,a,b,t in v); g=[(round(b[0]-a[1],1),a[2],b[2],round(a[1],1)) for a,b in zip(w,w[1:])]; print('longest silences',sorted(g,reverse=True)[:8])
