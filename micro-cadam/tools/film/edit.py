"""python3 edit.py OUT.mp4 : raw stills + raw/log.jsonl + voice/ + lines.tsv -> 1920x1080, 30 a second (run in tools/box).
The work folder is the parent of this script's folder, or FILM_WORK."""
import os,sys,json,wave,array,subprocess
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get('FILM_WORK',os.path.dirname(HERE)); OUT=sys.argv[1]; FPS=30
TEXT=[l.rstrip('\n').split('\t') for l in open(HERE+'/lines.tsv')]
L=[json.loads(l) for l in open(W+'/raw/log.jsonl')]
F={}
for r in L: F.setdefault(r['line'],[]).append(r)
def wav(i):
    w=wave.open(W+'/voice/%s.wav'%i); assert w.getnchannels()==1
    return w.getframerate(), array.array('h',w.readframes(w.getnframes()))
def vlen(i): r,a=wav(i); return len(a)/r
def V(s):
    if s=='full': return (0,0,640,480)
    x,y,w=map(float,s.split(',')); return (x,y,x+w,y+w*.75)
BIG=V('80,56,480'); FACE=V('200,66,240'); HANDS=V('150,150,340'); FEET=V('170,190,300')
final=F['end'][-1]
def still(src,**k):
    r=dict(src); r.update(kind='still',label='',text='',zoom='full',band='off',**k); return r
shots=[]; marks=[]; T=0.0
def add(r,d,cam=None):
    global T
    shots.append(dict(r=r,t0=T,dur=d,cam=cam)); T+=d
def tour(r,i,views,pad=.45):
    """one still, the camera moving from view to view while he talks"""
    d=vlen(i)+pad; marks.append((T,i)); n=len(views)-1
    for k in range(n): add(r,d/n,(views[k],views[k+1]))
allnotes=final['notes']
tour(still(final),'o1',[BIG,V('88,60,464'),BIG])
r=still(F['o2'][-1]); r['notes']=[]; tour(r,'o2',[V('full'),V('100,75,440'),V('130,215,380'),V('full')])
tour(still(final,),'o3',[FACE,HANDS,BIG])
HOLD=('after','enter','at','hold','f1','key','typed')
for i,_ in TEXT[3:]:
    fr=F[i]
    if i=='end':
        marks.append((T,i)); d=vlen(i)+2.6
        r=still(final)
        for a,b,s in ((BIG,FACE,.28),(FACE,HANDS,.24),(HANDS,BIG,.24),(BIG,V('86,60,468'),.12),(V('86,60,468'),BIG,.12)): add(r,d*s,(a,b))
        continue
    need=vlen(i)+.45
    if i=='changed': need+=0.5
    d=[x['dur'] for x in fr]; nat=sum(d)
    if nat>need+1.5:
        f=max(.55,(need+1.0)/nat); d=[x*f for x in d]
    elif nat<need:
        idx=[j for j,x in enumerate(fr) if x['kind'] in HOLD] or [len(fr)-1]
        extra=need-nat
        for _k in range(3):
            tot=sum(d[j] for j in idx) or 1; add_=[min(extra*d[j]/tot,max(0,2.6-d[j])) for j in idx]
            for j,a in zip(idx,add_): d[j]+=a
            extra-=sum(add_)
        d[-1]+=max(0,extra)
    marks.append((T,i))
    for x,q in zip(fr,d): add(x,q)
total=T; N=int(round(total*FPS))
print('length %.1f'%total,' '.join('%s@%.1f'%(i,t) for t,i in marks))
def smooth(a): a=min(max(a,0),1); return a*a*(3-2*a)
def mix(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
plan=[]; si=0; prev=BIG; tgt=None; since=0; last=BIG; sfrom=0; sig=None
for n in range(N):
    t=n/FPS
    while si+1<len(shots) and shots[si+1]['t0']<=t: si+=1
    s=shots[si]; r=s['r']
    if s['cam']:
        a,b=s['cam']; p=(t-s['t0'])/s['dur']; rect=mix(a,b,.7*smooth(p)+.3*p); tgt=None; last=rect
    else:
        v=V(r['zoom'])
        if v!=tgt: prev=last; tgt=v; since=t
        rect=mix(prev,v,smooth((t-since)/.7)); last=rect
        g=(r['f'],)
        if g!=sig: sig=g; sfrom=t
        if t-sfrom>1.4:
            a=min(t-sfrom-1.4,6)*.014; w=(rect[2]-rect[0])*a/2; h=(rect[3]-rect[1])*a/2
            rect=(rect[0]+w,rect[1]+h,rect[2]-w,rect[3]-h)
    plan.append((si,rect))
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
FC={}
def FN(p,n):
    if (p,n) not in FC: FC[p,n]=ImageFont.truetype(p,n)
    return FC[p,n]
SW=1440; PW=480; DIM=(140,146,162); WHITE=(240,240,234); GOLD=(255,208,90)
BTN=(('SELECT','left button'),('INDICATE','middle button'),('KEY','keyboard'),('YES','right button'))
def panel(lit,typed,notes):
    I=Image.new('RGB',(PW,1080),(28,31,42)); d=ImageDraw.Draw(I)
    d.text((32,52),'Micro CADAM',font=FN(SANS,48),fill=GOLD,anchor='lm')
    d.text((32,104),'Cornerstone 1.3C',font=FN(SANS,32),fill=WHITE,anchor='lm')
    d.text((32,146),'DOS, 1993',font=FN(SANS,32),fill=DIM,anchor='lm')
    d.line((32,178,PW-32,178),fill=(70,76,96),width=3)
    for k,(a,b) in enumerate(BTN):
        y=200+k*104; on=a==lit
        d.rounded_rectangle((32,y,PW-32,y+90),14,fill=GOLD if on else (50,55,72))
        d.text((52,y+45),a,font=FN(SANS,36),fill=(20,20,24) if on else DIM,anchor='lm')
        d.text((PW-50,y+45),b,font=FN(SANS,22),fill=(20,20,24) if on else (110,116,132),anchor='rm')
    d.text((32,642),'TYPED',font=FN(SANS,26),fill=DIM,anchor='lm')
    d.rounded_rectangle((32,668,PW-32,752),14,fill=(8,8,10))
    if typed: d.text((50,710),typed,font=FN(MONO,42 if len(typed)<14 else 32),fill=(150,255,150),anchor='lm')
    if notes:
        d.line((32,790,PW-32,790),fill=(70,76,96),width=3)
        d.text((32,822),'THE CUTTER, inches',font=FN(SANS,26),fill=DIM,anchor='lm')
        for n,(a,b) in enumerate(notes):
            d.text((32,866+n*42),a.replace('_',' '),font=FN(SANS,30),fill=DIM,anchor='lm')
            d.text((PW-32,866+n*42),b.replace('_',' ').replace(' in',''),font=FN(SANS,30),fill=WHITE,anchor='rm')
    return I
# what the panel shows at each shot
state=[]; lit=''; typed=''; ln=None
for s in shots:
    r=s['r']; k=r['kind']
    if k=='still': lit=''; typed=''
    elif k in ('down','after'): lit=r['label']; typed=''
    elif k in ('type','enter','typed','key'): lit='KEY'; typed=r['text']
    elif k=='f1': lit='KEY'; typed='F1'
    elif k in ('move','say'): lit=''
    state.append((lit,typed,tuple(tuple(x) for x in r['notes'])))
IM={}
def pic(f):
    if f not in IM:
        if len(IM)>40: IM.clear()
        IM[f]=Image.open(W+'/raw/%05d.png'%f).convert('RGB')
    return IM[f]
PC={}
def frame(n):
    si,rect=plan[n]; s=shots[si]; r=s['r']; im=pic(r['f']); x0,y0,x1,y1=rect; w_=min(x1-x0,640); h_=min(y1-y0,480); x0=min(max(x0,0),640-w_); y0=min(max(y0,0),480-h_); x1=x0+w_; y1=y0+h_; k=4
    ix,iy=int(x0),int(y0); part=im.crop((ix,iy,min(640,int(x1)+2),min(480,int(y1)+2)))
    big=part.resize((part.width*k,part.height*k),Image.NEAREST)
    scr=big.resize((SW,1080),Image.BILINEAR,box=((x0-ix)*k,(y0-iy)*k,(x1-ix)*k,(y1-iy)*k))
    d=ImageDraw.Draw(scr); z=SW/(x1-x0)
    if r['kind'] in ('down','after') and r['label'] in ('SELECT','INDICATE','YES'):
        age=n/FPS-s['t0']
        if r['kind']=='down' or age<.3:
            X=(r['cur'][0]-x0)*z; Y=(r['cur'][1]-y0)*z; R=30+(int(age*80) if r['kind']=='after' else 0)
            d.ellipse((X-R,Y-R,X+R,Y+R),outline=GOLD,width=5)
    if r['band']=='on' and r['zoom']=='full' and x1-x0>620:
        line=im.crop((0,21,640,35)); bb=line.convert('L').point(lambda v:255 if v>90 else 0).getbbox()
        if bb:
            c=line.crop((max(0,bb[0]-4),0,min(640,bb[2]+4),14)); q=min(4.6,1400/c.width)
            c=c.resize((int(c.width*q),int(14*q)),Image.LANCZOS); X=(SW-c.width)//2; Y=1074-c.height
            scr.paste(c,(X,Y)); d.rectangle((X-4,Y-4,X+c.width+3,Y+c.height+3),outline=GOLD,width=3)
    if state[si] not in PC: PC[state[si]]=panel(*state[si])
    out=Image.new('RGB',(1920,1080)); out.paste(scr,(0,0)); out.paste(PC[state[si]],(SW,0)); return out
os.makedirs(W+'/out',exist_ok=True)
rate=wav('o1')[0]; au=array.array('h',bytes(2*int(total*rate)+4*rate)); end=0
for t,i in marks:
    r,a=wav(i); o=max(int((t+.15)*rate),end); au[o:o+len(a)]=a; end=o+len(a)
au=au[:int(N/FPS*rate)]
w=wave.open(W+'/out/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(au.tobytes()); w.close()
def loud(p):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128=peak=true','-f','null','-'],stderr=subprocess.PIPE).stderr.decode()
    return float(e.split('I:')[-1].split()[0]), float(e.split('Peak:')[-1].split()[0])
g=-15.8-loud(W+'/out/voice.wav')[0]
p=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',W+'/out/video.mp4'],stdin=subprocess.PIPE)
key=None; buf=None
for n in range(N):
    si,rect=plan[n]; s=shots[si]; anim=s['r']['kind'] in ('down','after') and n/FPS-s['t0']<.35
    kk=(s['r']['f'],state[si],s['r']['kind'] in ('down','after'),n if anim else -1,s['r']['band'],s['r']['zoom'],tuple(round(v,2) for v in rect))
    if kk!=key: buf=frame(n).tobytes(); key=kk
    p.stdin.write(buf)
p.stdin.close(); assert p.wait()==0
subprocess.check_call(['ffmpeg','-v','error','-y','-i',W+'/out/video.mp4','-i',W+'/out/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=%.2fdB,alimiter=limit=0.72:level=false,aresample=48000,aformat=channel_layouts=stereo'%g,'-c:a','aac','-b:a','160k','-shortest','-map_metadata','-1','-movflags','+faststart',OUT])
print('loudness/peak',loud(OUT))
