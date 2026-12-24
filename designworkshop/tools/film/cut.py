"""cut.py [OUT.mp4] - runs on the emulator machine: puts the film together from rec/, voice/ and plan/script.txt. Writes plan/timeline.json
Each line is a row of blocks. A block says some sentences while one piece of the recording plays, and lasts as long as the longer of the two."""
import array,json,os,subprocess,sys,wave
R=os.path.expanduser('~/tmp/designworkshop-film/'); W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); OFF=.03; GAP=.38; IN=.1; MOST=1.6
SPEED=dict(c4=2,c5=2.2,c7=2.4,c8=1.8,d1=1.9,d3=1.6,e1=2.3,f1=2,f2=1.9,f2b=2.6,g1=1.8,h4=2.4,j1=1.8,j3=1.8,j5=1.8)
# line: [(sentences, piece of the recording)]; a piece runs from its mark to the next one. '=NAME' is a still, '' holds the last picture
B=dict(a1=[('012','=tower')],a2=[('012','=start')],b1=[('01','=start'),('2','b1+b1.1')],b2=[('0','b2'),('1','b2.1'),('2','b2.2')],b3=[('01','b3')],b4=[('0','b4'),('1','b4.1'),('2','b4.2')],
 c1=[('01',''),('2','c1')],c2=[('0',''),('1','c2'),('23','c2.1'),('4','')],c2m=[('0','c2m'),('1','c2m.1'),('2','')],c3=[('0','c3'),('1',''),('23','c3.1')],c4=[('0','c4')],c5=[('0','c5'),('12','c5.1')],
 c6=[('01','c6'),('2','c6.1+c6.2'),('34',''),('','c6.3')],c7=[('01','c7')],c8=[('01','c8')],
 e1=[('0','e1'),('12','e1.1')],e2=[('0',''),('1','e2'),('2','e2.1')],d1=[('01','d1')],d2=[('0','d2'),('1','d2.1'),('2',''),('3','d2.2')],d3=[('0','d3')],d4=[('0','d4'),('12','d4.1')],d5=[('01','d5'),('2','d5.1')],
 f1=[('01','f1'),('2',''),('3','f1.1+f1.2')],f2=[('012','f2')],f2b=[('012','f2b')],g1=[('0','g1'),('12','g1.1'),('3','g1.2')],
 h1=[('012','h1'),('3','h1.1')],h2=[('012','h2')],h3=[('01','h3'),('23','h3.1')],h4=[('0','h4'),('1','')],i1=[('012','i1'),('3','i1.1')],
 i2=[('01','i2'),('','i2~'),('2','i2.1'),('','i2.1~'),('3','i2.2'),('','i2.2~')],i2b=[('0','i2b'),('','i2b~'),('1','i2b.1'),('','i2b.1~'),('2','i2b.2'),('','i2b.2~')],
 i3=[('012','i3'),('','i3~')],i3b=[('01','i3b'),('','i3b~')],i4=[('0123','i4'),('','i4~')],i5=[('012','i5'),('','i5~')],
 j1=[('0','j1')],j2=[('0','j2'),('1','j2.1'),('2','j2.2')],j3=[('0','j3'),('1','j3.1')],j4=[('0','j4')],j5=[('0','j5+j5.1'),('1','')],
 k1=[('0','k1+k1.1'),('12','')],k2=[('01','k2')],k3=[('0','k3'),('1','')],k4=[('01','k4')])
exec(open(R+'tune.py').read()) if os.path.exists(R+'tune.py') else None
SENT=json.load(open(R+'voice/sent.json')); ids=[l.split('|')[1] for l in open(R+'plan/script.txt') if l[0]!='#']; assert set(ids)==set(B)==set(SENT),set(ids)^set(B)
SEC={}                              # piece: (scene, [(from,to), ...]) without what lies between the marks ( and )
for sc in ('s1','s2','s3','s4'):
    m=json.load(open(f'{R}shots/{sc}.json')); cur=None; z=[]
    for i,(n,a) in enumerate(m):                       # extra marks: before the button is let go in c6, and before a picked piece is let go
        z.append((n,a))
        if n=='c6.2': z.append(('c6.3',a+1.25))
        if n==')' and [q for q,_ in m[:i] if q not in '()'][-1]=='h1': z.append(('h1.1',a))
        if n[:2] in ('i2','i3','i4','i5'): z.append((n+'~',m[i+1][1]-.95))
    m=z
    for (n,a),(_,b) in zip(m,m[1:]):
        if n=='(': continue
        if n!=')': cur=n; SEC[cur]=(sc,[])
        if b-a>.02: SEC[cur][1].append((a,b))
STILL=dict(tower=('s4',SEC['k4'][1][-1][1]-.1),start=('s1',.3))
T=0.; tl=[]; voice=[]; starts={}; last=None      # tl: (scene, from, to, starts, ends)
def still(p,d):
    global T,last
    tl.append((p[0],p[1],p[1],T,T+d)); T+=d; last=p
for l in ids:
    starts[l]=T; s=SENT[l]
    if l=='a1': T0=.5
    for k,(q,p) in enumerate(B[l]):
        b0=T; t=T+(.5 if l=='a1' else 0); v=0
        if q: i,j=int(q[0]),int(q[-1])+1; v=s[j]-s[i]; voice.append((l,s[i],s[j],t)); v+=t-b0+(GAP if k==len(B[l])-1 else IN)
        if l=='k4': v+=3.0                      # the last picture stays for a while
        if p[:1]=='=': still(STILL[p[1:]],v)
        elif p:
            whole=sum(b-a for n in p.split('+') for a,b in SEC[n][1]); k1=SPEED.get(l,1)
            if l not in ('c2','b4'): k1=max(k1,min(MOST,whole/v if v else MOST))        # those two run at true speed; others go up to MOST times faster, to end with the words
            for n in p.split('+'):
                sc,z=SEC[n]
                for a,b in z: d=(b-a)/k1; tl.append((sc,a,b,T,T+d)); T+=d; last=(sc,b-.03)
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
            n+=1; q=b[1::1201]; f=b if f is None or sum(x<40 for x in q)<.2*len(q) else f      # a frame that is black for a moment shows the one before it
        yield f
    p.stdout.close(); p.kill(); p.wait()
def picture(f): im=Image.frombytes('RGB',(1024,768),f); o=Image.new('RGB',(W,H),BACK); o.paste(im.resize((1440,1080),Image.LANCZOS),(240,0)); return o.tobytes()
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'DesignWorkshop Lite 1.8, Windows, 2000',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
N=round(T*FPS); plan=[]; j=0
for n in range(round(CARD*FPS)):
    t=n/FPS
    while j+1<len(tl) and tl[j+1][3]<=t+1e-6: j+=1
    sc,a,b,s,e=tl[j]; u=a+(b-a)*min(1,(t-s)/(e-s)) if e>s else a; plan.append((sc,round((u+OFF)*FPS)))
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'voice/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
groups=[]                          # a new pass over a recording whenever the scene changes or time goes back
for x in plan:
    if groups and groups[-1][0]==x[0] and x[1]>=groups[-1][1][-1]: groups[-1][1].append(x[1])
    else: groups.append((x[0],[x[1]]))
print('passes',[(g[0],len(g[1])) for g in groups],flush=True); lastf=None; raw=None; i=0; cache={}
for sc,w in groups:
    if min(w)==max(w):
        k=(sc,w[0]); cache[k]=cache.get(k) or next(frames_of(sc,[w[0]])); it=[cache[k]]*len(w)
    else: it=frames_of(sc,w)
    for f in it:
        if f!=lastf: raw=picture(f); lastf=f
        enc.stdin.write(raw); i+=1
for n in range(N-i): enc.stdin.write(card.tobytes())
enc.stdin.close(); print('encoder',enc.wait())
