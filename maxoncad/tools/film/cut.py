"""cut.py OUT.mp4 - on the emulator machine: puts the film together from rec/, voice/, page.png and timeline.json. The program's points stay sharp: they're enlarged six times before the camera takes its part"""
import array,bisect,collections,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,30; w,h=640,512; UP=4; BACK=(20,20,26); INK=(222,222,228)
J=json.load(open('timeline.json')); tl=J['pic']; T=J['length']; r=22050; VF='fps=30,scale=640:512:flags=neighbor'
o=array.array('f',bytes(4*int((T+.1)*r)))
for l,a,b,t in J['voice']:
    with wave.open(f'voice/{l}.wav') as f: assert f.getframerate()==r; d=array.array('h',f.readframes(f.getnframes()))
    i,j=int(a*r),min(len(d),int(b*r)); k0=int(t*r); fade=int(.006*r)
    for k in range(i,j): o[k0+k-i]+=d[k]*min(1,(k-i)/fade,(j-k)/fade)
os.makedirs('final',exist_ok=True)
with wave.open('final/voice.wav','w') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'MaxonCAD 2.5, Amiga, 1994',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
P0=Image.open('page.png').convert('RGB'); page=Image.new('RGB',(P0.width+400,P0.height+400),(255,255,255)); page.paste(P0,(200,200)); CAM=J['cam']; MX,MY=160,20       # the dark border around the program's screen
def view(t):
    "what the camera sees at a time: (kind, (left, top, width))"
    i=max(0,max([j for j,c in enumerate(CAM) if c[0]<=t+1e-6],default=0)); c=CAM[i]
    if c[1]=='card': return 'card',None
    a=CAM[i-1][2] if i and CAM[i-1][1]==c[1] and CAM[i-1][2] else c[2]; D=c[3] if len(c)>3 else .8
    if i and CAM[i-1][1]==c[1] and c[0]-CAM[i-1][0]<(CAM[i-1][3] if len(CAM[i-1])>3 else .8): a=view(c[0]-1e-4)[1]
    e=min(1,max(0,(t-c[0])/D)); e=e*e*(3-2*e); return c[1],tuple(round(p+(q-p)*e,3) for p,q in zip(a,c[2]))
def draw(b,v):
    k,q=v
    if k=='card': return card
    if k=='page': x,y,n=q; return page.resize((W,H),Image.LANCZOS,box=(x+200,y+200,x+200+n,y+200+n*H/W))
    x,y,n=q; x+=MX; y+=MY; return b.resize((W,H),Image.BOX if n<700 else Image.LANCZOS,box=(x*UP,y*UP,(x+n)*UP,(y+n*H/W)*UP),reducing_gap=None)
class Rec:
    def __init__(s,k): s.k=k; s.p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'rec/{k}.mkv','-vf',VF,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); s.n=-1; s.b=None; s.im=None; s.old=None
    def at(s,u):
        n=max(0,round(u*FPS)); new=False
        while s.n<n:
            b=s.p.stdout.read(w*h*3)
            if len(b)<w*h*3: break
            s.b=b; s.n+=1
        if s.b!=s.old:
            c=Image.new('RGB',(w+2*MX,h+2*MY),BACK); c.paste(Image.frombytes('RGB',(w,h),s.b),(MX,MY)); s.im=c.resize((c.width*UP,c.height*UP),Image.NEAREST); s.old=s.b
        return s.im
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
def grid(im): x=np.asarray(im.resize((64,36),Image.BOX)).astype(np.float32)/255; return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722],np.float32)
starts=[p[3] for p in tl]; N=round(T*FPS)
def frames():
    last=None; g=None; rec=None; out=None
    for n in range(N):
        t=n/FPS; k,a,b,s,e=tl[max(0,bisect.bisect_right(starts,t+1e-6)-1)]; v=view(t); q=None
        if k[0]!='*':
            if rec is None or rec.k!=k:
                if rec: rec.close()
                rec=Rec(k)
            q=rec.at(a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1))
        if last is None or q is not last[0] or v!=last[1]:
            cam=last is not None and v!=last[1]; out=draw(q,v); g=grid(out); out.cam=cam; last=(q,v)
        yield out,g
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
        if c.sum()>=5 and held<MOST and not getattr(im,'cam',False): new=all((abs(q[1]-g)[c]<.06).mean()>=.75 for q in ahead)
    if new:
        if im is not shown: raw=im.tobytes(); shown=im; sg=g
        held=0
    else: held+=1; skipped+=1; HELD.append(n)
    enc.stdin.write(raw); n+=1
c=collections.Counter(int(x/30) for x in HELD); print('held by second',sorted(c.items(),key=lambda x:-x[1])[:25]); print('frames held to stop flicker',skipped,'of',n); enc.stdin.close(); print('encoder',enc.wait())
