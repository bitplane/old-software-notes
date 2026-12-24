"""cut.py OUT.mp4 - puts the film together from rec/, voice/ and plan/script.txt. Writes plan/timeline.json"""
import array,json,os,subprocess,sys,wave
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/tmp/gammacad-film/'); W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); OFF=.2; GAP=.45
SPEED=dict(b5=1.5,c1=1.7,c2=1.5,c3=1.85,c4=2,d2=2,d3=1.6,d4=1.5,d5=1.3,d6=1.3,d7=2,d8=1.5,e2=1.8,e3=1.2,e4=2,f1=1.6,f2=1.5,f3=1.5)
LEAD=dict(a3=.7,b2=.3,b3=1.2,b4=.3,b6=.6,b7=.2)            # how long the picture waits at the start of a line
# a line said in pieces, so the words wait for the picture: (from, to in the voice, seconds after the line's start)
PIECES=dict(c3=[(0,2.55,.3),(2.55,4.97,7.0),(4.97,6.62,10.9),(6.62,9,14.7)],d2=[(0,3.3,0),(3.3,4.71,4.0),(4.71,9,7.4)],e2=[(0,9,4.2)],d7=[(0,3.37,0),(3.37,9,5.2)])
exec(open(R+'tune.py').read()) if os.path.exists(R+'tune.py') else None
ids=[l.split('|')[1] for l in open(R+'plan/script.txt') if l[0]!='#']
def dur(l):
    with wave.open(f'{R}voice/{l}.wav') as w: return w.getnframes()/w.getframerate()
SEC={}
for sc in ('s0','s1','s2'):
    m=json.load(open(f'{R}shots/{sc}.json'))
    for (n,a),(_,b) in zip(m,m[1:]):
        k={'d2m':'d2','d4b':'d4'}.get(n,n); SEC[k]=(sc,SEC[k][1] if k in SEC else a,b)
END=SEC['f4'][2]-.1
T=.6; tl=[]; voice=[]              # tl: (scene, from, to, starts, ends)
for l in ids:
    v=dur(l); t0=T if l!='a1' else 0.; P=[(x,min(y,v),d) for x,y,d in PIECES.get(l,[(0,v,0)])]; voice+=[(l,x,y,T+d) for x,y,d in P]; v=P[-1][2]+P[-1][1]-P[-1][0]
    if l in ('a1','f5'): b=v+(3.6 if l=='f5' else .35); tl.append(('s2',END,END,t0,T+b)); T+=b; continue
    sc,a,z=SEC[l]; h=LEAD.get(l,0); k=SPEED.get(l,1); n=(z-a)/k
    if h: tl.append((sc,a,a,T,T+h))
    tl.append((sc,a,z,T+h,T+h+n)); b=max(h+n,v+GAP)
    if b>h+n: tl.append((sc,z-.03,z-.03,T+h+n,T+b))
    T+=b
CARD=T; T+=4; json.dump(dict(tl=tl,voice=voice,card=CARD,length=T),open(R+'plan/timeline.json','w'))
q=[(round(b[3]-a[3]-a[2]+a[1],1),a[0]) for a,b in zip(voice,voice[1:])]; print('length %d:%04.1f'%divmod(T,60),'longest silences',sorted(q)[::-1][:5])
for l,x,y,t in voice: print(l,'%d:%04.1f'%divmod(t,60),end='  ')
print()
if len(sys.argv)<2: sys.exit()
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
            f=b; n+=1
        yield f
    p.stdout.close(); p.kill()
def picture(f,small):
    im=Image.frombytes('RGB',(1024,768),f)
    if small: im=im.crop((0,0,767,575))
    o=Image.new('RGB',(W,H),BACK); o.paste(im.resize((1440,1080),Image.LANCZOS),(240,0)); return o.tobytes()
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'GammaCAD PRO 3.00, Windows, 1996',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
N=round(T*FPS); plan=[]
for n in range(round(CARD*FPS)):
    t=n/FPS; sc,a,b,s,e=next(x for x in reversed(tl) if x[3]<=t+1e-6); u=a+(b-a)*min(1,(t-s)/(e-s)) ; plan.append((sc,round((u+OFF)*FPS)))
FULL=SEC['a3'][1]+globals().get('MAXAT',5.3067)             # when the window fills the screen, in s0
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'voice/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
last=None; raw=None; i=0
STRIP=1024*749*3; seen=None; since=0; shown=None        # the hint line at the bottom changes only when it has been still for a while, so it doesn't flicker
def calm(f):
    global seen,since,shown
    x=f[STRIP:]
    if x!=seen: seen=x; since=0
    else: since+=1
    if shown is None or since>=9: shown=x
    return f[:STRIP]+shown
first=next(frames_of('s2',[plan[0][1]]))
groups=[]
for x in plan:
    if groups and groups[-1][0]==x[0]: groups[-1][1].append(x[1])
    else: groups.append((x[0],[x[1]]))
for g,(sc,w) in enumerate(groups):
    for n,f in zip(w,([first]*len(w) if g==0 else frames_of(sc,w))):
        if sc!='s0' and g: f=calm(f)
        key=(f,sc=='s0' and n<round((FULL+OFF)*FPS))
        if key!=last: raw=picture(*key); last=key
        enc.stdin.write(raw); i+=1
        if i%1800==0: print('at',i//FPS,'s',flush=True)
for n in range(N-i): enc.stdin.write(card.tobytes())
enc.stdin.close(); print('encoder',enc.wait())
