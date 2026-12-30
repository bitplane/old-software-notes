"""python3 render.py OUT.mp4   raw frames + cues + voice -> 1920x1080, 30 a second, with the keys pressed shown underneath."""
import sys,json,struct,zlib,subprocess,wave; import numpy as np
from PIL import Image,ImageDraw,ImageFont
out_name=sys.argv[1]
PAL=np.array(eval(open('pal.txt').read())[:16]+[(16,18,24)],np.uint8); H,W=232,368; VH=972; BAR=108
LINES={l.split('|')[0]:float(l.split('|')[2]) for l in open('script.txt') if l[0]!='#'}
def voice(i):
    w=wave.open('voice/%s.wav'%i); d=w.getnframes()/w.getframerate()
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice/%s.wav'%i,'-f','s16le','-ac','1','-ar','48000','-']),np.int16); return d,a
fr=[]; f=open('raw/film.raw','rb')
while (h:=f.read(4)): fr.append(f.read(struct.unpack('<I',h)[0]))
cues=json.load(open('raw/film.json'))
def img(z): return np.pad(np.frombuffer(zlib.decompress(z),np.uint8).reshape(H,W),1,constant_values=16)
FULL=(160,100,400); TXT=(160,84,350)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',40); small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34)
def bar(cmd,keys):
    I=Image.new('RGB',(1920,BAR),(16,18,24)); d=ImageDraw.Draw(I)
    if cmd: d.text((40,BAR//2),cmd,font=small,fill=(255,210,90),anchor='lm')
    boxes=[]; x=0
    for k in reversed(keys):
        w=max(62,int(d.textlength(k,font=font))+28)
        if x+w>1560: break
        boxes.append((k,w)); x+=w+10
    x=300
    for i,(k,w) in enumerate(reversed(boxes)):
        last=i==len(boxes)-1
        d.rounded_rectangle((x,20,x+w,88),10,fill=(245,245,235) if last else (86,90,104))
        d.text((x+w/2,54),k,font=font,fill=(20,20,20) if last else (235,235,235),anchor='mm'); x+=w+10
    return np.asarray(I)
def frame(im,v):
    x,y,w=v; h=w*VH/1920
    xi=np.floor(x-w/2+(np.arange(1920)+.5)*w/1920).astype(int)+25; yi=np.floor(y-h/2+(np.arange(VH)+.5)*h/VH).astype(int)+17
    # a thin rim of the C64's own border stays; beyond it the picture is dark
    xi[(xi<25-6)|(xi>=25+320+6)]=0; yi[(yi<17-5)|(yi>=17+200+5)]=0
    return PAL[im[yi][:,xi]]
def smooth(k): k=min(max(k,0),1); return k*k*(3-2*k)
# the opening: the whole sheet, the wheel, the grips and their words, the whole sheet again
D={}
def V(i):
    if i not in D: D[i]=voice(i)
    return D[i]
t2=V('a1')[0]+LINES['a1']; intro=int((t2+V('a2')[0]+LINES['a2'])*30)
WHOLE=(160,100,400)
tour=[(0,WHOLE),(4.6,(76,146,170)),(t2+.6,(232,72,240)),(intro/30-3.4,WHOLE)]
last=img(fr[-1])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','cut/video.mp4'],stdin=subprocess.PIPE)
def glide(state,t,D=1.1):
    src,dst,t0=state; return src+(dst-src)*smooth((t-t0)/D)
st=(np.array(WHOLE,float),)*2+(-9,); j=1; blank=bar('',[])
for i in range(intro):
    t=i/30
    if j<len(tour) and t>=tour[j][0]: st=(glide(st,t,1.4),np.array(tour[j][1],float),t); j+=1
    a=tour[j-1][0]; b=tour[j][0] if j<len(tour) else intro/30
    v=glide(st,t,1.4); v=np.array((v[0],v[1],v[2]*(1+.07*np.sin(np.pi*min(max((t-a)/(b-a),0),1)))))
    p.stdin.write(np.vstack([frame(last,v),blank]).tobytes())
# every recorded frame: what kind of screen, which view, which keys
REMAP={(180,96,300):(170,100,375),(180,118,230):(160,102,392),(130,148,240):(135,140,280)}
plan=[]; ci=0; cmd=''; keys=[]; bk=None; bimg=None; view=FULL; cue_at={}; after_end=False
for i,z in enumerate(fr):
    while ci<len(cues) and cues[ci][0]<=i:
        _,kind,val=cues[ci]; ci+=1
        if kind=='view':
            view=(160,102,392) if 'i2' in cue_at and tuple(val)==(130,148,240) else REMAP.get(tuple(val),tuple(val))
        elif kind=='say': cue_at[val]=i
        elif kind=='cmd': cmd=val; keys=[]
        elif kind=='key':
            if val=='F1': cmd=''; keys=['F1']
            elif val:
                if keys==['F1']: keys=[]
                if not (val=='C=' and keys and keys[-1]=='C='): keys.append(val)
    scr=img(z)[17:217,25:345]
    mode='gfx' if (scr==1).mean()>.4 else 'acc' if (scr[100:]!=scr[199,0]).mean()<.002 else 'menu'
    v=(WHOLE if 'k3' in cue_at else view) if mode=='gfx' else TXT if mode=='acc' else FULL
    k=(cmd,tuple(keys))
    if k!=bk: bimg=bar(cmd,keys); bk=k
    plan.append((z,mode,v,k,bimg))
# the lines in order, each at a recorded frame; the added ones follow the line they belong to
order=sorted((f,i) for i,f in cue_at.items() if i not in ('a1','a2'))
extra=dict(e1=['x1'],f1=['y1','x2'],f2=['y2'],g1=['x3'],h1=['y3'],i2=['x4'])
lines=[]
for n,(f,i) in enumerate(order):
    nxt=order[n+1][0] if n+1<len(order) else len(fr)
    ids=[i]+extra.get(i,[])
    # the recording between two cues is shared between the lines in proportion to their length
    tot=sum(V(x)[0] for x in ids); pos=f
    for x in ids:
        lines.append([pos,x]); pos+=int((nxt-f)*V(x)[0]/tot)
def runs(a,b,same):
    out=[]; s=a
    for i in range(a+1,b+1):
        if i==b or not same(s,i): out.append((s,i)); s=i
    return out
kept=[]; says=[(.3,V('a1')[1]),(t2+.2,V('a2')[1])]
for f in range(lines[0][0]): kept.append(f)
for n,(a,x) in enumerate(lines):
    b=lines[n+1][0] if n+1<len(lines) else len(fr)
    d=V(x)[0]; last_line=n+1==len(lines)
    lo=int((d+.45)*30); hi=int((d+(3.5 if last_line else 2.4))*30)
    keep=np.ones(b-a,bool); over=(b-a)-hi
    acc=[(s,e) for s,e in runs(a,b,lambda i,j:plan[i][1]==plan[j][1]) if plan[s][1]=='acc']
    still=runs(a,b,lambda i,j:plan[i][0]==plan[j][0] and plan[i][3]==plan[j][3])
    def cut(spans,leave):
        global over
        for s,e in reversed(spans):
            if over<=0: return
            idx=[i for i in range(s,e) if keep[i-a]]
            drop=idx[:max(0,len(idx)-leave)][-over:] if len(idx)>leave else []
            for i in drop: keep[i-a]=False
            over-=len(drop)
    cut(acc,40); cut(still,36); cut(acc,22); cut(still,18); cut(acc,10); cut(still,8)
    if over>0:   # what is left is the program at work: run it a little faster
        idx=[i for i in range(a,b) if keep[i-a]][:-30]
        for j in np.linspace(0,len(idx)-1,min(over,len(idx)//2)).astype(int): keep[idx[j]-a]=False
    seg=[i for i in range(a,b) if keep[i-a]]
    if len(seg)<lo: seg+=[seg[-1]]*(lo-len(seg))
    says.append(((intro+len(kept))/30+.15,V(x)[1])); print(x,round((intro+len(kept))/30,1),'line',round(d,1),'picture',round(len(seg)/30,1),flush=True)
    kept+=seg
# glides between views, in the time of the finished film; a slow draw back and return where nothing changes
keyof=[(plan[i][0],plan[i][2],plan[i][3]) for i in kept]
drift=np.zeros(len(kept)); a=0
for i in range(1,len(kept)+1):
    if i==len(kept) or keyof[i]!=keyof[a]:
        n=i-a
        if n>75: drift[a:i]=(.12 if n>200 else .09)*np.sin(np.pi*np.arange(n)/n)
        a=i
st=(np.array(FULL,float),)*2+(-9,); lastk=None; out=None; prev=''
for n,i in enumerate(kept):
    z,mode,v,k,bimg=plan[i]; t=n/30
    if mode=='gfx':
        if prev!='gfx': st=(np.array(v,float),)*2+(-9,)
        elif tuple(st[1])!=tuple(map(float,v)): st=(glide(st,t),np.array(v,float),t)
        vv=glide(st,t)
    else: vv=np.array(v,float)
    prev=mode
    vv=(vv[0],vv[1],vv[2]*(1+drift[n])); key=(z,vv,k)
    if key!=lastk: out=np.vstack([frame(img(z),vv),bimg]).tobytes(); lastk=key
    p.stdin.write(out)
says.sort(key=lambda s:s[0])
for (t,a_),(u,_) in zip(says,says[1:]):
    if t+len(a_)/48000>u: print('OVERLAP at',round(t,1),round(u,1),flush=True)
p.stdin.close(); assert p.wait()==0
dur=(intro+len(kept))/30; R=48000; mix=np.zeros(int(dur*R),float)
for t,a in says: i=int(t*R); a=a[:len(mix)-i]; mix[i:i+len(a)]+=a
w=wave.open('cut/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(mix,-32768,32767).astype(np.int16).tobytes()); w.close()
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','cut/voice.wav','-af','ebur128','-f','null','-'],stderr=subprocess.PIPE).stderr.decode(); I=float(e.split('I:')[-1].split()[0]); g=-16.4-I
subprocess.check_call(['ffmpeg','-v','error','-y','-i','cut/video.mp4','-i','cut/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=%.2fdB,alimiter=limit=0.8:level=false,aformat=channel_layouts=stereo'%g,'-c:a','aac','-b:a','160k','-map_metadata','-1','-movflags','+faststart',out_name])
print(round(dur,1),'s; gain',round(g,2),'; intro',intro/30)
