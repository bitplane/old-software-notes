"""cut.py [OUT.mp4] - puts the film together from rec/film1, voice/ and plan/. Without a name it only prints the timing. Writes plan/timeline.json"""
import array,json,os,re,subprocess,sys,wave
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/tmp/arcon-film/'); W,H,FPS=1920,1080,30; w0,h0=1280,720; BACK=(20,20,26); INK=(222,222,228); OFF=float(os.environ.get('OFF','.12')); GAP=.5; QUIET=6.4
TRUE='t2 t3 v2 r2'.split()      # these stay at true speed
lines=[l.rstrip('\n').split('|') for l in open(R+'plan/script.txt') if l[0]!='#']; ids=[l[1] for l in lines]
SPEED={l.split()[0]:float(l.split()[1]) for l in open(R+'plan/speeds.txt') if l.strip()}
def dur(l):
    with wave.open(f'{R}voice/{l}.wav') as w: return w.getnframes()/w.getframerate()
HOLD={}; AT={}; SKIP={}     # the picture waits at this command until so long before the line ends
SEC={}; MARK={}; cur=None; last=0
for l in open(R+'rec/film1.txt'):
    if l.startswith('#mark'): MARK[l.split()[1]]=last; continue
    if l[0]=='#': new=l[1:].split()[0]; continue
    m=re.match(r' *([\d.]+) +([\d.]+)  ',l)
    if not m: continue
    a=float(m[1])
    if cur!=new: SEC[new]=[a,a]; cur=new
    last=a+float(m[2]); SEC[cur][1]=last
    if cur=='p1' and l.rstrip().endswith('  c 67 63'): SKIP['p1']=[last-.62,0]          # the save window shows a folder, so the film leaves it out
    if cur=='p1' and l.rstrip().endswith('  c 375 236'): SKIP['p1'][1]=last+.9
    if cur in HOLD and l.rstrip().endswith('  '+HOLD[cur][0]): AT[cur]=a
END=MARK['p6']+.9
T=.6; tl=[]; voice=[]
for l in ids:
    v=dur(l); t0=0. if l=='a1' else T; voice.append((l,T))
    if l=='a1': b=v+(GAP); tl.append((END,END,t0,T+b)); T+=b; continue
    a,z=SEC[l]; x,y=SKIP.get(l,(z,z)); z-=y-x; k=1 if l in TRUE else SPEED.get(l,1); SPEED[l]=k; n=(z-a)/k; T0=T
    if l in AT and v-HOLD[l][1]>(AT[l]-a)/k: p=AT[l]-.3; w=v-HOLD[l][1]; m=(p-a)/k; tl+=[(a,p,T,T+m),(p-.04,p-.04,T+m,T+w)]; T+=w; a=p; n=(z-a)/k
    if l in SKIP: tl+=[(a,x,T,T+(x-a)/k),(y,z+y-x,T+(x-a)/k,T+n)]; z+=y-x
    else: tl.append((a,z,T,T+n))
    b=max(n,v+GAP-(T-T0))
    if b>n: tl.append((z-.03,z-.03,T+n,T+b))
    T+=b
tl.append((END,END,T,T+3)); T+=3; CARD=T; T+=3.5; json.dump(dict(tl=tl,voice=voice,card=CARD,length=T,speed=SPEED,sec=SEC),open(R+'plan/timeline.json','w'))
q=[(round(b[1]-a[1]-dur(a[0]),1),a[0]) for a,b in zip(voice,voice[1:])]; print('length %d:%04.1f'%divmod(T,60),'longest silences',sorted(q)[::-1][:8])
for l,t in voice:
    s=SEC.get(l,[0,0]); print(l,'%d:%04.1f'%divmod(t,60),'voice %.1f'%dur(l),'steps %.1f x%.2f'%(s[1]-s[0],SPEED.get(l,1)))
if len(sys.argv)<2: sys.exit()
r=22050; o=array.array('h',bytes(2*int(T*r)))
for l,t in voice:
    with wave.open(f'{R}voice/{l}.wav') as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))
    k=int(t*r); o[k:k+len(d)]=d
with wave.open(R+'voice/all.wav','w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(o.tobytes())
B=w0*h0*3
def one(u): return subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{u+OFF:.3f}','-i',R+'rec/film1.mkv','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
def big(f): return Image.frombytes('RGB',(w0,h0),f).resize((W,H),Image.LANCZOS).tobytes()
sheet=big(one(END)); card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'ArCon+ 5.0, Windows, 2004',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm'); card=card.tobytes()
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'voice/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
rec=subprocess.Popen(['ffmpeg','-loglevel','error','-i',R+'rec/film1.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); n=-1; f=raw=None; shown=-1
for i in range(round(T*FPS)):
    t=i/FPS
    if t>=CARD: enc.stdin.write(card); continue
    a,b,s,e=next(x for x in reversed(tl) if x[2]<=t+1e-6)
    if a==END: enc.stdin.write(sheet); continue
    u=round((a+(b-a)*min(1,(t-s)/max(e-s,1e-6))+OFF)*FPS)
    while n<u:
        g=rec.stdout.read(B)
        if len(g)<B: break
        f=g; n+=1
    if n!=shown: raw=big(f); shown=n
    enc.stdin.write(raw)
    if i%1800==0: print('at',i//FPS,'s',flush=True)
enc.stdin.close(); print('encoder',enc.wait())
