"""cut.py [OUT.mp4] - runs on brett: puts the film together from rec/, voice/ and plan/script.txt. Writes plan/timeline.json
Each line is a row of blocks. A block says some sentences while one piece of the recording plays, and lasts as long as the longer of the two."""
import array,json,os,subprocess,sys,wave
R=os.path.expanduser('~/tmp/surfcam-film/'); W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); OFF=.03; GAP=.38; IN=.1; MOST=1.6
SPEED=dict(b3=1.8,c1=1.7,c2=1.6,c3=1.7,e1=1.7,e2=1.7,e3=2.4,f1=2,f2=2.3,h1=1.6,h3=1.7,i1=1.7,i2=1.9,j2=1.8,j3=1.4,j4=2.2,s1=1.7,s2=2.2,n1=2.2,r2=2.4,r3=3.2,e5=1.8,r1=1.8,n3=1.7)
TRUE=('n5','n5b')                   # these run at true speed
COVER=('s11','s12')                 # the title bar shows a folder here, so it's covered for the whole recording
CLOSE={'n2':(760,310,264,198),'n2.2':(760,310,264,198)}      # piece: the part of the screen that's shown large
# line: [(sentences, piece of the recording)]; a piece runs from its mark to the next one. '=NAME' is a still, '' holds the last picture
B=dict(a1=[('01','=cowl')],a2=[('012','=iso')],a3=[('012','=start')],b1=[('0','b1'),('1','b1.1'),('2','b1.2')],b2=[('01','b2'),('2','b2.1'),('34','b2.2')],b3=[('01','b3'),('2','b3.1')],
 c1=[('01','c1'),('2','c1.1')],c2=[('0',''),('1','c2'),('2','c2.1')],c2b=[('012','c2b')],c3=[('01','c3+c3.1'),('2','')],c4=[('0','c4'),('1','')],
 e1=[('01','e1'),('2','e1.1')],e2=[('01','e2')],e3=[('01','e3'),('2','e3.1')],e5=[('0','e5')],
 f1=[('01','f1+f1.1'),('23','')],f2=[('0','f2'),('1','f2.1'),('2','f2.2')],f4=[('01','f4')],g1=[('01','g1'),('2','g1.1')],g2=[('0','g2'),('12','')],
 h1=[('0','h1'),('1','h1.1'),('2',''),('3','h1.2')],h2=[('01','h2'),('2','h2.1')],h3=[('01','h3'),('2','h3.1')],h4=[('01','h4'),('2','h4.1')],
 i1=[('01','i1'),('2','i1.1')],i2=[('01','i2'),('2','i2.1')],j1=[('01','j1'),('2','j1.1')],j2=[('0','j2'),('1','j2.1')],j3=[('0','j3')],j4=[('0','j4'),('1','')],
 r2=[('0','r2'),('1','')],r3=[('','r3'),('0','')],r1=[('0','r1'),('1','r1.1')],s0=[('01','s0'),('2','s0.1')],s1=[('0','s1'),('1','s1.1'),('2','')],s2=[('0','s2'),('1','')],
 n1=[('01','n1'),('2','n1.1')],n2=[('01','n2'),('2','n2.1'),('','n2.2')],n3=[('01','n3+n3.1'),('2','')],n4=[('01','n4'),('23','n4.1')],n5=[('01','n5')],n5b=[('0','n5b'),('1','')],n6=[('0','n6'),('1','')],
 z1=[('0','z1+z1.1'),('1','')],z2=[('0','z2+z2.1')],z3=[('0','z3'),('1','z3.1'),('234','z3.2')])
exec(open(R+'tune.py').read()) if os.path.exists(R+'tune.py') else None
SENT=json.load(open(R+'voice/sent.json')); ids=[l.split('|')[1] for l in open(R+'plan/script.txt') if l[0]!='#']; assert set(ids)==set(B)==set(SENT),set(ids)^set(B)
SEC={}                              # piece: (scene, [(from,to), ...]) without what lies between the marks ( and )
for sc in ('s1','s2','s3','s4','s5','s6','s7','s8','s8c','s9','s11','s12'):
    m=json.load(open(f'{R}shots/{sc}.json')); cur=None; z=[]
    for i,(n,a) in enumerate(m):                       # extra marks: before the button is let go in c6, and before a picked piece is let go
        z.append((n,a))
        if n=='n2.1': z.append(('n2.2',18.2))            # the arrow turns at 18.5
        if n=='n5b': z[-1]=(n,a+.36)          # after the box with the speeds has gone
    m=z
    if sc=='s9': m[-1]=('end',12.6)            # the cutter is back at the mouth
    if sc=='s11': m.insert(1,('(',3.4))         # nothing moves any more
    for (n,a),(_,b) in zip(m,m[1:]):
        if n=='(': continue
        if n!=')': cur=n; SEC[cur]=(sc,[])
        if b-a>.02: SEC[cur][1].append((a,b))
STILL=dict(cowl=('s6',SEC['r1.1'][1][-1][1]-.1),iso=('s5',SEC['j4'][1][-1][1]-.1),start=('s1',.3))
T=0.; tl=[]; voice=[]; starts={}; last=None      # tl: (scene, from, to, starts, ends)
def still(p,d):
    global T,last
    tl.append((p[0],p[1],p[1],T,T+d,p[2] if len(p)>2 else '')); T+=d; last=p
for l in ids:
    starts[l]=T; s=SENT[l]
    if l=='a1': T0=.5
    for k,(q,p) in enumerate(B[l]):
        b0=T; t=T+(.5 if l=='a1' else 0); v=0
        if q: i,j=int(q[0]),int(q[-1])+1; v=s[j]-s[i]; voice.append((l,s[i],s[j],t)); v+=t-b0+(GAP if k==len(B[l])-1 else IN)
        if l=='z3' and k==len(B[l])-1: v+=3.0                      # the last picture stays for a while
        if p[:1]=='=': still(STILL[p[1:]],v)
        elif p:
            whole=sum(b-a for n in p.split('+') for a,b in SEC[n][1]); k1=SPEED.get(l,1)
            if l not in TRUE: k1=max(k1,min(MOST,whole/v if v else MOST))        # those two run at true speed; others go up to MOST times faster, to end with the words
            for n in p.split('+'):
                sc,z=SEC[n]
                for a,b in z: d=(b-a)/k1; tl.append((sc,a,b,T,T+d,n)); T+=d; last=(sc,b-.03,n)
            if T<b0+v: still(last,b0+v-T)
        else: still(last,v)
CARD=T; T+=3; json.dump(dict(tl=tl,voice=voice,card=CARD,length=T,starts=starts),open(R+'plan/timeline.json','w'))
q=[(round(b[3]-a[3]-a[2]+a[1],1),a[0],b[0]) for a,b in zip(voice,voice[1:])]; print('length %d:%04.1f'%divmod(T,60),'longest silences',sorted(q)[::-1][:8])
print('  '.join(l+' %d:%04.1f'%divmod(t,60) for l,t in starts.items()))
if len(sys.argv)<2: sys.exit()
from PIL import Image,ImageDraw,ImageFont
r=22050; o=array.array('h',bytes(2*int(T*r)))
for l,x,y,t in voice:
    with wave.open(f'{R}voice/{l}.wav') as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))[int(x*r):int(y*r)]
    k=int(t*r); o[k:k+len(d)]=d
with wave.open(R+'voice/all.wav','w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(o.tobytes())
def frames_of(sc,want):            # these frames of a recording, one after another
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{R}rec/{sc}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=1<<22); n=-1; f=None
    for w in want:
        while n<w:
            b=p.stdout.read(1024*768*3)
            if len(b)<1024*768*3: break
            n+=1; f=b
        yield f
    p.stdout.close(); p.kill(); p.wait()
def picture(f,sc,l):
    im=Image.frombytes('RGB',(1024,768),f)
    if sc in COVER: im.paste(BACK,(0,0,1024,26))
    if l in CLOSE: a,b,c,d=CLOSE[l]; im=im.resize((1440,1080),Image.LANCZOS,(a,b,a+c,b+d))
    o=Image.new('RGB',(W,H),BACK); o.paste(im.resize((1440,1080),Image.LANCZOS),(240,0)); return o.tobytes()
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'SURFCAM 6.1 demo, Windows, 1996',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
N=round(T*FPS); plan=[]; j=0
for n in range(round(CARD*FPS)):
    t=n/FPS
    while j+1<len(tl) and tl[j+1][3]<=t+1e-6: j+=1
    sc,a,b,s,e,nm=tl[j]; u=a+(b-a)*min(1,(t-s)/(e-s)) if e>s else a; plan.append((sc,round((u+OFF)*FPS),nm if nm in CLOSE else ''))
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'voice/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
groups=[]                          # a new pass over a recording whenever the scene changes or time goes back
for x in plan:
    if groups and groups[-1][0]==(x[0],x[2]) and x[1]>=groups[-1][1][-1]: groups[-1][1].append(x[1])
    else: groups.append(((x[0],x[2]),[x[1]]))
print('passes',[(g[0],len(g[1])) for g in groups],flush=True); lastf=None; raw=None; i=0; cache={}
for (sc,nm),w in groups:
    if min(w)==max(w):
        lastf=None; k=(sc,w[0]); cache[k]=cache.get(k) or next(frames_of(sc,[w[0]])); it=[cache[k]]*len(w)
    else: lastf=None; it=frames_of(sc,w)
    for f in it:
        if f!=lastf: raw=picture(f,sc,nm); lastf=f
        enc.stdin.write(raw); i+=1
for n in range(N-i): enc.stdin.write(card.tobytes())
enc.stdin.close(); print('encoder',enc.wait())
