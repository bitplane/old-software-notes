"""cut.py OUT.mp4 - on the emulator machine: puts the film together from rec/, voice/ and timeline.json"""
import array,bisect,collections,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,30; w,h=1440,1058; AT=((W-w)//2,(H-h)//2); BACK=(20,20,26); INK=(222,222,228)       # 640x400 shown as 640x470, so circles are round
J=json.load(open('timeline.json')); tl=J['pic']; T=J['length']; r=22050; VF=f'fps=30,scale=640:400:flags=neighbor,scale=2560:1600:flags=neighbor,scale={w}:{h}:flags=area'
o=array.array('f',bytes(4*int((T+.1)*r)))
for l,a,b,t in J['voice']:
    with wave.open(f'voice/{l}.wav') as f: assert f.getframerate()==r; d=array.array('h',f.readframes(f.getnframes()))
    i,j=int(a*r),min(len(d),int(b*r)); k0=int(t*r); fade=int(.006*r)
    for k in range(i,j): o[k0+k-i]+=d[k]*min(1,(k-i)/fade,(j-k)/fade)
os.makedirs('final',exist_ok=True)
with wave.open('final/voice.wav','w') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
def one(k,t): return subprocess.run(['ffmpeg','-loglevel','error','-ss',str(t),'-i',f'rec/{k}.mkv','-frames:v','1','-vf',VF,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
def put(b): im=Image.new('RGB',(W,H),BACK); im.paste(Image.frombytes('RGB',(w,h),b),AT); return im
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'IntroCAD 2.0, Amiga, 1988',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
STILL={'*still':put(one('i4',3.0)),'*title':put(one('title',2)),'*card':card,'*page':put(Image.open('page-film.png').convert('RGB').tobytes())}
class Rec:
    def __init__(s,k): s.k=k; s.p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'rec/{k}.mkv','-vf',VF,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); s.n=-1; s.b=None; s.im=None; s.im_n=-1
    def at(s,u):
        n=max(0,round(u*FPS))
        while s.n<n:
            b=s.p.stdout.read(w*h*3)
            if len(b)<w*h*3: break
            s.b=b; s.n+=1
        if s.im_n!=s.n: s.im=put(s.b); s.im_n=s.n
        return s.im
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
def grid(im): x=np.asarray(im.resize((64,36),Image.BOX)).astype(np.float32)/255; return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722],np.float32)
starts=[p[3] for p in tl]; N=round(T*FPS)
def frames():
    old=None; g=None; rec=None
    for n in range(N):
        t=n/FPS; k,a,b,s,e=tl[max(0,bisect.bisect_right(starts,t+1e-6)-1)]
        if k in STILL: im=STILL[k]
        else:
            if rec is None or rec.k!=k:
                if rec: rec.close()
                rec=Rec(k)
            im=rec.at(a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1))
        if im is not old: g=grid(im); old=im
        yield im,g
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','final/voice.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
# No flicker: when much of the screen turns lighter or darker at once, that is shown only if it stays for STAY frames; what comes and goes quicker is left out, for MOST frames at the longest
STAY,MOST=int(os.environ.get('STAY','10')),int(os.environ.get('MOST','15')); HELD=[]; src=frames(); ahead=collections.deque(); shown=None; sg=None; raw=None; held=skipped=n=0
while True:
    while len(ahead)<STAY+1:
        f=next(src,None)
        if f is None: break
        ahead.append(f)
    if not ahead: break
    im,g=ahead.popleft(); new=True
    if shown is not None and im is not shown:
        c=abs(g-sg)>=.09
        if c.sum()>=5 and held<MOST: new=all((abs(q[1]-g)[c]<.06).mean()>=.75 for q in ahead)
    if new:
        if im is not shown: raw=im.tobytes(); shown=im; sg=g
        held=0
    else: held+=1; skipped+=1; HELD.append(n)
    enc.stdin.write(raw); n+=1
c=collections.Counter(int(x/30) for x in HELD); print('held by second',sorted(c.items(),key=lambda x:-x[1])[:25]); print('frames held to stop flicker',skipped,'of',n); enc.stdin.close(); print('encoder',enc.wait())
