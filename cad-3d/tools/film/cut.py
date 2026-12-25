"""cut.py OUT.mp4 - on the machine with the emulator: puts the film together from rec/part1..3.mkv, takes/ and timeline.json"""
import array,bisect,collections,json,math,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/tmp/cad-3d-film/'); W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); SW,SH=640,400; N3=SW*SH*3
J=json.load(open(R+'timeline.json')); TAKE=json.load(open(R+'work/takes.json')); tl=J['tl']; T=J['length']; r=22050
o=array.array('f',bytes(4*int((T+.1)*r)))
for l,a,b,t in J['voice']:
    with wave.open(f'{R}takes/{TAKE[l]}.wav') as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))
    i,j=int(a*r),min(len(d),int(b*r)); k0=int(t*r); fade=int(.006*r)
    for k in range(i,j): o[k0+k-i]+=d[k]*min(1,(k-i)/fade,(j-k)/fade)
with wave.open(R+'work/all.wav','w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
REC={}
for k in {p[0] for p in tl if p[0]}:        # every frame is kept once, with a list of which frame shows when
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{R}rec/part{k}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); U=[]; ix=[]
    while len(b:=p.stdout.read(N3))==N3:
        if not U or b!=U[-1]: U.append(b)
        ix.append(len(U)-1)
    REC[k]=(U,ix); print('part',k,len(ix),'frames',len(U),'different',flush=True)
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'CAD-3D 1.0, Atari ST, 1986',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
def arrow(d,x1,y1,x2,y2):
    """a line with a head at each end, red with a thin dark edge; short ones have small heads"""
    L=math.hypot(x2-x1,y2-y1); u,v=(x2-x1)/L,(y2-y1)/L; h=min(34,L*.36); k=h*.6
    def go(c,e):
        q=max(0,h-e*.2); d.line((x1+u*q,y1+v*q,x2-u*q,y2-v*q),fill=c,width=10+2*e)
        for X,Y,s in ((x1,y1,1),(x2,y2,-1)): X-=s*u*e; Y-=s*v*e; m=h+2*e; n=k+1.6*e; d.polygon([(X,Y),(X+s*u*m-v*n,Y+s*v*m+u*n),(X+s*u*m+v*n,Y+s*v*m-u*n)],fill=c)
    go((30,0,0),4); go((225,40,25),0)
memo={}
def picture(k,t,view,marks):
    if not k: return card
    U,ix=REC[k]; i=ix[min(len(ix)-1,max(0,round(t*FPS)))]; key=(k,i,tuple(view),tuple(map(tuple,marks)))
    if memo.get('key')==key: return memo['im']
    z,x,y=view; im=Image.frombytes('RGB',(SW,SH),U[i]).crop((x,y,x+W//z,y+H//z)).resize((W,H),Image.NEAREST)
    if marks:
        d=ImageDraw.Draw(im)
        for a in marks: arrow(d,*((c-q)*z for c,q in zip(a,(x,y,x,y))))
    memo.update(key=key,im=im); return im
def grid(im): x=np.asarray(im.resize((64,36),Image.BOX)).astype(np.float32)/255; return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722],np.float32)
starts=[p[3] for p in tl]; N=round(T*FPS)
def frames():
    old=None; g=None
    for n in range(N):
        t=n/FPS; k,a,b,s,e,v,m=tl[max(0,bisect.bisect_right(starts,t+1e-6)-1)]; im=picture(k,a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1),v,m)
        if im is not old: g=grid(im); old=im
        yield im,g
if __name__=='__main__':
    enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'work/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','8','-x264-params','psy=0:deblock=-3,-3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
    # No flicker: a big change of light is shown only if it stays for STAY frames; what comes and goes quicker is left out, for MOST frames at the longest
    STAY,MOST=int(os.environ.get('STAY','10')),int(os.environ.get('MOST','15')); src=frames(); ahead=collections.deque(); shown=None; sg=None; raw=None; held=skipped=n=0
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
        enc.stdin.write(raw); n+=1
    print('frames held to stop flicker',skipped,'of',n); enc.stdin.close(); print('encoder',enc.wait())
