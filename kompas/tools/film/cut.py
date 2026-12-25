"""cut.py OUT.mp4 - puts the film together from ~/tmp/kompas-learn/rec/*.mkv, takes/ and timeline.json"""
import array,collections,itertools,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/tmp/kompas-film/'); REC=os.path.expanduser('~/tmp/kompas-learn/rec/'); W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); SW,SH=1026,792; EASE=.3
J=json.load(open(R+'timeline.json')); TAKE=json.load(open(R+'work/takes.json')); tl=J['tl']; T=J['length']; r=22050
o=array.array('f',bytes(4*int((T+.1)*r)))
for l,a,b,t in J['voice']:
    with wave.open(f'{R}takes/{TAKE[l]}.wav') as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))
    i,j=int(a*r),min(len(d),int(b*r)); k0=int(t*r); fade=int(.006*r)
    for k in range(i,j): o[k0+k-i]+=d[k]*min(1,(k-i)/fade,(j-k)/fade)
with wave.open(R+'work/all.wav','w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'KOMPAS-3D LT V8 Plus, Windows, 2006',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
def clip(src,a,b):                          # every picture of a recording from a to b
    a=max(0,a); n=round((b-a)*FPS)+2
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-ss',f'{a:.3f}','-i',f'{REC}{src}.mkv','-frames:v',str(n),'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=1<<22); old=None
    for i in range(n):
        q=p.stdout.read(SW*SH*3)
        if len(q)<SW*SH*3: break
        if old is None or q!=old[0]: old=(q,Image.frombytes('RGB',(SW,SH),q))
        yield old[1]
    p.stdout.close(); p.wait()
def view(im,v):                             # a view may be wider than the program's window: then there is plain dark at the sides
    w,x,y=v; h=w*9/16; f=W/w
    if x>=0 and x+w<=SW: return im.resize((W,H),Image.LANCZOS,box=(x,y,x+w,min(SH,y+h)))
    x0,x1=max(0,x),min(1024,x+w); p,q=round((x0-x)*f),round((x1-x)*f); c=Image.new('RGB',(W,H),BACK); c.paste(im.resize((q-p,H),Image.LANCZOS,box=(x0,y,x1,min(SH,y+h))),(p,0)); return c
def pair(a,b,shift=0):
    c=Image.new('RGB',(W,H),BACK); w,h=352,396
    for i,(t) in enumerate((a,b)): im=next(clip('main',t,t)); c.paste(im.resize((W//2-4,H),Image.LANCZOS,box=(354+1.5,304,354+w-1.5,304+h)),(i*(W//2+4),0))
    return c
def grid(im): x=np.asarray(im.resize((64,36),Image.BOX)).astype(np.float32)/255; return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722],np.float32)
N=round(T*FPS)
def frames():
    n=0; pv=None; pend=None; psrc=None; oldim=None; oldv=None; out=None; g=None
    for k,(src,a,b,s,e,v) in enumerate(tl):
        end=round(e*FPS) if k+1<len(tl) else N
        if src[0]=='*':
            im=card if src=='*card' else pair(a,b); g_=grid(im); pv=None
            while n<end: yield im,g_,False; n+=1
            oldim=None; continue
        near=pv is not None and psrc==src and abs(a-pend)<1.2 and tuple(pv)!=tuple(v)      # same place in the recording: fade from view to view
        it=clip(src,a,b); have=-1; cur=None; i=0; s0=n/FPS
        while n<end:
            t=n/FPS; u=a+(b-a)*(min(1,max(0,(t-s)/(e-s))) if e>s else 1); want=int(round((u-a)*FPS))
            while have<want:
                f=next(it,None)
                if f is None: break
                cur=f; have+=1
            q=min(1,(t-s0+1/FPS)/EASE) if near else 1; vv=(tuple(v),q)      # a short fade from one view to the next, no glide: lines that sweep past would flicker
            if cur is not oldim or vv!=oldv: out=view(cur,v) if q>=1 else Image.blend(view(cur,pv),view(cur,v),q); g=grid(out); oldim,oldv=cur,vv
            yield out,g,near and t-s0<EASE; n+=1
        it.close(); pv,pend,psrc=v,b,src
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'work/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
# No flicker: when much of the screen turns lighter or darker at once, that is shown only if it stays for STAY frames; what comes and goes quicker is left out, for MOST frames at the longest
STAY,MOST=int(os.environ.get('STAY','10')),int(os.environ.get('MOST','15')); src=frames(); ahead=collections.deque(); shown=None; sg=None; raw=None; held=skipped=n=0
while True:
    while len(ahead)<STAY+1:
        f=next(src,None)
        if f is None: break
        ahead.append(f)
    if not ahead: break
    im,g,glide=ahead.popleft(); new=True; stay=list(itertools.takewhile(lambda q:not q[2],ahead))
    if shown is not None and im is not shown and not glide and stay:
        c=abs(g-sg)>=.09
        if c.sum()>=5 and held<MOST: new=all((abs(q[1]-g)[c]<.06).mean()>=.75 for q in stay)
    if new:
        if im is not shown: raw=im.tobytes(); shown=im; sg=g
        held=0
    else: held+=1; skipped+=1
    enc.stdin.write(raw); n+=1
print('frames held to stop flicker',skipped,'of',n); enc.stdin.close(); print('encoder',enc.wait())
