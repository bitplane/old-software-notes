"""cut.py OUT.mp4 - runs on EMU_HOST: puts the film together from rec/, voice/ and plan/script.txt. Writes plan/timeline.json. Without OUT it only prints the times"""
import array,json,os,subprocess,sys,wave
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/tmp/cad-vantage-film/'); W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); OFF=0.; GAP=.42; TOP=2.6
SLOWK={'b6':1}|{i:1 for i in ('a2','a3','b1','b2','b3','b5')}          # shown at true speed
WAIT={'e2':1.6,'e5':1.7,'f3.3':.2}                                      # words that follow what they talk about, seconds
exec(open(R+'tune.py').read()) if os.path.exists(R+'tune.py') else None
ids=[l.split('|')[1] for l in open(R+'plan/script.txt') if l[0]!='#']; PH=json.load(open(R+'voice/phrases.json'))
SEG={}
for sc in ('f0','f1','f2','f3'):
    m=json.load(open(f'{R}shots/{sc}.json'))
    for (n,a),(_,b) in zip(m,m[1:]): i,_,k=n.partition('.'); SEG.setdefault(i,[]).append((int(k or 1),sc,a,b))
END=SEG['g3'][-1][3]-.3
T=.5; tl=[('f3',END,END,0,.5)]; voice=[]; table=[]
for i in ids:
    p=PH[i]; g=SEG.get(i) or [(1,'f3',END,END)]; t0=T
    for j,(k,sc,a,z) in enumerate(g):
        k2=g[j+1][0] if j+1<len(g) else len(p); v=p[k2-1]-p[k-1]; d=WAIT.get(i if k==1 else f'{i}.{k}',0); n=z-a
        s=min(max(1,n/max(v+d,.3)),SLOWK.get(i,TOP)); q=n/s
        voice.append((i,p[k-1],p[k2-1],T+d)); tl.append((sc,a,z,T,T+q)); b=max(q,v+d)
        if b>q: tl.append((sc,z-.03,z-.03,T+q,T+b))
        table.append((i,k,round(n,1),round(s,2),round(v,1),round(b-v-d,1))); T+=b
    e=3.6 if i=='h1' else GAP; tl.append((tl[-1][0],tl[-1][2],tl[-1][2],T,T+e)); T+=e
CARD=T; T+=3.5; json.dump(dict(tl=tl,voice=voice,card=CARD,length=T),open(R+'plan/timeline.json','w'))
q=[(round(b[3]-a[3]-a[2]+a[1],1),a[0]) for a,b in zip(voice,voice[1:])]; print('length %d:%04.1f'%divmod(T,60),'longest silences',sorted(q)[::-1][:6])
print('line part seconds speed voice quiet'); [print(*x,sep='  ') for x in table]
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
def picture(f):
    im=Image.frombytes('RGB',(1024,768),f); r,g,b=im.getpixel((1000,600))
    if r<60 and 90<g<130 and b>130: im=im.crop((0,0,768,576))      # the window isn't filling the screen yet: leave out what's round it
    o=Image.new('RGB',(W,H),BACK); o.paste(im.resize((1440,1080),Image.LANCZOS),(240,0)); return o.tobytes()
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'CAD Vantage 1.00, Windows, 1992',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
N=round(T*FPS); plan=[]
for n in range(round(CARD*FPS)):
    t=n/FPS; sc,a,b,s,e=next(x for x in reversed(tl) if x[3]<=t+1e-6); u=a+(b-a)*min(1,(t-s)/max(e-s,1e-6)); plan.append((sc,round((u+OFF)*FPS)))
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'voice/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
STRIP=1024*731*3; seen=None; since=0; shown=None        # the prompt at the bottom changes only when it has been still for a while, so it doesn't flicker
def calm(f):
    global seen,since,shown
    x=f[STRIP:]
    if x!=seen: seen=x; since=0
    else: since+=1
    if shown is None or since>=9: shown=x
    return f[:STRIP]+shown
first=next(frames_of('f3',[plan[0][1]])); groups=[]; last=raw=None; i=0
for x in plan:
    if groups and groups[-1][0]==x[0]: groups[-1][1].append(x[1])
    else: groups.append((x[0],[x[1]]))
for g,(sc,w) in enumerate(groups):
    for f in ([first]*len(w) if g==0 else frames_of(sc,w)):
        if g and sc!='f0': f=calm(f)
        if f!=last: raw=picture(f); last=f
        enc.stdin.write(raw); i+=1
        if i%1800==0: print('at',i//FPS,'s',flush=True)
for n in range(N-i): enc.stdin.write(card.tobytes())
enc.stdin.close(); print('encoder',enc.wait())
