"""Joins the recorded scenes, moves the camera and lays the narration under it. cut.py TAKE OUT.mp4 scene scene ..."""
import json,re,subprocess,sys,wave,os
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
W0=os.path.dirname(os.path.abspath(__file__)); take,out=sys.argv[1:3]; scenes=sys.argv[3:]; FPS=30
ease=lambda u:u*u*u*(u*(6*u-15)+10)
def camera(cams,n,cur):
    path=[];a=b=cur;t0=0;d=1;cams=sorted(cams,key=lambda c:c[0]);k=0
    for f in range(n):
        while k<len(cams) and cams[k][0]<=f:
            a=path[-1] if path else cur; b=tuple(cams[k][1:4]); t0=f; d=max(1,cams[k][4]*FPS); k+=1
            if cams[k-1][4]==0: a=b
        u=ease(min(1,(f-t0)/d)); path.append(tuple(p+(q-p)*u for p,q in zip(a,b)))
    return path
def shot(args):
    im,(x,y,w)=args; h=w*9/16; l=min(max(x-w/2,0),1280-w); t=min(max(y-h/2,0),720-h)
    return im.resize((1920,1080),Image.BICUBIC,box=(l,t,l+w,t+h)).tobytes()
S=[json.load(open(f'{take}/{s}/log.json')) for s in scenes]
total=sum(len(s['idx']) for s in S); rate=22050; aud=np.zeros(int((total/FPS+.1)*rate),np.float32); o=0; marks=[]
for n,s in zip(scenes,S):
    marks.append((n,o/FPS))
    for i,f in s['voices']:
        with wave.open(f'{W0}/voice/{i}.wav') as w: v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
        p=int((o+f)/FPS*rate); aud[p:p+len(v)]+=v; marks.append((i,(o+f)/FPS))
    o+=len(s['idx'])
aud=aud[:int(total/FPS*rate)]
with wave.open(out+'.wav','wb') as w: w.setparams((1,2,rate,0,'NONE','')); w.writeframes((np.clip(aud,-1,1)*32767).astype(np.int16).tobytes())
m=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',out+'.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
gain=-16.5-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',m)[-1]); print('seconds',total/FPS,'gain',gain)
json.dump(marks,open(out+'.marks.json','w'))
enc=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-i',out+'.wav',
 '-map','0:v','-map','1:a','-c:v','libx264','-threads','4','-preset','fast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
 '-vf','scale=out_color_matrix=bt709:out_range=tv','-af',f'aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.79:level=false:latency=true','-c:a','aac','-b:a','128k','-movflags','+faststart',out],stdin=subprocess.PIPE)
def prep(path):
    """raw frame -> frame to show (a menu caught before Windows painted it is skipped), and the still group it belongs to"""
    dec=subprocess.Popen(['ffmpeg','-v','error','-i',path,'-f','rawvideo','-pix_fmt','rgb24','-fps_mode','passthrough','-'],stdout=subprocess.PIPE)
    bad=[];grp=[];prev=ref=None;g=0
    while True:
        b=dec.stdout.read(1280*720*3)
        if len(b)<1280*720*3: break
        f=np.frombuffer(b,np.uint8).reshape(720,1280,3); white=(f==255).all(2); isbad=False
        if prev is not None:
            new=white&(prev.max(2)<60)
            if new.sum()>2500:
                ys,xs=np.nonzero(new); y0,y1,x0,x1=np.percentile(ys,1),np.percentile(ys,99),np.percentile(xs,1),np.percentile(xs,99)
                isbad=white[int(y0):int(y1)+1,int(x0):int(x1)+1].mean()>.99
        if ref is None or (f!=ref).any(2).sum()>1500: ref=f; g+=1
        bad.append(isbad); grp.append(g)
        if not isbad: prev=f
    show=list(range(len(bad)))
    for k in range(len(bad)-2,-1,-1):
        if bad[k]: show[k]=show[k+1]
    return show,grp,sum(bad)
def breathe(path,keys,a=.045):
    """where neither the program nor the camera moves for over two seconds, push in a little and back"""
    n=len(path); i=0; out=list(path)
    while i<n:
        j=i+1
        while j<n and keys[j]==keys[i] and max(abs(p-q) for p,q in zip(path[j],path[j-1]))<.4: j+=1
        L=j-i
        if L>66:
            m=-(-L//170)
            for k in range(L):
                u=(k*m/L)%1; x,y,w=path[i+k]; out[i+k]=(x,y,w*(1-a*np.sin(np.pi*u)**2))
        i=j
    return out
def nudge(path,o):
    # the few stretches freezedetect still found
    out=list(path)
    for t0,t1 in ((107.8,112.2),(189.1,193.4),(233.2,237.6),(287.3,291.8)):
        a,b=int((t0-.2)*FPS),int((t1+.2)*FPS)
        for k in range(len(out)):
            if a<=o+k<b:
                x,y,w=out[k]; out[k]=(x,y,w*(1-.06*np.sin(np.pi*(o+k-a)/(b-a))**2))
    return out
cur=(640,360,1280); done=0
with ThreadPoolExecutor(4) as ex:
    for n,s in zip(scenes,S):
        path=camera(s['cams'],len(s['idx']),cur); cur=path[-1]
        show,grp,nbad=prep(f'{take}/{n}/raw.mkv'); idx=[show[max(0,i)] for i in s['idx']]
        path=nudge(breathe(path,[grp[i] for i in idx]),done); done+=len(idx); print(n,'unpainted',nbad,flush=True)
        dec=subprocess.Popen(['ffmpeg','-v','error','-i',f'{take}/{n}/raw.mkv','-f','rawvideo','-pix_fmt','rgb24','-fps_mode','passthrough','-'],stdout=subprocess.PIPE)
        have=-1; im=None; todo=[]; last=(None,None,None)
        def flush():
            global todo
            for b in ex.map(shot,todo): enc.stdin.write(b)
            todo=[]
        for i,c in zip(idx,path):
            while have<i: im=Image.frombuffer('RGB',(1280,720),dec.stdout.read(1280*720*3),'raw','RGB',0,1); have+=1
            todo.append((im,c))
            if len(todo)==32: flush()
        flush(); dec.kill(); print(n,flush=True)
enc.stdin.close(); print('encoder',enc.wait())
