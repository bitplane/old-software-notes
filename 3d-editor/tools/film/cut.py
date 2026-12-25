"""cut.py OUT.mp4 - on $EMU_HOST: puts the film together from rec/, voice/ and timeline.json. With a list of seconds after OUT it makes a sheet of stills instead"""
import array,bisect,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,30; RW,RH=1024,768; INK=(222,222,228); BACK=(20,20,26)
J=json.load(open('timeline.json')); tl=J['pic']; T=J['length']; r=22050; FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
class Rec:
    def __init__(s,k,n=0): s.k=k; s.p=subprocess.Popen(['ffmpeg','-loglevel','fatal','-ss',f'{max(0,(n-.5)/FPS):.4f}','-i',f'rec/{k}.mkv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); s.n=n-1; s.b=None
    def at(s,u):
        n=max(0,round(u*FPS))
        if n<s.n or n>s.n+300: s.p.stdout.close(); s.p.kill(); s.p.wait(); s.__init__(s.k,n)
        while s.n<n:
            b=s.p.stdout.read(RW*RH*3)
            if len(b)<RW*RH*3: break
            s.b=np.frombuffer(b,np.uint8).reshape(RH,RW,3); s.n+=1
        return s.b
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'3D Editor 2.16, Acorn RISC OS, 1994',font=ImageFont.truetype(FONT,50),fill=INK,anchor='mm'); card=np.array(card)
def show(A,x,y,z,w=W,h=H):
    "a piece of the screen from x,y, every dot z by z; black where the screen ends"
    nw,nh=-(-w//z),-(-h//z); o=np.zeros((nh,nw,3),np.uint8); x1,y1=max(0,x),max(0,y); x2,y2=min(RW,x+nw),min(RH,y+nh); o[y1-y:y2-y,x1-x:x2-x]=A[y1:y2,x1:x2]; return o.repeat(z,0).repeat(z,1)[:h,:w]
recs={}; memo=[None,None]
def grab(k,u,pool='a'):
    if pool not in recs or recs[pool].k!=k: recs[pool]=Rec(k,max(0,round(u*FPS)))
    return recs[pool].at(u)
def frame(t):
    i=max(0,bisect.bisect_right([p[3] for p in tl],t+1e-6)-1); k,a,b,s,e,v=tl[i]
    if k=='*card': return card
    u=a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1); key=(k,max(0,round(u*FPS)),tuple(map(str,v)))
    if memo[0]==key: return memo[1]
    if v[0]=='two':            # two still pictures side by side
        o=np.zeros((H,W,3),np.uint8)
        for m,(q,x) in enumerate(((v[1],0),(v[2],W//2))): o[28:1052,x+4*m:x+956+4*m]=show(grab(k,q,'b'),81,0,2,956,1024)
    else: o=show(grab(k,u),*v)
    memo[:]=[key,o]; return o
if len(sys.argv)>2:
    X=[float(x) for x in sys.argv[2:]]; c=5; o=Image.new('RGB',(480*c,296*-(-len(X)//c)),(90,0,90)); d=ImageDraw.Draw(o)
    for k,x in enumerate(X): o.paste(Image.fromarray(frame(x)).resize((480,270),Image.BOX),(k%c*480,k//c*296)); d.text((k%c*480+5,k//c*296+271),f'{x:.1f} s',fill='white',font=ImageFont.truetype(FONT,20))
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
