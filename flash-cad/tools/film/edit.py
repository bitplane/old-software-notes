"""python3 edit.py OUT.mp4 [--stills t,t] : stills + log + voice lines -> 1920x1080, 30 a second.
Reads raw/*.png, raw/log.jsonl, voice/*.wav, lines.tsv (beside this file or in s/), title.png."""
import os,sys,json,wave,array,subprocess,math
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get('FILM_WORK',os.path.dirname(HERE))
FPS=30; OUT=sys.argv[1]
TEXT=dict(l.rstrip('\n').split('\t') for l in open(os.path.join(HERE,'lines.tsv')))
L=[json.loads(l) for l in open(W+'/raw/log.jsonl')]
def wav(i):
    w=wave.open(W+'/voice/%s.wav'%i); assert w.getnchannels()==1
    return w.getframerate(), array.array('h',w.readframes(w.getnframes()))
ARROWS=('left','right','up','down')
def key_name(j):
    k=L[j]['k']; return {'period':'.','67':'F1','minus':'-'}.get(k,k)
def is_typed(j):
    k={'minus':'-'}.get(L[j]['k'],L[j]['k']); n=L[j+1]['k'] if j+1<len(L) else ''
    if k=='.' or k=='period' or (len(k)!=1 and k!='space'): return False
    if k=='1' and n=='Home': return False
    if k=='5' and n=='1': return False
    if k=='2' and n in ('','Home'): return False
    if k=='6' and n in ('F2','1',''): return False
    if k=='9' and L[j]['line']=='dim': return False
    return True
# ---- views: centre x, centre y, width in program pixels (the screen is 640 x 350)
def V(cx,cy,w):
    h=w*350/640; cx=min(max(cx,w/2),640-w/2); cy=min(max(cy,h/2),350-h/2); return (cx-w/2,cy-h/2,cx+w/2,cy+h/2)
FULL=V(320,175,640); CAKE3D=V(321,203,430); PLAN=V(320,175,420)
VIEW=dict(intro=FULL,colour=V(290,110,440),tier1=FULL,tier1b=FULL,block1=FULL,grouped=V(320,160,520),tier2=FULL,block2=FULL,tier3=FULL,
  candle=V(320,170,520),radial=V(320,160,420),radial2=FULL,wax=FULL,flame=V(320,165,520),flame2=FULL,cherry=FULL,
  copy=FULL,copy2=V(320,180,540),copy3=V(320,180,540),zoom=FULL,dim=FULL,dim2=V(320,230,400),text=FULL,view=FULL,view2=V(230,100,470),
  f2=FULL,there=CAKE3D,save=FULL,saved=V(200,60,400),quit=FULL,wipe=FULL,load=FULL,loaded=FULL,view3=FULL,end=CAKE3D)
NOTES={'block1':[('bottom tier','16 in')],'block2':[('middle tier','12 in')],'tier3':[('top tier','8 in')],'wax':[('candles','9')],'copy3':[('cherries','4')]}
# ---- timeline: a list of (frame source, key, typed, notes, ring, view from, view to, k)
order=[]; frames={}
for j,r in enumerate(L):
    if r['line'] not in frames: order.append(r['line']); frames[r['line']]=[]
    frames[r['line']].append(j)
last=lambda i:frames[i][-1]
shots=[]   # each: dict(src,key,typed,notes,ring,dur,view,line)
marks=[]   # (time, line id)
T=0.0
def add(src,dur,view,key='',typed='',notes=(),ring=None):
    global T
    shots.append(dict(src=src,key=key,typed=typed,notes=tuple(notes),ring=ring,t0=T,dur=dur,view=view)); T+=dur
def vlen(i):
    r,a=wav(i); return len(a)/r
final3d='%05d'%last('there'); plan='%05d'%last('text')
allnotes=[n for v in NOTES.values() for n in v]
for i,src,v0,v1 in (('o1',final3d,CAKE3D,V(321,200,360)),('o2','title',FULL,V(320,160,560)),('o3',plan,V(320,175,560),V(320,175,520))):
    marks.append((T,i)); add(src,vlen(i)+.45,(v0,v1))
typed=''; fresh=True; notes=[]
for i in order:
    js=frames[i]; marks.append((T,i)); typed=''; fresh=True
    # how long each still is wanted
    d=[]; j=0
    while j<len(js):
        k=L[js[j]]['k']
        if k in ARROWS:
            m=j
            while m<len(js) and L[js[m]]['k'] in ARROWS: m+=1
            n=m-j; tot=min(n*.085,.45+n*.011); d+= [tot/n]*n; j=m; continue
        typ_=is_typed(js[j])
        d.append(.2 if typ_ else {'Enter':.5,'F10':.4,'Home':.22,'':.6,'F2':1.0,'67':1.0,'F1':1.2,'1':.6,'.':.22,'period':.22}.get(k,.45)); j+=1
    want=vlen(i)+.4
    if i=='end': want+=2.0
    have=sum(d)
    if have>want+1.0:   # hurry the working, keys first
        f=max(.55,(want+1.0)/have); d=[x*f for x in d]
    elif have<want:     # some of the slack goes between the key presses, the rest is held at the end
        room=sum(x for x,q in zip(d,js) if L[q]['k'] not in ARROWS)
        f=min(1.5,1+(want-have)/max(room,.1)); d=[x*(f if L[q]['k'] not in ARROWS else 1) for x,q in zip(d,js)]
        d[-1]+=max(0,want-sum(d))
    for q,(j,x) in enumerate(zip(js,d)):
        r=L[j]; k=key_name(j)
        if is_typed(j):
            if fresh: typed=''; fresh=False
            typed+=' ' if k=='space' else k
        elif k in ('Enter','Home','1'): fresh=True
        if i in NOTES and q==len(js)-1:
            for n in NOTES[i]:
                if n not in notes: notes.append(n)
        cur=r['cur']; ring=None
        if cur and (r['k'] in ARROWS or r['k'] in ('Home','Enter')): ring=(cur[0]+3,cur[1]-2,r['k']=='Enter')
        src='%05d'%j
        v=VIEW.get(i,FULL)
        if i=='view3' and r['k'] in ('F2',''): v=CAKE3D
        if i=='f2' and r['k']=='F2': v=V(321,200,520)
        if i=='quit' and r['k'] not in ARROWS+('Home','Enter','1'): v=V(160,60,330)
        add(src,x,(v,v),k,typed,notes,ring)
# ---- camera: glide between views; a long hold creeps in so that nothing stands frozen
def smooth(a): a=min(max(a,0),1); return a*a*(3-2*a)
def mix(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
total=T; N=int(round(total*FPS)); plan_=[]; si=0; prev=shots[0]['view'][0]; cur_target=None; since=0; lastrect=prev; still_from=0; sig=None
for n in range(N):
    t=n/FPS
    while si+1<len(shots) and shots[si+1]['t0']<=t: si+=1
    s=shots[si]; v0,v1=s['view']
    if v0!=v1:
        rect=mix(v0,v1,smooth((t-s['t0'])/s['dur'])*.95+.05*(t-s['t0'])/s['dur']); cur_target=None; lastrect=rect
    else:
        if v0!=cur_target: prev=lastrect; cur_target=v0; since=t
        rect=mix(prev,v0,smooth((t-since)/.8)); lastrect=rect
    newsig=(s['src'],)
    if newsig!=sig: sig=newsig; still_from=t
    still=t-still_from
    if v0==v1 and still>1.5:
        a=min(still-1.5,14)*.012; w=(rect[2]-rect[0])*a/2; h=(rect[3]-rect[1])*a/2
        rect=(rect[0]+w,rect[1]+h,rect[2]-w,rect[3]-h)
    plan_.append((si,rect))
# ---- drawing
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
FC={}
def F(p,n):
    if (p,n) not in FC: FC[p,n]=ImageFont.truetype(p,n)
    return FC[p,n]
SW=1440; PW=480; DIM=(140,146,162); WHITE=(240,240,234); GOLD=(255,208,90)
WHAT={'Enter':'click here','F10':'type an exact distance','1':'the menu','5':'other area','2':'zoom out','.':'leave the function','F2':'3D view',
 'F1':'the whole board','6':'back','9':'hooks: grab a corner','Home':'cross to the middle','left':'move the cross','right':'move the cross','up':'move the cross','down':'move the cross'}
FACE={'left':'\u2190','right':'\u2192','up':'\u2191','down':'\u2193','space':'space'}
def panel(key,typed,notes,typing):
    I=Image.new('RGB',(PW,1080),(28,31,42)); d=ImageDraw.Draw(I)
    d.text((32,58),'FLASH! CAD 1.8',font=F(SANS,44),fill=GOLD,anchor='lm')
    d.text((32,112),'DOS, 1994',font=F(SANS,32),fill=DIM,anchor='lm')
    d.line((32,154,PW-32,154),fill=(70,76,96),width=3)
    d.text((32,200),'KEY',font=F(SANS,28),fill=DIM,anchor='lm')
    d.rounded_rectangle((32,230,PW-32,390),18,fill=(58,64,84))
    if key:
        face=FACE.get(key,key); d.text((PW/2,308),face,font=F(SANS,100 if len(face)<2 else 76),fill=WHITE,anchor='mm')
        d.text((PW/2,424),'typing' if typing else WHAT.get(key,''),font=F(SANS,28),fill=DIM,anchor='mm')
    d.text((32,490),'TYPED',font=F(SANS,28),fill=DIM,anchor='lm')
    d.rounded_rectangle((32,518,PW-32,610),14,fill=(8,8,10))
    if typed: d.text((52,564),typed,font=F(MONO,48 if len(typed)<13 else 36),fill=(150,255,150),anchor='lm')
    if notes:
        d.line((32,668,PW-32,668),fill=(70,76,96),width=3)
        d.text((32,710),'THE CAKE',font=F(SANS,28),fill=DIM,anchor='lm')
        for n,(a,b) in enumerate(notes):
            d.text((32,766+n*54),a,font=F(SANS,34),fill=DIM,anchor='lm'); d.text((PW-32,766+n*54),b,font=F(SANS,34),fill=WHITE,anchor='rm')
    return I
IM={}
def pic(src):
    if src not in IM:
        if len(IM)>60: IM.clear()
        IM[src]=Image.open(W+('/title.png' if src=='title' else '/raw/%s.png'%src)).convert('RGB')
    return IM[src]
PC={}
def frame(n):
    si,rect=plan_[n]; s=shots[si]; im=pic(s['src']); x0,y0,x1,y1=rect
    k=4
    part=im.crop((int(x0),int(y0),min(640,int(x1)+2),min(350,int(y1)+2)))
    big=part.resize((part.width*k,part.height*k),Image.NEAREST)
    screen=big.resize((SW,1080),Image.BILINEAR,box=((x0-int(x0))*k,(y0-int(y0))*k,(x1-int(x0))*k,(y1-int(y0))*k))
    if s['ring']:
        rx,ry,click=s['ring']; sx=SW/(x1-x0); sy=1080/(y1-y0); X=(rx-x0)*sx; Y=(ry-y0)*sy
        d=ImageDraw.Draw(screen); age=n/FPS-s['t0']; R=34 if not click else 34+int(min(age,.3)*70)
        d.ellipse((X-R,Y-R,X+R,Y+R),outline=GOLD if click else (200,200,200),width=5 if click else 3)
    typing=s['src']!='title' and s['src'].isdigit() and is_typed(int(s['src'])) and s['key']!=''
    pk=(s['key'],s['typed'],s['notes'],typing)
    if pk not in PC: PC[pk]=panel(*pk)
    out=Image.new('RGB',(1920,1080)); out.paste(screen,(0,0)); out.paste(PC[pk],(SW,0)); return out
print('length %.1f s'%total, ' '.join('%s@%.1f'%(i,t) for t,i in marks))
if '--stills' in sys.argv:
    for t in sys.argv[sys.argv.index('--stills')+1].split(','):
        frame(min(N-1,int(float(t)*FPS))).save(W+'/out/still%s.png'%t)
    sys.exit()
# ---- voice
rate=wav('o1')[0]; au=array.array('h',bytes(2*int(total*rate)+2*rate))
ends=0
for t,i in [m for x in marks for m in ([x]+([(x[0]+vlen(x[1])+.9,x[1]+'b')] if x[1] in ('tier3','flame2') else []))]:
    r,a=wav(i); o=max(int((t+.15)*rate),ends); au[o:o+len(a)]=a; ends=o+len(a)
au=au[:int(N/FPS*rate)]
w=wave.open(W+'/out/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(au.tobytes()); w.close()
def loud(p):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],stderr=subprocess.PIPE).stderr.decode()
    return float(e.split('I:')[-1].split()[0]), float(e.split('Peak:')[-1].split()[0])
g=-16.4-loud(W+'/out/voice.wav')[0]
p=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',W+'/out/video.mp4'],stdin=subprocess.PIPE)
key=None; buf=None
for n in range(N):
    si,rect=plan_[n]; s=shots[si]
    kk=(si if s['ring'] and s['ring'][2] and n/FPS-s['t0']<.35 else -1, n if s['ring'] and s['ring'][2] and n/FPS-s['t0']<.35 else -1, s['src'],s['key'],s['typed'],s['notes'],bool(s['ring']),tuple(round(v,2) for v in rect))
    if kk!=key: buf=frame(n).tobytes(); key=kk
    p.stdin.write(buf)
p.stdin.close(); assert p.wait()==0
subprocess.check_call(['ffmpeg','-v','error','-y','-i',W+'/out/video.mp4','-i',W+'/out/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=%.2fdB,alimiter=limit=0.72:level=false,aresample=48000,aformat=channel_layouts=stereo'%g,'-c:a','aac','-b:a','160k','-shortest','-map_metadata','-1','-movflags','+faststart',OUT])
print('ok',OUT,'loudness/peak',loud(OUT))
