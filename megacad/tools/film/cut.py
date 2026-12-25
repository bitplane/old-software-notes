"""cut.py [--from S --to S] OUT.mp4 - puts the film together: recordings, pictures and voice, by plan.py's timeline"""
import sys,os,subprocess,wave,array,bisect,argparse
sys.path[:0]=[os.path.expanduser('~/tmp/megacad-film/film')]; import plan,stills
from PIL import Image
R=plan.R; W,H=1920,1080; FPS=30; BACK=stills.BACK
ap=argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--from',dest='a',type=float,default=0); ap.add_argument('--to',dest='b',type=float,default=1e9); ap.add_argument('--crf',default='15'); ap.add_argument('--audio',action='store_true'); A=ap.parse_args()
class Rec:        # reads a recording forwards, one frame at a time
    def __init__(s,sc): s.p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{R}rec/{sc}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); s.n=-1; s.f=None; s.im=None; s.full=None; s.view=None; s.lapse=plan.lapses(sc); s.rings=plan.json.load(open(f'{R}rec/{sc}.json'))['rings']; s.ring=None
    def at(s,t):
        for a,b,N in s.lapse:
            if a<=t<b: t=N[bisect.bisect_right(N,t)-1]; break      # between two strokes, never in the middle of one
        n=max(0,round(t*FPS))
        if n<=s.n: return s.im
        while s.n<n:
            b=s.p.stdout.read(1440*960*3)
            if len(b)<1440*960*3: break
            s.f=b; s.n+=1
        s.im=Image.frombytes('RGB',(1440,960),s.f); s.full=None; return s.im
    def seen(s,t,view):
        """the film's picture at t: whole, or a part of the screen made larger"""
        s.at(t)
        q=next((tuple(r[2:]) for r in s.rings if r[0]<=t<=r[1]-.5),None)
        if s.full is None or view!=s.view or q!=s.ring:
            im=stills.ringed(s.im,q) if q else s.im; s.full=stills.closer(im,view) if view else stills.framed(im); s.view=view; s.ring=q
        return s.full
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
tl,voice,T=stills.whole_film()       # tl: (kind, from, to, starts, ends)
caps=stills.captions(voice)
N=round(T*FPS); print('length %d:%04.1f'%divmod(T,60)); assert T<480
def audio(f):
    r=22050; o=array.array('f',bytes(4*int((T+.1)*r)))
    for l,a,b,t in voice:
        with wave.open(f'{R}takes/{plan.TAKE[l]}.wav') as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))
        i,j=int(a*r),min(len(d),int(b*r)); k0=int(t*r); fade=int(.006*r)
        for k in range(i,j): g=min(1,(k-i)/fade,(j-k)/fade); o[k0+k-i]+=d[k]*g
    with wave.open(f,'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
os.makedirs(R+'film/out',exist_ok=True); audio(R+'film/out/voice.wav')
if A.audio: sys.exit()
n0,n1=round(A.a*FPS),min(N,round(A.b*FPS)); starts=[p[3] for p in tl]
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(n0/FPS),'-i',R+'film/out/voice.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf',A.crf,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',A.out],stdin=subprocess.PIPE)
import numpy as np, collections
def grid(im):       # how light each of 64x36 places is
    x=np.asarray(im.resize((64,36),Image.BOX)).astype(np.float32)/255; return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722],np.float32)
def frames():
    rec=None; name=None; last=None; g=None
    for n in range(n0,n1):
        t=n/FPS; i=max(0,bisect.bisect_right(starts,t+1e-6)-1); k,a,b,s,e=tl[i]; u=a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1)
        if k.startswith('*'): im=stills.frame(k,u)
        else:
            if name!=k:
                if rec: rec.close()
                rec=Rec(k); name=k
            im=rec.seen(u,stills.view(t))
        if im is not last: g=grid(im); last=im
        yield im,g
    if rec: rec.close()
# No flicker: when much of the screen (5 places or more) turns lighter or darker at once, that is shown only if it stays for STAY frames; what comes and goes quicker is left out, for MOST frames at the longest
STAY,MOST=10,15; src=frames(); ahead=collections.deque(); shown=None; sg=None; raw=None; held=0; skipped=0; n=n0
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
    else: held+=1; skipped+=1
    c=stills.strip(caps,n/FPS); enc.stdin.write(raw if c is None else raw[:3*W*stills.ROW]+c)
    if n%1800==0: print('at %.0f s'%(n/FPS),flush=True)
    n+=1
print('frames held to stop flicker',skipped,'of',n-n0)
enc.stdin.close(); print('encoder',enc.wait()); print('finished')
