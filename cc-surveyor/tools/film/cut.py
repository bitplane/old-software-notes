"""cut.py NAME OUT.mp4 [seconds...] - on the other machine: puts the film together from rec/NAME.mkv, rec/NAME.json and voice/. With a list of seconds it makes one picture of stills, OUT.png, instead. Writes timeline.json"""
import array,bisect,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,30; BACK=(0,0,0); INK=(222,222,228); FADE=10; STILL=1.6; r=22050; N=sys.argv[1]; OUT=sys.argv[2]
J=json.load(open(f'rec/{N}.json')); VL=json.load(open('voice/list.json')); R=J['rate']; F=J['length']; t0=J['t0']; LEAD=.8; GAP=.2
TEXT={(0,0,720),(0,96,504),(135,58,410),(280,156,440),(0,156,440),(0,0,688),(300,0,420),(330,40,390)}
voice=[]; t=LEAD
for k in range(3): voice.append((f'a1.{k}',t)); t+=VL[f'a1.{k}']+GAP
P=t+.2                    # the recording starts here in the film
FINAL=J['voice'][[v[0] for v in J['voice']].index('h5.0')][1]
voice+=[(i,P+s) for i,s in J['voice']]; END=P+F+STILL; T=END+4
json.dump(dict(voice=voice,lead=P,end=END,length=T),open('timeline.json','w'))
seg=[(f,a,k) for a,f,k in R if k]; starts=[q[0] for q in seg]
def real(x): f,a,k=seg[max(0,bisect.bisect_right(starts,x+1e-6)-1)]; return a+(x-f)*k-t0
views={True:[],False:[]}
J['view']=sorted(J['view']+[(44.45-P,(0,0,720),.5),(45.95-P,(330,40,390),.5),(47.85-P,(0,0,720),.5)],key=lambda q:q[0])      # back from the close-up of the layer list before it closes: boxes coming and going would be too much change so close up
for f,v,e in J['view']: views[tuple(v) in TEXT].append((f,tuple(v),e))
views[True].insert(0,(-1,(0,0,720),0)); views[False].insert(0,(-1,(0,0,640),0))
def view(x,text):
    V=views[text]; v=None; 
    for f,b,e in V:           # each goes over from wherever the picture was by then
        if f>x: break
        now=v
        if e and v is not None and not text:      # on the text screen a change of view is a fade, since letters sweeping past would flicker
            u=min(1,(x-f)/e); u=u*u*(3-2*u); w=tuple(p+(q-p)*u for p,q in zip(settle(V,f),b))
        else: w=b
        v=w
    return tuple(round(q,2) for q in v)
def settle(V,f):
    prev=[q for q in V if q[0]<f]; return prev[-1][1]
class Rec:
    def __init__(s,at=0): s.p=subprocess.Popen(['ffmpeg','-loglevel','fatal','-ss',str(at),'-i',f'rec/{N}.mkv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); s.n=-1; s.b=None; s.a=at
    def at(s,u):
        n=max(0,round((u-s.a)*FPS))
        while s.n<n:
            b=s.p.stdout.read(720*480*3)
            if len(b)<720*480*3: break
            s.b=b; s.n+=1
        return s.b
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
def kind(b):
    a=np.frombuffer(b,np.uint8).reshape(480,720,3)
    if not a.any(): return None
    return bool(a[:400,640:].any())
memo={}
def draw(b,text,v):
    if memo.get('k')==(b,text,v): return memo['im']
    w,h=(720,400) if text else (640,480); im=Image.frombytes('RGB',(720,480),b).crop((0,0,w,h)); d=(2*w,2*h); x,y,z=v
    if v==(0,0,w): q=im.resize(d,0)
    else: q=im.resize((4*w,4*h),0).resize(d,Image.BILINEAR,box=(max(0,4*x),max(0,4*y),min(4*w,4*(x+z)),min(4*h,4*(y+z*h/w))))
    o=Image.new('RGB',(W,H),BACK); o.paste(q,((W-d[0])//2,60)); memo.update(k=(b,text,v),im=o); return o
card=Image.new('RGB',(W,H),(20,20,26)); ImageDraw.Draw(card).text((W/2,H/2),'CC-SURVeyor 4, DOS, 1990',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
z=Rec(real(FINAL)-.2); fb=z.at(real(FINAL)); z.close(); first=draw(fb,False,(0,0,640)).copy()
seen=set()
def path(b,k,v,t):        # the program shows the name of its folder in a grey box at the bottom left while it saves: that must not be in the picture
    if k and v[1]+v[2]*400/720>384.3:
        i=(386*720+3)*3
        if b[i:i+3]==b'\xaa\xaa\xaa' and int(t) not in seen: seen.add(int(t)); print('FOLDER NAME IN THE PICTURE at %.1f'%t)
def frames(times):
    rec=Rec(); last=None; lk=None; lv=None; fade=0; old=None; shown=first
    for t in times:
        if t<P-FADE/2/FPS: yield first; continue
        if t>=END: yield card; continue
        x=min(max(0,t-P),F); b=rec.at(real(x)); k=kind(b)
        if k is None: yield shown; continue      # a black picture while the screen changes over
        im=draw(b,k,view(x,k)); v=view(x,k); path(b,k,v,t)
        if lk is None: lk=False; last=first
        if k!=lk or k and v!=lv: old=shown; fade=0 if len(sys.argv)>3 else FADE; lk=k
        lv=v
        if fade: fade-=1; shown=Image.blend(im,old,fade/FADE) if fade else im
        else: shown=im
        last=im; yield shown
    rec.close()
if len(sys.argv)>3:
    X=[float(q) for q in sys.argv[3:]]; c=3; o=Image.new('RGB',(640*c,390*-(-len(X)//c)),(90,0,90)); d=ImageDraw.Draw(o)
    for k,im in enumerate(frames(X)): o.paste(im.resize((640,360),Image.BOX),(k%c*640,k//c*390)); d.text((k%c*640+5,k//c*390+362),f'{X[k]:.1f} s',fill='white',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20))
    o.save(OUT); sys.exit()
o=array.array('f',bytes(4*int((T+.1)*r)))
for l,t in voice:
    with wave.open(f'voice/{l}.wav') as f: d=array.array('h',f.readframes(f.getnframes()))
    k0=int(t*r); n=len(d); fd=int(.006*r)
    for k in range(n): o[k0+k]+=d[k]*min(1,k/fd,(n-k)/fd)
os.makedirs('final',exist_ok=True)
with wave.open('final/voice.wav','w') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','final/voice.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','8','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',OUT],stdin=subprocess.PIPE)
last=None; n=0
for im in frames(k/FPS for k in range(round(T*FPS))):
    if im is not last: raw=im.tobytes(); last=im
    enc.stdin.write(raw); n+=1
enc.stdin.close(); print('encoder',enc.wait(),n,'length %d:%04.1f'%divmod(T,60))
