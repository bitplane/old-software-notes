"""cut.py OUT.mp4 - on EMU_HOST: puts the film together from rec/, voice/ and timeline.json. With a list of seconds after OUT it writes stills to stills/ instead"""
import array,bisect,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,30; w,h=1440,1080; AT=((W-w)//2,0); BACK=(20,20,26); INK=(222,222,228); EASE=.5
J=json.load(open('timeline.json')); tl=J['pic']; T=J['length']; r=22050
class Rec:
    def __init__(s,k): s.k=k; s.p=subprocess.Popen(['ffmpeg','-loglevel',"fatal","-i",f'rec/{k}.mkv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); s.n=-1; s.b=None; s.pool={}
    def at(s,u):
        n=max(0,round(u*FPS))
        if n<s.n: s.p.stdout.close(); s.p.kill(); s.p.wait(); s.__init__(s.k)
        while s.n<n:
            b=s.p.stdout.read(640*480*3)
            if len(b)<640*480*3: break
            s.b=b; s.n+=1
        return s.b
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'Rad CAD 1.01, DOS, 1990',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
views=[]      # how close the picture is: goes over in EASE seconds, but jumps where the picture itself jumps to something else
for k,p in enumerate(tl): views.append((p[3],p[5]))
JUMP={i for i,p in enumerate(tl) if i and (tl[i-1][0]!=p[0] or tuple(p[5])==(242,241,160) or tuple(tl[i-1][5])==(242,241,160))}
def view(i,t):
    v=np.array(tl[i][5],float)
    if i==0: return v
    j=i
    while j>0 and tl[j-1][5]==tl[i][5] and j not in JUMP: j-=1      # j: where this view began
    if j==0 or j in JUMP: return v
    u=(t-tl[j][3])/EASE
    if u>=1: return v
    u=u*u*(3-2*u); return np.array(tl[j-1][5],float)*(1-u)+v*u
recs={}; memo=[None,None,None]
R0,R1,C0,C1=457,479,530,639; strip=dict(k=None,t=-9,s=None,n=0)
def calm(q,t,k):
    """the program wipes and writes its position numbers many times a second. They're shown complete only, and change three times a second at the most"""
    a=np.frombuffer(q,np.uint8).reshape(480,640,3); s=a[R0:R1,C0:C1].copy(); on=np.flatnonzero((s.sum(2)>300).any(0)); full=len(on)>0 and on[0]<14 and on[-1]>74
    if strip['k']!=k or strip['s'] is None: strip.update(k=k,s=s,t=-9,n=0)
    strip['n']=0 if len(on) else strip['n']+1
    if (s!=strip['s']).any() and (full or strip['n']>8) and t-strip['t']>=.33: strip.update(s=s,t=t)
    if (s==strip['s']).all(): return q
    a=a.copy(); a[R0:R1,C0:C1]=strip['s']; return a.tobytes()
def frame(t):
    i=max(0,bisect.bisect_right([p[3] for p in tl],t+1e-6)-1); k,a,b,s,e,_=tl[i]
    if k=='*card': return card
    if k not in recs: recs.clear(); recs[k]=Rec(k)
    q=recs[k].at(a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1)); v=tuple(np.round(view(i,t),3))
    q=calm(q,t,k)
    if memo[0]==q and memo[1]==v: return memo[2]
    im=Image.frombytes('RGB',(640,480),q); x,y,z=v; big=im.resize((2560,1920),0).resize((w,h),Image.BOX if z>300 else Image.BILINEAR,box=(max(0,4*x),max(0,4*y),min(2560,4*(x+z)),min(1920,4*(y+z*.75)))); o=Image.new('RGB',(W,H),BACK); o.paste(big,AT); memo[:]=[q,v,o]; return o
if len(sys.argv)>2:
    os.makedirs('stills',exist_ok=True); X=[float(x) for x in sys.argv[2:]]; c=4; o=Image.new('RGB',(480*c,300*-(-len(X)//c)),(90,0,90)); d=ImageDraw.Draw(o)
    for k,x in enumerate(X): o.paste(frame(x).resize((480,270),Image.BOX),(k%c*480,k//c*300)); d.text((k%c*480+5,k//c*300+273),f'{x:.1f} s',fill='white',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20))
    o.save(sys.argv[1]); sys.exit()
o=array.array('f',bytes(4*int((T+.1)*r)))
for l,a,b,t in J['voice']:
    with wave.open(f'voice/{l}.wav') as f: assert f.getframerate()==r; d=array.array('h',f.readframes(f.getnframes()))
    k0=int(t*r); n=len(d); fade=int(.006*r)
    for k in range(n): o[k0+k]+=d[k]*min(1,k/fade,(n-k)/fade)
with wave.open('final/voice.wav','w') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','final/voice.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','10','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
last=None
for n in range(round(T*FPS)):
    im=frame(n/FPS)
    if im is not last: raw=im.tobytes(); last=im
    enc.stdin.write(raw)
enc.stdin.close(); print('encoder',enc.wait(),n+1)
