"""cut.py OUT.mp4 - on the emulator machine: puts the film together from rec/, voice/ and timeline.json. With a list of seconds after OUT it makes a sheet of stills instead"""
import array,bisect,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1920,1080,30; w,h=1440,1080; BACK=(20,20,26); INK=(222,222,228); EASE=1.3; RW,RH=1280,960
J=json.load(open('timeline.json')); tl=J['pic']; T=J['length']; r=22050; FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
class Rec:
    def __init__(s,k): s.k=k; s.p=subprocess.Popen(['ffmpeg','-loglevel','fatal','-i',f'rec/{k}.mkv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); s.n=-1; s.b=None
    def at(s,u):
        n=max(0,round(u*FPS))
        if n<s.n: s.p.stdout.close(); s.p.kill(); s.p.wait(); s.__init__(s.k)
        while s.n<n:
            b=s.p.stdout.read(RW*RH*3)
            if len(b)<RW*RH*3: break
            s.b=b; s.n+=1
        return s.b
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'FastCAD 32 5.16, Windows, 1998',font=ImageFont.truetype(FONT,50),fill=INK,anchor='mm')
JUMP=set(range(1,len(tl)))      # every change of view is a cut: gliding makes the thin lines shimmer
def view(i,t):
    v=np.array(tl[i][5],float); j=i
    while j>0 and tl[j-1][5]==tl[i][5] and j not in JUMP: j-=1      # j: where this view began
    if j==0 or j in JUMP: return v
    u=(t-tl[j][3])/EASE
    if u>=1: return v
    u=u*u*(3-2*u); return np.array(tl[j-1][5],float)*(1-u)+v*u
seen=[]
recs={}; memo=[None,None,None]
def frame(t):
    i=max(0,bisect.bisect_right([p[3] for p in tl],t+1e-6)-1); k,a,b,s,e,_=tl[i]
    if k=='*card': return card
    if k not in recs: recs.clear(); recs[k]=Rec(k)
    if any(x<=t<=y for x,y in J['calm']): t=max(s,int(t*5+1e-6)/5)      # where the screen changes too fast: five pictures a second
    q=recs[k].at(a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1)); v=tuple(np.round(view(i,t),4))
    note=next((x for a_,b_,x in J['notes'] if a_<=t<b_),'')
    if memo[0]==q and memo[1]==(v,note): return memo[2]
    A=np.frombuffer(q,np.uint8).reshape(RH,RW,3); mw,mh=RW,RH
    x,y,z,u=v; W1,H1=w,round(w*u/z*.75)
    if H1>h: W1,H1=round(w*h/H1),h
    a,b_,c,d=max(0,int(mw*x)-1),max(0,int(mh*y)-1),min(mw,int(mw*(x+z))+2),min(mh,int(mh*(y+u))+2); g=4 if z>.5 else 8; im=Image.fromarray(A[b_:d,a:c]).resize(((c-a)*g,(d-b_)*g),0)
    big=im.resize((W1,H1),Image.BOX,box=(g*(mw*x-a),g*(mh*y-b_),min(im.size[0],g*(mw*(x+z)-a)),min(im.size[1],g*(mh*(y+u)-b_)))); o=Image.new('RGB',(W,H),BACK); o.paste(big,((W-W1)//2,(H-H1)//2))
    if note: ImageDraw.Draw(o).multiline_text((1700,H/2),note,font=ImageFont.truetype(FONT,36),fill=INK,anchor='lm',spacing=14)
    memo[:]=[q,(v,note),o]; return o
if len(sys.argv)>2:
    X=[float(x) for x in sys.argv[2:]]; c=5; o=Image.new('RGB',(480*c,296*-(-len(X)//c)),(90,0,90)); d=ImageDraw.Draw(o)
    for k,x in enumerate(X): o.paste(frame(x).resize((480,270),Image.BOX),(k%c*480,k//c*296)); d.text((k%c*480+5,k//c*296+271),f'{x:.1f} s',fill='white',font=ImageFont.truetype(FONT,20))
    o.save(sys.argv[1]); print('unsafe',seen); sys.exit()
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
enc.stdin.close(); print('encoder',enc.wait(),n+1,'unsafe',seen[:20],len(seen))
