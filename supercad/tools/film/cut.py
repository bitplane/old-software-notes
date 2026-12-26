"""cut.py OUT.mp4 - on the emulator machine: puts the film together from rec/film2.mkv, takes/ and timeline.json"""
import array,bisect,collections,json,os,subprocess,sys,wave
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/tmp/supercad-film/'); W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); OFF=1.5; FILM=R+'rec/film2.mkv'; SW,SH=640,400
J=json.load(open(R+'timeline.json')); TAKE=json.load(open(R+'work/takes.json')); tl=J['tl']; T=J['length']; r=22050
o=array.array('f',bytes(4*int((T+.1)*r)))
for l,a,b,t in J['voice']:
    with wave.open(f'{R}takes/{TAKE[l]}.wav') as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))
    i,j=int(a*r),min(len(d),int(b*r)); k0=int(t*r); fade=int(.006*r)
    for k in range(i,j): o[k0+k-i]+=d[k]*min(1,(k-i)/fade,(j-k)/fade)
with wave.open(R+'work/all.wav','w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(array.array('h',(max(-32767,min(32767,int(v))) for v in o)).tobytes())
def last():
    n=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',FILM],capture_output=True,text=True).stdout)
    return Image.frombytes('RGB',(SW,SH),subprocess.run(['ffmpeg','-loglevel','error','-ss',str(n-1),'-i',FILM,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout)
SHEET=last(); card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'SuperCAD, Atari ST, 1987',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
rec=subprocess.Popen(['ffmpeg','-loglevel','error','-i',FILM,'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1<<22); cur=[-1,None]
SHOW=json.load(open(R+'ok.json')); last_=[None,None,None]; held_=[None,None]       # frames in the middle of a redraw are left out, and the last whole one stays
def at(u):
    n=max(0,round((u+OFF)*FPS))
    while cur[0]<n:
        b=rec.stdout.read(SW*SH*3)
        if len(b)<SW*SH*3: break
        cur[0]+=1
        if cur[0]>=len(SHOW) or SHOW[cur[0]]==cur[0]: cur[1]=b
    if held_[0] is not cur[1]: held_[0]=cur[1]; held_[1]=Image.frombytes('RGB',(SW,SH),cur[1])
    return held_[1]
def weights(n,m):
    "how much of each of n dots lies in each of m pixels"
    q=n/m; return np.array([[max(0,min((i+1)*q,j+1)-max(i*q,j))/q for j in range(n)] for i in range(m)],np.float32)
WY,WX=weights(SH,1080),weights(SW,1728).T
def whole(im):
    "the whole screen, 2.7 times as large. Every pixel gets the share of the dots it covers"
    g=np.asarray(im.convert('L')).astype(np.float32); g=np.clip(WY@g@WX+.5,0,255).astype(np.uint8); o=Image.new('RGB',(W,H),BACK); o.paste(Image.fromarray(g).convert('RGB'),((W-1728)//2,0)); return o
def grid(im): x=np.asarray(im.resize((64,36),Image.BOX)).astype(np.float32)/255; return np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722],np.float32)
starts=[p[3] for p in tl]; N=round(T*FPS)
def frames():
    old=None; g=None
    for n in range(N):
        t=n/FPS; k,a,b,s,e,v=tl[max(0,bisect.bisect_right(starts,t+1e-6)-1)]
        im=card if k=='*card' else SHEET if k=='*sheet' else at(a+(b-a)*(min(1,(t-s)/(e-s)) if e>s else 1))
        if k!='*card':
            if last_[0] is not im or last_[1]!=v: last_[:]=[im,v,whole(im) if v[0]==2.7 else im.crop((v[1],v[2],v[1]+W//v[0],v[2]+H//v[0]))]
            im=last_[2]
        if im is not old: g=grid(im); old=im
        yield im,g
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'work/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','8','-x264-params','psy=0:deblock=-3,-3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
# No flicker: when much of the screen turns lighter or darker at once, that is shown only if it stays for STAY frames; what comes and goes quicker is left out, for MOST frames at the longest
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
        if im is not shown: raw=(im if im.size==(W,H) else im.resize((W,H),Image.NEAREST)).tobytes(); shown=im; sg=g
        held=0
    else: held+=1; skipped+=1
    enc.stdin.write(raw); n+=1
print('frames held to stop flicker',skipped,'of',n); enc.stdin.close(); print('encoder',enc.wait())
