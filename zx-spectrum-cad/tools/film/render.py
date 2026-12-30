"""python3 -I render.py TAKE OUT.mp4 [--sheet]  -- kept pictures + voice -> 1920x1080, 30 a second, keys shown underneath."""
import sys,json,wave,subprocess,functools
import numpy as np
from PIL import Image,ImageDraw,ImageFont
import os
W=os.path.dirname(os.path.abspath(__file__))
TAKE,OUT=sys.argv[1],sys.argv[2]; FPS=30; VH=960; BAR=120
lines=json.load(open('%s/takes/%s/take.json'%(W,TAKE))); voice=json.load(open(W+'/voice.json'))
steps={l['id']:l['steps'] for l in lines}
# views on the Spectrum screen: centre x, centre y (screen dots), whole enlargement
V=dict(full=(128,96,5), draw=(128,108,7), low=(128,115,6), col=(170,82,10), hero=(90,115,7), credit=(206,40,10),
       door=(92,115,8), front=(128,108,7), check=(168,80,10), top=(128,48,8), turn=(128,108,7))
# per line: [(part of the line, view)]
VIEWS=dict(s01=[(0,'hero')], s02=[(0,'hero'),(.55,'credit')], s03=[(0,'hero')], s04=[(0,'full'),(.75,'draw')], s05=[(0,'col')], s06=[(0,'col')],
 s07=[(0,'draw')], s08=[(0,'draw')], s09=[(0,'draw')], s10=[(0,'draw')], s11=[(0,'draw')], s12=[(0,'draw')], s13=[(0,'draw')], s13b=[(0,'draw')],
 s14=[(0,'draw')], s15=[(0,'draw'),(.6,'door'),], s16=[(0,'draw')], s17=[(0,'draw'),(.45,'door')], s18=[(0,'door'),(.6,'draw')],
 s19=[(0,'low')], s20=[(0,'low')], s21=[(0,'low')], s22=[(0,'low')], s23=[(0,'draw')], s24=[(0,'front')], s25=[(0,'front')],
 s26=[(0,'check'),(.4,'front')], s27=[(0,'turn')], s28=[(0,'turn')], s29=[(0,'turn')], s30=[(0,'turn')], s31=[(0,'turn')],
 s32=[(0,'full')], s33=[(0,'full'),(.3,'low'),(.74,'full')], s34=[(0,'full')], s35=[(0,'full')], s36=[(0,'full')], s37=[(0,'draw')], s38=[(0,'draw'),(.3,'hero')])
ARROWS={'8','7','6','CS+8','CS+7','CS+6'}
DOES={'8':'cursor right','CS+8':'cursor left','7':'cursor up','CS+7':'cursor down','6':'cursor deeper','CS+6':'cursor nearer','P':'put a point','O':'lift the pen',
 'CS+0':'erase the drawing','1':'axonometric view','2':'isometric view','3':'perspective','4':'front view','K':'pick points','J':'mark this point','ENTER':'pass it by',
 'H':'move the marked points','L':'crosshair','W':'quarter turn','B':'free turning','N':'turn angle up','X':'slide view point','C':'view point down','CS+Z':'save and load','S':'save'}
def wav(i):
    w=wave.open('%s/voice/%s.wav'%(W,i))
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','%s/voice/%s.wav'%(W,i),'-f','s16le','-ac','1','-ar','48000','-']),np.int16)
    return w.getnframes()/w.getframerate(),a
ORDER=['s01','s02','s03','s04','s05','s06','s07','s08','s09','s10','s11','s12','s13','s13b','s14','s15','s16','s17','s18','s19','s20','s21','s22','s23','s24','s25','s26','s27','s28','s29','s30','s31','s32','s33','s34','s35','s36','s37','s38']
# end and open on the slanted view just after the reload: leave out the last press of 3
steps['s37']=steps['s37'][:next(i for i,x in enumerate(steps['s37']) if x['label']=='3')]
final=steps['s37'][-1]['frames'][-1][1]
def what(lid,st):
    lab=st['label']
    if lab is None: return None
    if lid in('s32','s36'):
        i=next(n for n,x in enumerate(steps[lid]) if x is st)
        if len(lab)==1 and (4<=i<=9 if lid=='s32' else 3<=i<=8): return (lab,'typing')
    d=DOES.get(lab,'')
    if lid in('s33','s34','s36') : d={'K':'k for tape','A':'any key: run the tape','L':'load','CS+Z':'save and load'}.get(lab,'')
    if lid=='s37' and lab=='C': d='back to the drawing'
    if lid=='s37' and lab=='ENTER': d=''
    if lid in('s32','s33','s36') and lab=='ENTER': d='enter'
    if lid=='s25' and lab in ARROWS: d='steer the crosshair'
    if lid=='s25' and lab=='P': d='jump to that point'
    if lid=='s25' and lab=='L': d='crosshair on, and off again'
    if lid in('s21','s22') and lab=='7': d='marked points go up'
    return (lab,d)
# ---- the time line: list of (seconds, picture number or (step,..), view name, keys)
plan=[]; says=[]; clock=0.0; keys=[]; lastkey=-9
for lid in ORDER:
    dur,_=V_=wav(lid); says.append((clock+.2,V_[1]))
    st=steps.get(lid,[])
    T=dur+.55
    if lid in('s01','s02','s03','s38'): st=[]
    if lid=='s38': T=dur+4.0
    items=[]
    for s in st:
        lab=s['label']; b=s['busy']
        if lab is None: d,lo,hi=1.0,.15,9
        elif lab in ARROWS:
            d,lo,hi=.17,.067,.42
            if lid in('s21',): d,lo,hi=.45,.35,.7
        else: d,lo,hi=max(.5,min(b,1.6)),.3 if b<.4 else min(b,.9),max(1.4,min(b,2.5))
        if lid=='s19' or lid=='s20': d,lo,hi=.42,.3,.8
        items.append([d,lo,hi,s])
    if items:
        tot=sum(i[0] for i in items)
        if tot>T:
            room=sum(i[0]-i[1] for i in items); k=min(1,(tot-T)/room) if room else 0
            for i in items: i[0]-=(i[0]-i[1])*k
        else:
            room=sum(i[2]-i[0] for i in items); k=min(1,(T-tot)/room) if room else 0
            for i in items: i[0]+=(i[2]-i[0])*k
            rest=T-sum(i[0] for i in items)
            if rest>0: items[-1][0]+=rest
    else: items=[[T,0,0,None]]
    length=sum(i[0] for i in items); t=0
    vs=VIEWS[lid]
    for d,lo,hi,s in items:
        if s is not None:
            w=what(lid,s)
            if w:
                if clock+t-lastkey>6: keys=[]
                if keys and keys[-1][0]==w[0] and keys[-1][1]==w[1]: keys[-1][2]+=1
                else: keys=(keys+[[w[0],w[1],1]])[-6:]
                lastkey=clock+t
        show=tuple(map(tuple,keys)) if lid not in('s01','s02','s03','s38') and clock+t-lastkey<6 else ()
        plan.append((clock+t,d,s,clock,length,vs,show,lid)); t+=d
    clock+=length
    print(lid,'at %.1f'%(clock-length),'voice %.1f'%dur,'picture %.1f'%length,flush=True)
total=clock; N=int(round(total*FPS))
print('total %.1f s'%total)
if '--plan' in sys.argv: sys.exit()
@functools.lru_cache(maxsize=64)
def scr(n):
    "the 256x192 screen with a wide black margin"
    a=np.asarray(Image.open('%s/takes/%s/%05d.png'%(W,TAKE,n)).convert('RGB'))[24:216,32:288]
    return np.pad(a,((100,100),(100,100),(0,0)))
@functools.lru_cache(maxsize=8)
def big(n): return Image.fromarray(scr(n)).resize(((256+200)*10,(192+200)*10),Image.NEAREST)
def picture(n,cx,cy,s):
    x0=cx-960/s+100; y0=cy-480/s+100
    if abs(s-round(s))<1e-6 and abs(x0*s-round(x0*s))<1e-6 and abs(y0*s-round(y0*s))<1e-6:
        xi=np.floor(x0+(np.arange(1920)+.5)/s).astype(int); yi=np.floor(y0+(np.arange(VH)+.5)/s).astype(int)
        return scr(n)[yi][:,xi]
    return np.asarray(big(n).resize((1920,VH),Image.BOX,box=(x0*10,y0*10,(x0+1920/s)*10,(y0+VH/s)*10)))
F=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
CAP=F(40); SM=F(30); CNT=F(32)
@functools.lru_cache(maxsize=256)
def bar(keys):
    I=Image.new('RGB',(1920,BAR),(34,38,52)); d=ImageDraw.Draw(I)
    d.line((0,0,1920,0),fill=(80,86,110),width=3)
    if keys:
        boxes=[]
        for k,does,c in keys:
            name=k.replace('CS+','CAPS SHIFT + ')
            text=name+(' ×%d'%c if c>1 else '')
            boxes.append((text,int(d.textlength(text,font=CAP))+40,does))
        cur=boxes[-1]
        x=40; 
        d.rounded_rectangle((x,22,x+cur[1],100),12,fill=(245,245,232)); d.text((x+cur[1]/2,61),cur[0],font=CAP,fill=(18,18,18),anchor='mm')
        x+=cur[1]+28; d.text((x,61),cur[2],font=CAP,fill=(255,208,90),anchor='lm')
        x=1880
        for text,w,does in reversed(boxes[:-1]):
            w=int(d.textlength(text,font=SM))+28
            if x-w<900: break
            d.rounded_rectangle((x-w,34,x,88),10,fill=(78,84,104)); d.text((x-w/2,61),text,font=SM,fill=(215,215,215),anchor='mm'); x-=w+12
    return np.asarray(I)
def smooth(u): u=min(max(u,0),1); return u*u*(3-2*u)
# view in time: target changes glide over 0.9 s
changes=[]
for t,d,s,t0,length,vs,show,lid in plan:
    for f,v in vs:
        c=(round(t0+f*length,3),v)
        if c not in changes: changes.append(c)
changes.sort(); merged=[changes[0]]
for c in changes[1:]:
    if c[1]!=merged[-1][1]: merged.append(c)
def view_at(t):
    cur=np.array(V[merged[0][1]],float)
    for i in range(1,len(merged)):
        a,v=merged[i]
        if t<a: break
        end=merged[i+1][0] if i+1<len(merged) else total
        u=smooth((t-a)/.9); cur=cur+(np.array(V[v],float)-cur)*u
    return cur
def frame_no(pi,t):
    start,d,s,*_,lid=plan[pi]
    if s is None: return final
    fr=s['frames']; busy=s['busy']; u=t-start
    raw=u if busy<=d*.8 else u*busy/(d*.8)
    n=fr[0][1]
    for ft,fn in fr:
        if ft<=raw: n=fn
    return n
# which picture each output frame shows, then a slow push where nothing changes for long
seq=[]; pi=0
for f in range(N):
    t=f/FPS
    while pi+1<len(plan) and t>=plan[pi+1][0]: pi+=1
    seq.append((frame_no(pi,t),plan[pi][6],view_at(t)))
sig=[(n,tuple(np.round(v,3))) for n,k,v in seq]
drift=np.ones(N); a=0
for i in range(1,N+1):
    if i==N or sig[i]!=sig[a]:
        n=i-a
        if n>75: drift[a:i]=1+min(.045,n/FPS*.008)*np.sin(np.pi*np.arange(n)/n)
        a=i
def make(f):
    n,k,v=seq[f]
    # the slow push goes in on the drawing alone, and out wherever there is text to keep whole
    z=drift[f] if v[0]<95 and abs(v[2]-7)<.01 else 1/drift[f]
    return np.vstack([picture(n,v[0],v[1],v[2]*z),bar(k)])
if '--sheet' in sys.argv:
    cols=6; idx=list(range(0,N,150)); S=Image.new('RGB',(cols*320,((len(idx)+cols-1)//cols)*180))
    for j,f in enumerate(idx): S.paste(Image.fromarray(make(f)).resize((320,180)),(j%cols*320,j//cols*180))
    S.save(W+'/shots/plan-sheet.png'); sys.exit()
ff=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-',
    '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4',
    '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',W+'/build/video.mp4'],stdin=subprocess.PIPE)
last=None; buf=None
for f in range(N):
    n,k,v=seq[f]; key=(n,k,tuple(np.round(v,4)),round(float(drift[f]),5))
    if key!=last: buf=make(f).tobytes(); last=key
    ff.stdin.write(buf)
ff.stdin.close(); assert ff.wait()==0
R=48000; mix=np.zeros(int(total*R),float)
for t,a in says:
    i=int(t*R); a=a[:len(mix)-i]; mix[i:i+len(a)]+=a
w=wave.open(W+'/build/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(mix,-32768,32767).astype(np.int16).tobytes()); w.close()
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',W+'/build/voice.wav','-af','ebur128','-f','null','-'],stderr=subprocess.PIPE).stderr.decode()
g=-16.4-float(e.split('I:')[-1].split()[0])
subprocess.check_call(['ffmpeg','-v','error','-y','-i',W+'/build/video.mp4','-i',W+'/build/voice.wav','-map','0:v','-map','1:a','-c:v','copy',
    '-af','volume=%.2fdB,alimiter=limit=0.75:level=false,aresample=48000'%g,'-c:a','aac','-b:a','160k','-ac','2','-map_metadata','-1','-movflags','+faststart','-shortest',OUT])
print('done',OUT,'gain %.2f'%g)
