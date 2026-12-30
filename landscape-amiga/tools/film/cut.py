# cut.py REC_DIR... : join the recorded sessions, time them to the voice lines, zoom, and encode. Run with python3 -I.
import sys, os, json, wave, subprocess, numpy as np
from functools import lru_cache
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); FPS=30
script=[l.rstrip('\n').split('\t') for l in open(H+'/script.txt')]
ev=[]
for d in sys.argv[1:]:
    for e in json.load(open(d+'/events.json')): e['png']=f"{d}/{e['f']}.png"; ev.append(e)
FULL=(320,128,1080/512)
def z(cx,cy,w): return (cx,cy,1920/w)
def s(cx,cy,sc): return (cx,cy,sc)
REQ=s(320,102,2.65); FILE=s(320,90,3.0); PIC=s(320,98,2.75); LAST=FULL; ASK=z(210,70,500)
ROSE=z(320,137,520)
# by the recording's own cue names; a dialog on the screen overrides these
VIEWS={'bound_menu':z(170,48,340),'scale':z(200,76,540),'ok':FULL,'rose_red':ROSE,'rose_yellow':ROSE,'hedge':s(320,185,3.0),
 'tree':z(190,67,400),'fir':z(450,67,400),'flowers':s(320,90,3.0),'problem':s(320,90,3.0),'reveal':PIC,
 'select':s(320,90,3.0),'whatis':ASK,'delete':ASK,'render2':LAST,'reveal2':LAST,'iff':LAST,'end':LAST}
# cue names of the recording -> voice line
LINE={'scale':'scale','ok':None,'rose_yellow_pick':None,'hedge_pick':None,'tree_pick':None,'fir_pick':None,'flower_pick':None,'flowers':'flowers'}
voice={}
for c,t in script:
    w=wave.open(f'{H}/voice/{c}.wav'); voice[c]=np.frombuffer(w.readframes(w.getnframes()),np.int16); rate=w.getframerate()
# merge picking cues into the placing line that follows them
MERGE={'lawn1':'lawn','lawn2':'lawn','ok':'scale','rose_yellow_pick':'rose_yellow','hedge_pick':'hedge','tree_pick':'tree','fir_pick':'fir','flower_pick':'flowers'}
groups=[]
for e in ev:
    c=MERGE.get(e['cue'],e['cue']) or groups[-1][0]
    if not groups or groups[-1][0]!=c: groups.append([c,[]])
    groups[-1][1].append(e)
hero=[g for g in groups if g[0]=='hero']
if hero:
    h=hero[0][1][-1]['png']
    pre=[[c,[{'png':h,'d':0.5,'kind':'hold','cue':c}]] for c in ('open','why')]
    groups=pre+[g for g in groups if g[0] not in ('why','intro','hero')]
    groups.append(['end',[{'png':h,'d':1.0,'kind':'hold','cue':'end'}]])
missing=[c for c,_ in script if c not in [g[0] for g in groups]]
print('script lines without pictures:',missing)
plan=[]; t=0.0; audio=[]; marks=[]
for c,es in groups:
    L=len(voice[c])/rate if c in voice else 0
    need=L+0.45 if L else 0
    d=np.array([e['d'] for e in es],float); kind=[e['kind'] for e in es]
    if c=='render2':
        kind=['render' if k=='act' else k for k in kind]
        for i,k in enumerate(kind):
            if k=='render': d[i]=.5
    r=np.array([k=='render' for k in kind])
    if r.any():
        d[r]=np.minimum(d[r],2.0); target=max(9.0 if c=='render' else 4.5,need-d[~r].sum()); d[r]*=target/d[r].sum()
    hold=np.array([k=='hold' for k in kind]); act=~hold&~r
    tot=d.sum()
    if tot>need+1.0:
        over=tot-(need+1.0)
        if d[hold].sum()>0:
            cut=min(over,d[hold].sum()*.5); d[hold]*=1-cut/d[hold].sum(); over-=cut
        if over>0 and d[act].sum()>0: d[act]*=max(.5,1-over/d[act].sum())
    elif tot<need:
        extra=need-tot
        if d[act].sum()>0:
            add=min(extra,d[act].sum()*.35); d[act]*=1+add/d[act].sum(); extra-=add
        if hold.any():
            idx=np.where(hold)[0]
            share=extra*.6/len(idx); share=min(share,1.2); d[idx]+=share; extra-=share*len(idx)
        d[-1]+=max(0,extra)
    if c=='why': d[0]+=0.3
    if c in('reveal','reveal2'): d[-1]+=1.6
    if c=='end': d[-1]+=2.5
    start=t; acc=0
    if c in voice: audio.append((start+0.15,c))
    marks.append((c,round(start,2),round(float(d.sum()),2),round(L,2)))
    for e,dd in zip(es,d):
        plan.append((e['png'],t,t+dd,c,e['cue'] or c)); t+=dd; acc+=dd
total=t
print('total %.1f s'%total)
for m in marks: print('%-12s at %6.1f  shown %5.1f  said %5.1f'%m)
# the view over time: one target per picture, widened ahead of every dialog, then eased
@lru_cache(maxsize=None)
def native(p): return np.asarray(Image.open(p).convert('RGB'),np.int16)
def grey(a,x,y): return all(abs(int(v)-119)<9 for v in a[y,x])
@lru_cache(maxsize=None)
def dialog(p):
    a=native(p)
    if grey(a,5,190) and grey(a,295,190) and grey(a,290,30): return 'req'
    if grey(a,3,145) and grey(a,190,145) and grey(a,3,60) and not grey(a,295,100): return 'scale'
    if a[60,26][0]>100 and a[60,26][1]<40 and grey(a,30,24): return 'file'
    return None
n_=int(total*FPS); target=[]; png=[]; raw=[]; j=0
for k in range(n_):
    tt=(k+.5)/FPS
    while j+1<len(plan) and plan[j][2]<=tt: j+=1
    p,t0,t1,c,cue=plan[j]; png.append(p)
    v=VIEWS.get(cue,FULL); d=dialog(p)
    if d=='req': v=REQ
    elif d=='file' and cue!='iff': v=FILE
    elif d=='scale': v=VIEWS['scale']
    target.append(v)
eff=[min(target[max(0,k-12):k+22],key=lambda v:v[2]) for k in range(n_)]
arr=np.array([(v[0],v[1],np.log(v[2])) for v in eff]); K=19
pad=np.pad(arr,((K//2,K//2),(0,0)),'edge')
sm=np.stack([np.convolve(pad[:,i],np.ones(K)/K,'valid') for i in range(3)],1)
# whenever nothing large changes, the camera creeps out and back
views=[]; since=0; phase=0.0; mark=png[0]
for k in range(n_):
    tt=(k+.5)/FPS
    if png[k]!=mark:
        if np.abs(native(png[k])-native(mark)).mean()>.6: since=tt
        mark=png[k]
    if tt-since>1.0: phase+=1/FPS
    tri=1-abs((phase/6.0)%2-1)
    cx,cy,ls=sm[k]
    views.append((round(float(cx),1),round(float(cy),1),round(float(np.exp(ls))*(1-.07*tri),4)))
for i,(c,st,du,L) in enumerate(marks):
    if c=='open' or c=='why':
        a,b=int(st*FPS),min(n_,int((st+du)*FPS))
        lo,hi=(1.96,2.109) if c=='open' else (2.109,1.88)
        for k in range(a,b):
            u=(k-a)/(b-a); views[k]=(320,128,round(lo*(hi/lo)**u,4))
@lru_cache(maxsize=40)
def big(p): return Image.open(p).convert('RGB').resize((2560,2048),Image.NEAREST)
@lru_cache(maxsize=8)
def frame(p,v):
    cx,cy,sc=v; vw=1920/sc; vh=1080/(2*sc)
    x0=0 if vw>=640 else min(max(cx-vw/2,0),640-vw); x1=640 if vw>=640 else x0+vw
    y0=0 if vh>=256 else min(max(cy-vh/2,0),256-vh); y1=256 if vh>=256 else y0+vh
    ow=round((x1-x0)*sc); oh=round((y1-y0)*2*sc)
    im=big(p).resize((ow,oh),Image.BICUBIC,box=(x0*4,y0*8,x1*4,y1*8))
    out=Image.new('RGB',(1920,1080)); out.paste(im,((1920-ow)//2,(1080-oh)//2)); return out.tobytes()
end=0
for at,c in audio:
    if at-end>4.5: print('quiet %.1f s before %s'%(at-end,c))
    end=at+len(voice[c])/rate
if total-end>4.5: print('quiet at end %.1f'%(total-end))
if os.environ.get('DRY'): sys.exit()
n=int(total*FPS); a=np.zeros(int(n/FPS*rate),np.int16)
for at,c in audio:
    i=int(at*rate); v=voice[c][:len(a)-i]; a[i:i+len(v)]=v
w=wave.open(H+'/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(a.tobytes()); w.close()
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-i',H+'/voice.wav',
    '-af',os.environ.get('AF','loudnorm=I=-16.5:TP=-2.5:LRA=11'),'-c:v','libx264','-preset','medium','-crf','18','-threads','4','-pix_fmt','yuv420p',
    '-c:a','aac','-b:a','160k','-ar','48000','-shortest','-movflags','+faststart',H+'/landscape-amiga.mp4'],stdin=subprocess.PIPE)
j=0
for k in range(n):
    tt=(k+.5)/FPS
    while j+1<len(plan) and plan[j][2]<=tt: j+=1
    ff.stdin.write(frame(plan[j][0],views[k]))
ff.stdin.close(); ff.wait()
json.dump(marks,open(H+'/marks.json','w'))
print('done',ff.returncode)
