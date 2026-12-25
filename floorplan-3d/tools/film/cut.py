"""cut.py OUT.mp4 - on the emulator machine: puts the film together from rec/, takes/ and work/timeline.json. With seconds after OUT.png it makes a sheet of stills instead"""
import array,bisect,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,30; PW,PH=1620,1080; BACK=(20,20,26); INK=(222,222,228); RW,RH=1440,960
J=json.load(open('work/timeline.json')); tl=J['pic']; T=J['length']; r=22050; FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; NS={}
q=open('film/scenes.txt').read(); exec(q[q.index('FOUR='):],NS); FOUR=NS['FOUR']; REC=next(p[0] for p in tl if p[0][0]!='*')
class Rec:
    def __init__(s,k,a=0): s.k=k; s.o=max(0,int(a)-1); s.p=subprocess.Popen(['ffmpeg','-loglevel','fatal','-ss',str(s.o),'-i',f'rec/{k}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); s.n=-1; s.b=None
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
    def at(s,u):
        n=max(0,round((u-s.o)*FPS))
        if n<s.n or n>s.n+300: s.close(); s.__init__(s.k,u); n=max(0,round((u-s.o)*FPS))
        while s.n<n:
            b=s.p.stdout.read(RW*RH*3)
            if len(b)<RW*RH*3: break
            s.b=b; s.n+=1
        return s.b
def text(s): im=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(im).text((W/2,H/2),s,font=ImageFont.truetype(FONT,50),fill=INK,anchor='mm'); return im
card=text('FloorPlan 3D 7, Windows, 2002')
def shape(im,box):
    x,y,w,*q=box; h=q[0] if q else w*2/3; k=min(PW/w,PH/h); W1,H1=round(w*k),round(h*k); m=max(1,round(k+.4)); q=im.crop((int(x),int(y),min(RW,int(x+w+1.99)),min(RH,int(y+h+1.99))))
    q=q.resize((q.width*m*2,q.height*m*2),0); s=m*2; fx,fy=x-int(x),y-int(y); q=q.resize((W1,H1),Image.LANCZOS if k<1.6 else Image.BOX,box=(fx*s,fy*s,min(q.width,(fx+w)*s),min(q.height,(fy+h)*s))); o=Image.new('RGB',(W,H),BACK); o.paste(q,((W-W1)//2,(H-H1)//2)); return o
_f={}
def four(u):
    n=sum(u>=a-1e-6 for a,_ in FOUR); 
    if n not in _f:
        o=Image.new('RGB',(W,H),BACK)
        for i,(_,t) in enumerate(FOUR[:n]):
            R=Rec(REC,t); im=Image.frombytes('RGB',(RW,RH),R.at(t)).crop((2,106,308,900)); R.close(); q=im.resize((im.width*4,im.height*4),0).resize((round(306*1.32),round(794*1.32)),Image.LANCZOS); o.paste(q,(144+i*412,16))
        _f[n]=o
    return _f[n]
rec=None; memo=[None,None]
def frame(t):
    global rec
    i=max(0,bisect.bisect_right([p[3] for p in tl],t+1e-6)-1); k,a,b,s,e,v=tl[i]; u=a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1)
    if k=='*card': return card
    if k=='*four': return four(u)
    if rec is None: rec=Rec(k,u)
    q=rec.at(u)
    if memo[0]==(q,v): return memo[1]
    memo[:]=[(q,v),shape(Image.frombytes('RGB',(RW,RH),q),v)]; return memo[1]
if len(sys.argv)>2:
    X=[float(x) for x in sys.argv[2:]]; c=5; o=Image.new('RGB',(576*c,350*-(-len(X)//c)),(90,0,90)); d=ImageDraw.Draw(o)
    for k,x in enumerate(X): o.paste(frame(x).resize((570,321),Image.BOX),(k%c*576,k//c*350)); d.text((k%c*576+5,k//c*350+323),f'{x:.1f} s',fill='white',font=ImageFont.truetype(FONT,20))
    o.save(sys.argv[1]); sys.exit()
o=array.array('f',bytes(4*int((T+.1)*r)))
for f,t in J['voice']:
    with wave.open(f) as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))
    k0=int(t*r); n=len(d); fade=int(.006*r)
    for k in range(n): o[k0+k]+=d[k]*min(1,k/fade,(n-k)/fade)
with wave.open('film/out/voice.wav','w') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','film/out/voice.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','10','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
last=None
for n in range(round(T*FPS)):
    im=frame(n/FPS)
    if im is not last: raw=im.tobytes(); last=im
    enc.stdin.write(raw)
enc.stdin.close(); print('encoder',enc.wait(),n+1)
