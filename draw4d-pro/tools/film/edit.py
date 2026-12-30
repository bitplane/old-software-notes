"""edit.py REC VOICE OUT.mp4 [from to]  -  builds the film from the logged stills: pointer, camera, narration."""
import json, os, sys, subprocess, wave, functools
import numpy as np
from PIL import Image
REC,VOICE,OUT=sys.argv[1:4]; FPS=30; PAD=80; S=3
WIDE=(460,280,960); OX,OY=50,24
def ease(u): u=min(1,max(0,u)); return u*u*(3-2*u)
@functools.lru_cache(400)
def rd(f): return np.asarray(Image.open(f).convert('RGB'))
@functools.lru_cache(24)
def big(f):
    a=np.pad(rd(f),((PAD,PAD),(PAD,PAD),(0,0)),mode='edge'); return Image.fromarray(a).resize((a.shape[1]*S,a.shape[0]*S),Image.NEAREST)
def sprite(ptr,still,p):
    a,b=rd(ptr),rd(still); px,py=int(p[0]-OX),int(p[1]-OY); x0,y0,x1,y1=max(0,px-26),max(0,py-22),min(a.shape[1],px+44),min(a.shape[0],py+40)
    m=(np.abs(a[y0:y1,x0:x1].astype(int)-b[y0:y1,x0:x1]).max(2)>12)
    if m.sum()<40: return None
    k=np.ones((S,S),np.uint8); return np.kron(a[y0:y1,x0:x1],k[...,None]),np.kron(m.astype(np.uint8),k).astype(bool),x0-px,y0-py
def wavlen(n):
    with wave.open(f'{VOICE}/{n}.wav') as w: return w.getnframes()/w.getframerate()
# --- read the takes: a list of cues, each with steps
cues=[]; last=None
for sc in sorted(os.listdir(REC)):
    d=f'{REC}/{sc}/'
    for e in json.load(open(d+'ev.json')):
        k=e['k']
        if k=='cue': cues.append(dict(name=e['name'],steps=[],first=last)); continue
        for q in ('im','ptr'):
            if e.get(q): e[q]=d+e[q]
        if 'fr' in e: e['fr']=[[f[0],d+f[1]] if isinstance(f,list) else d+f for f in e['fr']]
        if k=='still':
            if cues and cues[-1]['steps'] and 'after' not in cues[-1]['steps'][-1]: cues[-1]['steps'][-1]['after']=e['im']
            elif cues and cues[-1]['steps']: cues[-1]['steps'][-1]['after']=e['im']
            last=e['im']
            if cues and cues[-1]['first'] is None: cues[-1]['first']=last
            continue
        e['before']=last; 
        if k=='erase': last=e['im']; e['after']=last
        if k=='type': last=e['fr'][-1]; e['after']=last
        cues[-1]['steps'].append(e)
by={c['name']:c for c in cues}
look=[s for s in by['show']['steps'] if s['k']=='watch'][-1]['fr'][-1][1] if 'show' in by else cues[-1]['first']
if 'look' in by and by['look']['first']: look=by['look']['first']
def colour(f):
    a=rd(f).astype(int); return int(((a.max(2)-a.min(2))>100).sum())
# the finished rendering: the most coloured picture of the wait (the last one is blank)
look=max((f[1] for s in by['show']['steps'] if s['k']=='watch' for f in s['fr']),key=colour)
_a=rd(look).astype(int); RBG=_a[200,8]
_ys,_xs=np.where((np.abs(_a-RBG).sum(2)>30)[60:-10,10:-10]); _x0,_x1,_y0,_y1=_xs.min()+10,_xs.max()+10,_ys.min()+60,_ys.max()+60
RC=((_x0+_x1)/2,(_y0+_y1)/2,max((_x1-_x0)*1.3,(_y1-_y0)*1.3*16/9))
def still_cue(n,im,path): return dict(name=n,steps=[dict(k='hover',path=path,before=im,after=im)],first=im)
blank=by['view']['first']
R=[(330,470),(420,430),(600,380),(470,300)]
cues=[still_cue('intro',look,[(560,520),(350,430),(560,400),(700,230)]),still_cue('program',blank,[(560,430),(880,150),(885,300),(880,520),(915,170)])]+[c for c in cues if c['name']!='look' or 1]
for c in cues:
    if c['name']=='look': c.update(still_cue('look',look,[(480,480),(560,430),(620,360),(340,420),(330,360)]))
cues.append(still_cue('end',look,[(420,430),(500,330),(690,270),(660,430),(560,520)]))
# the hand moves aside once a field has been clicked, so that the number can be read
for c in cues:
    for a,b in zip(c['steps'],c['steps'][1:]):
        if a['k']=='click' and b['k']=='erase': b['off']=(a['p'][0]+62,a['p'][1]+34)
# --- natural length of every step and its camera
def dist(a,b): return ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
pos=(560,520); track=[]   # (t0,t1,step)
t=0.; marks=[]; cams=[]
def nat(s,pos):
    k=s['k']
    if k=='click': return .28+dist(pos,s['p'])/900+.32
    if k=='slide': return .28+dist(pos,s['fr'][0][0])/900+.075*len(s['fr'])+.4
    if k=='type': return .11*len(s['fr'])+.25
    if k=='erase': return .18
    if k=='key': return .35
    if k=='hover': return 3
    if k=='watch':
        return min(max(4.,.33*len(s['fr'])),11)
def cls(s):
    if s['k']=='slide': return 'W'
    if s['k'] in('type','erase'): return 'G'
    if s['k']=='click':
        x,y=s['p']
        if 835<x: return 'I'
        return 'G'
    return 'W'
for c in cues:
    n=c['name']; L=wavlen(n) if os.path.exists(f'{VOICE}/{n}.wav') else 0
    p=pos; ns=[]
    for s in c['steps']:
        ns.append(nat(s,p)); p=s['p'] if s['k']=='click' else s['fr'][-1][0] if s['k']=='slide' else s['path'][-1] if s['k']=='hover' else p
    N=sum(ns); want=L+.75
    f=max(want/N,1/1.45) if N>want else 1
    slack=max(0,want-N*f); marks.append((n,t+.2,L)); w=[(1.6 if cls(s)=='G' else 1) for s in c['steps']] or [1]
    for s,d in zip(c['steps'],ns):
        s['cue']=n
        extra=slack/len(ns); track.append((t,t+d*f+extra,s,d*f)); t+=d*f+extra
    if not c['steps']: t+=want
    pos=p
TOTAL=t+1.0
# camera: runs of steps of one class
runs=[]
for a,b,s,_ in track:
    k=cls(s) if s['k']!='hover' else 'H'
    if s['k']=='watch': k='R'
    if s['k']=='key' and runs: runs[-1][1]=b; continue
    if runs and runs[-1][2]==k: runs[-1][1]=b; runs[-1][3].append(s)
    else: runs.append([a,b,k,[s]])
def target(r):
    a,b,k,ss=r
    if k in('W','H'): return WIDE
    if k=='R': return WIDE
    if k=='I': return (565,310,710) if b-a<20 else WIDE
    pts=[s['p'] for s in ss if s['k']=='click']
    if not pts: return None
    x=np.mean([q[0] for q in pts])-OX; y=np.mean([q[1] for q in pts])-OY
    if b-a<2.6: return (565,310,710)
    if any(abs(q[0]-665)<3 for q in pts): return (450,270,600)
    x=min(x,455) if x>330 else 250
    return (x,min(max(y,150),400),520)
keys=[]
for r in runs:
    g=target(r)
    if g is None: continue
    if keys and keys[-1][1]==g: continue
    keys.append((max(0,r[0]-.35),g))
# drop camera stops that last under a second and a bit
k2=[]
for i,(a,g) in enumerate(keys):
    nxt=keys[i+1][0] if i+1<len(keys) else TOTAL
    if nxt-a<1.3 and k2 and g!=WIDE: continue
    k2.append((a,g))
def cam(t):
    v=np.array(WIDE,float)
    for a,g in k2:
        if t<a: break
        v=v+(np.array(g,float)-v)*ease((t-a)/.9)
    return v
def frame(t):
    while state['i']+1<len(track) and t>=track[state['i']][1]: 
        fin(track[state['i']]); state['i']+=1
    a,b,s,d=track[state['i']]; u=t-a; k=s['k']; im=s['before']; P=state['p']; show=True
    if k=='click':
        if state.get('sp_i')!=state['i']:
            state['sp_i']=state['i']; q=sprite(s['ptr'],s['before'],s['p']); state['sp']=q or state['sp']
        hold=(b-a)-d; m=max(.2,d-.32)+hold*.45; P=lerp(state['p'],s['p'],ease(u/m))
        if u>m+.12: im=s.get('after',s['before'])
    elif k=='slide':
        if state.get('sp_i')!=state['i']:
            state['sp_i']=state['i']; q=sprite(s['ptr'],s['before'],s['fr'][0][0]); state['sp']=q or state['sp']
        hold=(b-a)-d; m=.28+dist(state['p'],s['fr'][0][0])/900; m*=min(1,d/ (nat(s,state['p'])))
        if u<m: P=lerp(state['p'],s['fr'][0][0],ease(u/m))
        else:
            r=(b-a)-m-.35; j=int((u-m)/max(.1,r-hold*.3)*len(s['fr'])); j0=j
            if j0>=len(s['fr']) and u>b-a-.35: im=s.get('after',s['before']); P=s['fr'][-1][0]
            else: j=min(j,len(s['fr'])-1); im=s['fr'][j][1]; show=False; P=s['fr'][j][0]
    elif k=='type': 
        j=int(u/max(.05,(b-a)-.25-((b-a)-d)*.6)*len(s['fr'])); im=s['fr'][min(j,len(s['fr'])-1)]
    elif k=='erase':
        im=s['after'] if u>.1 else s['before']
    if k in('erase','type') and s.get('off'): P=lerp(state['p'],s['off'],ease(u/max(.15,min(.4,b-a))))
    elif k=='key': im=s.get('after',s['before']) if u>.2 else s['before']
    elif k=='hover':
        n=len(s['path']); seg=(b-a)/n; j=min(int(u/seg),n-1); A=state['p'] if j==0 else s['path'][j-1]; P=lerp(A,s['path'][j],ease((u-j*seg)/(seg*.6)))
    elif k=='watch':
        fr=s['fr']; j=int(u/(b-a)*len(fr)) if len(fr)>12 else int(np.searchsorted([f[0]*(b-a)*.75/max(fr[-1][0],.1) for f in fr],u,'right')-1)
        im=fr[max(0,min(j,len(fr)-1))][1]; show=False
    return im,P,show
def fin(tr):
    s=tr[2]; k=s['k']
    if k=='click': state['p']=s['p']
    if k=='slide': state['p']=s['fr'][-1][0]
    if k=='hover': state['p']=s['path'][-1]
    if s.get('off'): state['p']=s['off']
def lerp(a,b,u): return (a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)
state=dict(i=0,p=(560,520),sp=None)
# red arrow for the opening, from the first pointer picture on the rendering screen or the first click
for tr in track:
    if tr[2].get('ptr'):
        s=tr[2]; state['sp']=sprite(s['ptr'],s['before'],s['p'] if s['k']=='click' else s['fr'][0][0]); break
if __name__=='__main__':
    print('length %.1f'%TOTAL)
    for m in marks: print('%7.2f %-9s %.1f'%(m[1],m[0],m[2]))
    # sound
    ins=[];fl=[]
    for i,(n,a,L) in enumerate([m for m in marks if m[2]]):
        ins+=['-i',f'{VOICE}/{n}.wav']; fl.append(f'[{i}]aresample=48000,adelay={int(a*1000)}:all=1[a{i}]')
    fl.append(''.join(f'[a{i}]' for i in range(sum(1 for m in marks if m[2])))+f'amix={sum(1 for m in marks if m[2])}:normalize=0,apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[o]')
    subprocess.run(['ffmpeg','-y','-v','error',*ins,'-filter_complex',';'.join(fl),'-map','[o]','-ac','2',OUT+'.wav'],check=True)
    n=int(TOTAL*FPS); every=int(os.environ.get('SHEET','0'))
    if every:
        os.makedirs(OUT+'.sheet',exist_ok=True)
    else:
        ff=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-i',OUT+'.wav','-af','loudnorm=I=-16.5:TP=-2:LRA=11','-ar','48000','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t','%.3f'%(n/30),'-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    prev=None
    for i in range(n):
        t=i/FPS
        if t<TOTAL-1.0: r=frame(t)
        im,P,show=r
        if every and i%every: continue
        cx,cy,w=cam(t)
        ta,tb,st,_=track[state['i']]; u=min(1,max(0,(t-ta)/(tb-ta))); bg=rd(im)[200,8].astype(int)
        if np.abs(bg-RBG).sum()<12: cx,cy,w=RC
        elif bg.sum()<120: cx,cy,w=RC[0],RC[1],RC[2]*1.25
        if st['k']=='hover':
            w*=1-.14*u; cx+=(430-cx)*.15*u
        key=(im,tuple(np.round(P,2)),show,round(cx,2),round(cy,2),round(w,2))
        if prev and prev[0]==key: out=prev[1]
        else:
            B=big(im)
            if show and state['sp'] is not None:
                a,m,dx,dy=state['sp']; X=round((P[0]-OX+dx+PAD)*S); Y=round((P[1]-OY+dy+PAD)*S); B=B.copy()
                h=min(m.shape[0],B.height-Y); ww=min(m.shape[1],B.width-X)
                if h>0 and ww>0: B.paste(Image.fromarray(a[:h,:ww].copy()),(X,Y),Image.fromarray((m[:h,:ww]*255).astype(np.uint8)))
            h2=w*9/16; x0=(cx-w/2+PAD)*S; y0=(cy-h2/2+PAD)*S; f=1920/(w*S)
            out=B.resize((1920,1080),Image.BOX if f<.6 else Image.BILINEAR,box=(max(0,x0),max(0,y0),min(B.width,x0+w*S),min(B.height,y0+h2*S)))
            prev=(key,out)
        if every: out.resize((640,360)).save(f'{OUT}.sheet/{i//30:04d}.jpg')
        else: ff.stdin.write(out.tobytes())
    if not every: ff.stdin.close(); ff.wait()
