"""python3 -I render.py OUT.mp4 [--stills t,t,..]   raw frames + cues + voice -> 1920x1080, 30 a second.
The program's working time is shortened to fit the words; typing and the crosshair stay at the speed they were recorded."""
import os,sys,json,struct,zlib,subprocess,wave; import numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1]
pal=np.array(json.load(open('raw/pal.json')),np.uint8)
fr=[]; f=open('raw/film.raw','rb')
while (h:=f.read(4)): fr.append(f.read(struct.unpack('<I',h)[0]))
cues=json.load(open('raw/film.json'))
X0,Y0,A=36,35,0.9365      # the 320x200 screen inside VICE's 384x272 frame; a PAL pixel's width to height
def img(n): return np.frombuffer(zlib.decompress(fr[n]),np.uint8).reshape(272,384)&15
VIEWS=dict(full=(-4,-4,324,204),menu=(170,0,320,132),draw=(-3,32,216,203),tall=(-3,6,230,203),house=(18,40,206,156),
           door=(-3,84,180,203),text=(-4,96,324,204))
# ---- what the panel shows at every raw frame
lines={l.split('|')[0]:float(l.split('|')[2]) for l in open('script.txt') if l[0]!='#'}
def vlen(i):
    w=wave.open('voice/%s.wav'%i); return w.getnframes()/w.getframerate()
N=len(fr); state=[None]*N; act=[False]*N
typed=''; expl=''; sizes=[]; view='full'; a=0; ci=0; firef=-99; says={}; keep=None
for n in range(N):
    while ci<len(cues) and cues[ci][0]<=n:
        c=cues[ci]; ci+=1; k=c[1]
        if k=='say': says[c[2]]=n
        elif k=='act': a=c[2]
        elif k=='view': view=c[2]
        elif k=='note': expl=c[2][1]
        elif k=='new': typed=''
        elif k=='typed': typed=c[2]
        elif k=='key':
            ch=c[2]
            if ch=='\r': typed+='\n' if not typed.endswith('\n') else ''
            elif ch==';': typed=typed.rstrip('\n')+'\n;'
            else: typed+=ch
        elif k=='fire': firef=n
        elif k=='size': sizes=[s for s in sizes if s[0]!=c[2]]+[(c[2],c[3])]
        elif k=='keep': keep=n
    act[n]=bool(a); state[n]=(view,typed,expl,tuple(sizes),n-firef<12)
# a stretch where nothing moves is waiting too, even while somebody is at the controls
run=0
for n in range(1,N):
    run=run+1 if fr[n]==fr[n-1] else 0
    if run>12:
        for q in range(n-(3 if run==13 else 0),n+1): act[q]=False
# the zoom stays on a VERIFY answer exactly as long as the answer is on the screen
for c in cues:
    if c[1]=='view' and c[2]=='text':
        ref=img(c[0])
        def answer(n): return int((img(n)[35+100:35+185,36:356]!=ref[35+100:35+185,36:356]).sum())<350
        for n in range(max(0,c[0]-600),min(N,c[0]+900)):
            if answer(n): state[n]=('text',)+state[n][1:]
            elif state[n][0]=='text': state[n]=('draw',)+state[n][1:]
# the start-up screen with the maker's name and version
TITLE=int(open('raw/title.txt').read()) if os.path.exists('raw/title.txt') else keep
# ---- the timeline: (raw frame, speed)
out=[]; marks=[]
def intro(i,src,v0,v1,st):
    d=int(round((vlen(i)+lines[i])*30)); marks.append((len(out),i))
    for j in range(d): out.append((src,1.0,(v0,v1,j/max(1,d-1)),st))
final=state[keep]
blank=('full','','',(),False)
house=VIEWS['house']; near=(34,48,190,152)
intro('a1',keep,house,(24,44,200,154),('house','','',(),False))
intro('a2',TITLE,VIEWS['full'],(10,4,310,196),blank)
intro('a3',keep,near,(52,72,172,152),('house','','',(),False))
ids=list(says); bounds=[0]+[says[i] for i in ids[1:]]+[N]
for k,i in enumerate(ids):
    s,e=bounds[k],bounds[k+1]; D=int(round((vlen(i)+lines[i])*30))
    extra=i+'b' if i+'b' in lines else None
    if extra: after=D; D+=int(round((vlen(extra)+lines[extra])*30))
    runs=[]; n=s
    while n<e:
        m=n
        while m<e and act[m]==act[n]: m+=1
        runs.append((n,m,act[n])); n=m
    L=e-s; MIN=12
    removable=sum(max(0,m-n-MIN) for n,m,a in runs if not a)
    f=min(1,max(0,L-D)/removable) if removable else 0
    if i in os.environ.get("DBG","").split(): print([(m-n,int(a), int(sum(fr[q]!=fr[q-1] for q in range(n,m)))) for n,m,a in runs])
    marks.append((len(out),i)); c=0
    if extra: marks.append((len(out)+after,extra))
    # if the working frames alone still overrun the words, move somewhat faster too
    waitk=[0 if a else (m-n if m-n<=MIN else (m-n)-int(round((m-n-MIN)*f))) for n,m,a in runs]
    work=sum(m-n for n,m,a in runs if a)
    hurry=min(1.7,max(1.0,work/max(1,D-sum(waitk))))
    for (n,m,a),w in zip(runs,waitk):
        r=m-n; keepn=max(1,int(round(r/hurry))) if a else w
        sp=r/keepn
        for j in range(keepn):
            q=n+min(r-1,max(0,int((j+1)*sp+1e-6)-1)) if sp>1 else n+j
            out.append((q,1.0 if a else sp,None,None)); c+=1
    for j in range(D-c): out.append((e-1,1.0,None,None))
    print(i,'raw',round(L/30,1),'want',round(D/30,1),'got',round(max(c,D)/30,1),'fastest',round(max([1]+[x[1] for x in out[-max(c,D):]]),1))
marks.append((len(out),None)); print(' '.join('%s@%.1f'%(i,a/30) for a,i in marks if i))
M=len(out); print('frames',M,'seconds',round(M/30,1))
# ---- views glide into each other
def smooth(k): k=min(max(k,0),1); return k*k*(3-2*k)
def mix(a,b,k): return tuple(a[i]+(b[i]-a[i])*k for i in range(4))
rects=[]; cur='full'; prev=VIEWS['full']; t0=-99; last=VIEWS['full']
for i,(n,sp,iv,st) in enumerate(out):
    if iv:
        rects.append(mix(iv[0],iv[1],smooth(iv[2]))); last=rects[-1]; cur=None; continue
    v=state[n][0]
    if v!=cur: prev=last; cur=v; t0=i
    last=mix(prev,VIEWS[cur],smooth((i-t0)/27)); rects.append(last)
# a long still picture gets a slow push in, so that it never stands frozen
def sig(i):
    n,sp,iv,st=out[i]; s=st or state[n]
    return (tuple(round(x,1) for x in rects[i]),s[1:4])
IM={}
def pic(n):
    if n not in IM: IM[n]=img(n)
    return IM[n]
def same(i,j): return sig(i)==sig(j) and (out[i][0]==out[j][0] or int((pic(out[i][0])!=pic(out[j][0])).sum())<250)
i=0
while i<M:
    j=i+1
    while j<M and same(i,j): j+=1
    if j-i>80:
        x0,y0,x1,y1=rects[i]
        for k in range(i,j):
            u=-.11*(1-abs(2*(k-i)/(j-i)-1)); dx=(x1-x0)*u; dy=(y1-y0)*u
            rects[k]=(x0+dx/2,y0+dy/2,x1-dx/2,y1-dy/2)
    i=j
# ---- drawing
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FC={}
def F(p,n):
    if (p,n) not in FC: FC[p,n]=ImageFont.truetype(p,n)
    return FC[p,n]
BG=(20,22,30); DIM=(140,146,162); WHITE=(240,240,234); GOLD=(255,208,90)
SW=1500
def panel(st,fast):
    view,typed,expl,sizes,fire=st
    I=Image.new('RGB',(1920-SW,1080),(30,33,44)); d=ImageDraw.Draw(I); W=1920-SW
    d.text((28,44),'Home Designer 2.4',font=F(SANS,34),fill=GOLD,anchor='lm')
    d.text((28,88),'Commodore 128, 1987',font=F(SANS,27),fill=DIM,anchor='lm')
    d.line((28,122,W-28,122),fill=(70,76,96),width=3)
    d.text((28,160),'TYPED',font=F(SANS,28),fill=DIM,anchor='lm')
    d.rounded_rectangle((18,188,W-18,520),14,fill=(8,8,10))
    rows=[]
    for part in typed.upper().split('\n'):
        row=''
        for w in part.split(' '):
            if row and len(row)+1+len(w)>9: rows.append(row); row=w
            else: row=(row+' '+w) if row else w
        if row: rows.append(row)
    for k,r in enumerate(rows[-4:]):
        d.text((36,236+k*76),r,font=F(MONO,62),fill=(150,255,150) if r!=';' else GOLD,anchor='lm')
    y=556; row=''
    for w in expl.split(' '):
        t=(row+' '+w).strip()
        if d.textlength(t,font=F(SANS,27))>W-56: d.text((28,y),row,font=F(SANS,27),fill=WHITE,anchor='lm'); y+=38; row=w
        else: row=t
    if row: d.text((28,y),row,font=F(SANS,27),fill=WHITE,anchor='lm')
    d.rounded_rectangle((28,668,200,736),12,fill=(255,90,60) if fire else (70,74,90))
    d.text((114,702),'BUTTON',font=F(SANS,30),fill=(255,255,255) if fire else DIM,anchor='mm')
    if fast: d.text((W-28,702),'\u25b6\u25b6 faster',font=F(SANS,28),fill=GOLD,anchor='rm')
    if sizes:
        d.line((28,766,W-28,766),fill=(70,76,96),width=3)
        for k,(a,b) in enumerate(sizes):
            d.text((28,806+k*44),a,font=F(SANS,30),fill=DIM,anchor='lm'); d.text((W-28,806+k*44),b,font=F(SANS,30),fill=WHITE,anchor='rm')
    return np.asarray(I)
PAD=40
def screen(n,r):
    im=img(n); big=Image.fromarray(np.pad(pal[im],((PAD,PAD),(PAD,PAD),(0,0)),mode='edge'))
    x0,y0,x1,y1=r; w,h=x1-x0,y1-y0
    sy=min((SW-20)/(w*A),1064/h); ow,oh=int(round(w*A*sy)),int(round(h*sy))
    part=big.resize((ow,oh),Image.NEAREST,box=(X0+x0+PAD,Y0+y0+PAD,X0+x1+PAD,Y0+y1+PAD))
    I=Image.new('RGB',(SW,1080),BG); I.paste(part,((SW-ow)//2,(1080-oh)//2)); return np.asarray(I)
PC={}
def frame(i):
    n,sp,iv,st=out[i]; s=st or state[n]; fast=sp>1.7
    k=(s[1:],fast)
    if k not in PC: PC[k]=panel(s,fast)
    return np.hstack([screen(n,rects[i]),PC[k]])
if '--stills' in sys.argv:
    for t in sys.argv[sys.argv.index('--stills')+1].split(','):
        Image.fromarray(frame(min(M-1,int(float(t)*30)))).save('shots/still%s.png'%t)
    sys.exit()
p=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','cut/video.mp4'],stdin=subprocess.PIPE)
lastk=None; buf=None
for i in range(M):
    n,sp,iv,st=out[i]; s=st or state[n]
    key=(fr[n],tuple(round(float(x),2) for x in rects[i]),s[1:],sp>1.7)
    if key!=lastk: buf=frame(i).tobytes(); lastk=key
    p.stdin.write(buf)
p.stdin.close(); assert p.wait()==0
au=np.zeros(M*1600+96000,np.float32)
for at,i in marks:
    if i is None: continue
    w=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice/%s.wav'%i,'-f','s16le','-ac','1','-ar','48000','-']),np.int16).astype(np.float32)
    o=at*1600+4800; au[o:o+len(w)]+=w
au=au[:M*1600]
w=wave.open('cut/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(np.clip(au,-32767,32767).astype(np.int16).tobytes()); w.close()
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','cut/voice.wav','-af','ebur128','-f','null','-'],stderr=subprocess.PIPE).stderr.decode(); I=float(e.split('I:')[-1].split()[0]); g=-16.4-I
subprocess.check_call(['ffmpeg','-v','error','-y','-i','cut/video.mp4','-i','cut/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=%.2fdB,alimiter=limit=0.72:level=false,aresample=48000,aformat=channel_layouts=stereo'%g,'-c:a','aac','-b:a','160k','-shortest','-map_metadata','-1','-movflags','+faststart',OUT])
print('ok',OUT)
