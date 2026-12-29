#!/usr/bin/env python3
"""cut.py OUT.mp4 [FROM TO] - puts the two takes, the opening and the ending together with the voice. 30 pictures a second. "-" only prints the length."""
import json,os,subprocess,sys
from multiprocessing import Pool
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film as F
from avi import Avi
W=F.W; FPS=F.FPS; L=F.L
def take(n):                               # the plan of a take, without running the Atari
    k={}; run=F.Film.run; F.Film.run=lambda s,*a,**q:k.setdefault('h',s); d=json.dump; json.dump=lambda *a,**q:None; out=sys.stdout; sys.stdout=open(os.devnull,'w')
    F.open=lambda *a,**q:__import__('io').StringIO(); getattr(F,n)(); del F.open; F.Film.run=run; json.dump=d; sys.stdout=out; return k['h']
M=take('model'); N=take('solid')
ease=lambda u:u*u*u*(10-15*u+6*u*u)
class Clip:                                # a stretch of a take, with its own camera
    def __init__(s,h,name,f0,f1):
        s.h,s.name,s.f0,s.f1=h,name,f0,f1; s.t0=h.ft(f0); s.len=h.ft(f1)-s.t0; s.looks=[(h.ft(a)-s.t0,x,y,z,c) for a,x,y,z,c in h.looks]
        cuts=sorted({f0,f1}|{x for a,b,v in h.fasts for x in(a,b) if f0<x<f1}); s.tab=[(h.ft(f)-s.t0,f) for f in cuts]
    def frame(s,t):
        for (a,f),(b,g) in zip(s.tab,s.tab[1:]):
            if t<=b: return f+(g-f)*(t-a)/max(b-a,1e-6)
        return s.f1
    def view(s,t):
        v=(320,200,400)
        for a,x,y,z,c in s.looks:
            if t<a: break
            u=ease(min(1,(t-a)/c)) if c else 1; v=(v[0]+(x-v[0])*u,v[1]+(y-v[1])*u,v[2]*(z/v[2])**u)
        return v
class Still(Clip):
    def __init__(s,name,f,sec,a,b): s.name,s.f,s.len,s.a,s.b=name,f,sec,a,b
    def frame(s,t): return s.f
    def view(s,t): u=t/s.len; return tuple(p+(q-p)*u for p,q in zip(s.a,s.b))
m=dict(M.marks); n=dict(N.marks); voice=[]; clips=[]; T=0
def add(c,v=()):
    global T
    clips.append((T,c)); voice.extend((T+a,k) for a,k in v); T+=c.len
def pieces(h,name,f0,f1): add(Clip(h,name,f0,f1),[(h.ft(f)-h.ft(f0),k) for k,f in h.marks if k in L and f0<=f<f1])
p1=n['picture']-20; p2=n['picture2']-20
add(Still('solid',p1,L['01a']+1.4,(320,200,400),(320,250,300)),[(.8,'01a')])
a=m['09c']+1.2*FPS; add(Clip(M,'model',a,a+(L['01b']+.7)*FPS),[(.1,'01b')])
pieces(M,'model',m['start'],M.f)
pieces(N,'solid',n['start'],n['picture']+(L['11c']+1.6)*FPS)
for i,k in enumerate('ABCDEF'): add(Still('model',M.closed[k],.85,(210,200,270),(210,200,270)),[(.15,'12a')] if k=='A' else ())
add(Still('solid',p2,L['12a']-.85*6+3.2,(320,220,400),(320,260,290)))
XF=.25; A={}; last={}
def one(c,t):
    if c.name not in A: A[c.name]=Avi(f'{W}/run/{c.name}.avi')
    f=round(c.frame(t)); x,y,h=c.view(t); w=h*16/9; key=(hash(A[c.name].raw(f)),round(x,2),round(y,2),round(h,2))
    if last.get('k')==key: return last['i']
    if h<399: x=min(max(x,w/2),640-w/2) if w<640 else 320; y=min(max(y,h/2),400-h/2)
    k=int(1080/h)+2; q=Image.new('L',(720,420),24); q.paste(A[c.name][f],(40,10))
    l,u=x-w/2+40,y-h/2+10; l0,u0=int(max(l-1,0)),int(max(u-1,0)); q=q.crop((l0,u0,min(int(l+w)+2,720),min(int(u+h)+2,420)))
    q=q.resize((q.width*k,q.height*k),Image.NEAREST)
    i=q.resize((1920,1080),Image.BOX,box=(max((l-l0)*k,0),max((u-u0)*k,0),min((l+w-l0)*k,q.width),min((u+h-u0)*k,q.height)))
    last.update(k=key,i=i); return i
def pic(i):
    t=i/30; j=max(j for j,(a,c) in enumerate(clips) if a<=t+1e-9); t0,c=clips[j]; r=one(c,t-t0)
    if j+1<len(clips) and clips[j+1][0]-t<XF: return Image.blend(r,one(clips[j+1][1],0),1-(clips[j+1][0]-t)/XF)
    if t<.6: return Image.blend(Image.new('L',r.size,0),r,t/.6)
    if T-t<1: return Image.blend(Image.new('L',r.size,0),r,max(0,T-t))
    return r
def part(a):
    i0,i1,out=a; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','26','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for i in range(i0,i1): p.stdin.write(pic(i).tobytes())
    p.stdin.close(); p.wait(); return out
if __name__=='__main__':
    out=sys.argv[1]; n0,n1=(int(float(x)*30) for x in sys.argv[2:4]) if len(sys.argv)>3 else (0,round(T*30)); os.nice(10); os.makedirs(W+'/edit',exist_ok=True)
    print('length',round(T,2)); json.dump([(round(t,2),k) for t,k in voice],open(W+'/edit/cues.json','w'))
    if out=='-': sys.exit()
    if out.endswith('.png'):               # contact sheet: cut.py SHEET.png FROM TO, a still every 5 seconds
        s=[pic(i).resize((480,270)) for i in range(n0,n1,150)]; o=Image.new('L',(480*5,270*((len(s)+4)//5)))
        for i,q in enumerate(s): o.paste(q,(480*(i%5),270*(i//5)))
        o.save(out); sys.exit()
    q=[(i,min(i+300,n1),f'{W}/edit/p{i:06d}.mp4') for i in range(n0,n1,300)]
    with Pool(4) as p: o=p.map(part,q,chunksize=1)
    open(W+'/edit/list','w').write(''.join(f"file '{x}'\n" for x in o))
    ins=[]; fl=[]
    for j,(t,k) in enumerate(voice): ins+=['-i',f'{W}/wav/{k}.wav']; fl.append(f'[{j}]aresample=48000,adelay={round(t*1000)}[a{j}]')
    g=';'.join(fl)+';'+''.join(f'[a{j}]' for j in range(len(voice)))+f'amix={len(voice)}:normalize=0,apad,atrim=0:{T}[o]'
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',g,'-map','[o]',W+'/edit/voice.wav'],check=True)
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',W+'/edit/voice.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=float([l for l in e.splitlines() if ' I:' in l][-1].split()[1]); print('voice',I)
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/edit/list','-ss',str(n0/30),'-t',str((n1-n0)/30),'-i',W+'/edit/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={-16.5-I}dB,alimiter=limit=0.84:level=false','-c:a','aac','-b:a','160k','-ar','48000','-t',str((n1-n0)/30),'-movflags','+faststart',out],check=True)
