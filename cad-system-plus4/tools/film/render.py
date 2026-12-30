"""python3 -I render.py OUT.mp4 [--stills t,t,..]  frames + cues + voice -> 1920x1080, 30 a second; keys below, a note panel at the right."""
import os,sys,json,struct,zlib,subprocess,wave; import numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1]; SW,VH,BAR=1500,972,108
pal=np.array(json.load(open('raw/pal.json')),np.uint8)
fr=[]; f=open('raw/film.raw','rb')
while (h:=f.read(4)): fr.append(f.read(struct.unpack('<I',h)[0]))
cues=json.load(open('raw/film.json'))
# screen coordinates below are in the 384x288 frame VICE hands over: the 320x200 screen starts at 32,40
X0,Y0=32,40
def img(n): return np.frombuffer(zlib.decompress(fr[n]),np.uint8).reshape(288,384)&127
def V(cx,cy,w): return (cx,cy,w)
FULL=V(192,140,340)
VIEWS=dict(menu=V(192,140,340),text=V(192,139,334),draw=V(192,140,336),feet=V(124,168,200),menuz=V(172,122,282),textz=V(192,134,328))
KEEP={c[2]:c[0]-1 for c in cues if c[1]=='keep'}
says={c[2]:c[0] for c in cues if c[1]=='say'}
FINAL=KEEP['final']
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F=lambda p,n:ImageFont.truetype(p,n)
BG=(16,18,24); DIM=(130,136,150); WHITE=(238,238,232); GOLD=(255,210,90)
COL=[(120,200,255),(150,230,140),(255,165,110)]
def bar(keys):
    I=Image.new('RGB',(1920,BAR),BG); d=ImageDraw.Draw(I); font=F(MONO,40)
    boxes=[]; x=0
    for k in reversed(keys):
        w=max(62,int(d.textlength(k,font=font))+28)
        if x+w>1420: break
        boxes.append((k,w)); x+=w+10
    d.text((40,54),'KEYS',font=F(SANS,30),fill=DIM,anchor='lm'); x=180
    for i,(k,w) in enumerate(reversed(boxes)):
        last=i==len(boxes)-1
        d.rounded_rectangle((x,20,x+w,88),10,fill=(245,245,235) if last else (86,90,104))
        d.text((x+w/2,54),k,font=font,fill=(20,20,20) if last else (235,235,235),anchor='mm'); x+=w+10
    return np.asarray(I)
def panel(p):
    I=Image.new('RGB',(1920-SW,VH),BG); d=ImageDraw.Draw(I); W=1920-SW
    d.line((0,30,0,VH-30),fill=(60,64,78),width=3)
    def t(x,y,s,font,n,fill=WHITE,anchor='lm'): d.text((x,y),s,font=F(font,n),fill=fill,anchor=anchor)
    t(36,70,'CAD System C+4',SANS,36,GOLD); t(36,116,'Commodore Plus/4',SANS,28,DIM)
    ROWS=[('ALONG','the table'),('BACK','from me'),('UP','off the ground')]
    def triple(y,vals,hl=0,step=118):
        for i,(a,b) in enumerate(ROWS):
            yy=y+i*step; on=hl==i+1
            if on: d.rounded_rectangle((22,yy-48,W-22,yy+56),12,fill=(48,54,72))
            t(40,yy-12,a,SANS,38,COL[i]); t(40,yy+30,b,SANS,24,DIM)
            t(W-44,yy+4,vals[i] if i<len(vals) else '–',MONO,62,WHITE if i<len(vals) else DIM,'rm')
    if not p: pass
    elif p[0]=='corner':
        n,vals=p[1],p[2]; hl=p[3] if len(p)>3 else 0
        t(36,230,'ONE CORNER' if n==0 else 'CORNER %d'%n,SANS,46)
        t(36,286,'is three numbers',SANS,30,DIM)
        triple(390,vals,hl)
        t(36,780,'in inches, in the order',SANS,26,DIM); t(36,816,'along, back, up',SANS,26,DIM)
    elif p[0]=='view':
        g=p[1]
        t(36,210,'WHERE I STAND',SANS,36); triple(292,g[0:3],step=96)
        t(36,600,'WHAT I LOOK AT',SANS,36); triple(682,g[3:6],step=96)
    elif p[0]=='join':
        t(36,230,'JOINING',SANS,46); t(36,286,'corner numbers',SANS,30,DIM)
        chains=[[]]
        for v in p[1]:
            if v=='0': chains.append([])
            else: chains[-1].append(v)
        chains=[c for c in chains if c]
        for i,c in enumerate(chains[-6:]):
            y=360+i*66; s='-'.join(c); n=40
            while d.textlength(s,font=F(MONO,n))>W-60: n-=2
            t(36,y,s,MONO,n,GOLD if i==len(chains[-6:])-1 else WHITE)
        t(36,800,'0 lifts the pencil',SANS,30,DIM)
    elif p[0]=='label':
        t(36,250,p[1],SANS,46,GOLD)
        for i,l in enumerate(p[2]): t(34,330+i*46,l,SANS,28,WHITE)
        t(36,620,'seen from the end',SANS,28,DIM)
    return np.asarray(I)
def screen(n,v):
    cx,cy,w=v; h=w*VH/SW
    im=img(n)
    big=np.pad(im,((200,200),(200,200)),constant_values=0).copy()
    xi=np.floor(cx-w/2+(np.arange(SW)+.5)*w/SW).astype(int); yi=np.floor(cy-h/2+(np.arange(VH)+.5)*h/VH).astype(int)
    out=pal[big[yi+200][:,xi+200]]
    # a thin rim of the machine's own border stays, beyond it the picture is dark
    out[:, (xi<X0-8)|(xi>=X0+320+8)]=BG; out[(yi<Y0-8)|(yi>=Y0+200+8)]=BG
    return out
def smooth(k): k=min(max(k,0),1); return k*k*(3-2*k)
def mix(a,b,k): return tuple(a[i]+(b[i]-a[i])*k for i in range(3))
def path(tour,t,D=1.6):
    v=tour[0][1]
    for t0,nv in tour[1:]:
        if t>=t0: v=mix(v,nv,smooth((t-t0)/D))
    return v
T=lambda i:says[i]/30
# opening: the whole drawing; the program's own title while it is named; the drawing again
WHOLE=V(192,140,336)
intro_end=says['b1']
def intro(i):
    t=i/30
    if T('a2')<=t<T('a3'):
        k=(t-T('a2'))
        return (0, path([(0,FULL),(.3,V(186,130,318)),(4.2,V(170,119,282)),(7.4,FULL)],k,2.6))
    a=path([(0,WHOLE),(.3,V(192,140,312)),(T('a3'),WHOLE),(T('a3')+2.0,V(160,142,262)),(T('a4'),WHOLE),(T('a4')+2.2,WHOLE)],t,2.4)
    return (FINAL,a)
keyc=[]; plan=[]; ci=0; pan=None; view=('menu',0); prev=VIEWS['menu']; vt=-9; keys=[]; lastkey=-99
def cur_view(t): return mix(prev,VIEWS[view[0]],smooth((t-vt)/1.0))
for i in range(len(fr)):
    t=i/30
    while ci<len(cues) and cues[ci][0]<=i:
        c=cues[ci]; ci+=1
        if c[1]=='view':
            prev=cur_view(t); view=(c[2],i); vt=t
            if c[2]=='draw': prev=VIEWS['draw'] if prev[2]>300 else prev
        elif c[1]=='panel': pan=c[2] or None
        elif c[1]=='key':
            if t-lastkey>2.5: keys=[]
            keys=(keys+[c[2]])[-24:]; lastkey=t
    if i<intro_end:
        n,v=intro(i); plan.append((n,v,None,()))
    else:
        v=cur_view(t)
        # a slow push on a finished drawing while it is talked about
        for k,kf in KEEP.items():
            a=kf-int(30*{'persp':5.5,'end':4,'old':3.5,'final':8}[k])
            if a<=i<=kf and view[0]=='draw':
                u=(i-a)/max(1,kf-a); v=(v[0],v[1],v[2]*(1-.06*np.sin(np.pi*u)))
        plan.append((i,v,pan,tuple(keys) if t-lastkey<3 else ()))
N=len(plan); print('frames',N,'seconds',round(N/30,1))
pc={}; kc={}
def frame(i):
    n,v,p,k=plan[i]
    pk=json.dumps(p)
    if pk not in pc: pc[pk]=panel(p)
    if k not in kc: kc[k]=bar(list(k))
    return np.vstack([np.hstack([screen(n,v),pc[pk]]),kc[k]])
if '--stills' in sys.argv:
    for s in sys.argv[sys.argv.index('--stills')+1].split(','):
        i=int(float(s)*30) if not s.startswith('f') else 0
        Image.fromarray(frame(i)).save('shots/still%s.png'%s)
    sys.exit()
p=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','cut/video.mp4'],stdin=subprocess.PIPE)
last=None; buf=None
for i in range(N):
    key=(plan[i][0] if plan[i][0] is None else fr[plan[i][0]],tuple(round(float(x),2) for x in plan[i][1]),json.dumps(plan[i][2]),plan[i][3])
    if key!=last: buf=frame(i).tobytes(); last=key
    p.stdin.write(buf)
p.stdin.close(); assert p.wait()==0
# the voice, each line where it was spoken
a=np.zeros(int(N/30*48000)+48000,np.float32)
for c in cues:
    if c[1]=='say':
        w=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice/%s.wav'%c[2],'-f','s16le','-ac','1','-ar','48000','-']),np.int16).astype(np.float32)
        o=c[0]*1600; a[o:o+len(w)]+=w
a=a[:N*1600]
w=wave.open('cut/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(np.clip(a,-32767,32767).astype(np.int16).tobytes()); w.close()
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','cut/voice.wav','-af','ebur128','-f','null','-'],stderr=subprocess.PIPE).stderr.decode(); I=float(e.split('I:')[-1].split()[0]); g=-16.4-I
subprocess.check_call(['ffmpeg','-v','error','-y','-i','cut/video.mp4','-i','cut/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=%.2fdB,alimiter=limit=0.76:level=false,aresample=48000,aformat=channel_layouts=stereo'%g,'-c:a','aac','-b:a','160k','-shortest','-map_metadata','-1','-movflags','+faststart',OUT])
print('ok',OUT)
