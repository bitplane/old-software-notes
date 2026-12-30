#!/usr/bin/env python3
"""cut.py OUT.mp4 [CUE CUE ...] - puts the takes in script order under the voice, with a camera that glides to what he talks about."""
import json,os,re,subprocess,sys,wave
import numpy as np
from PIL import Image
D=os.path.abspath(__file__+'/../..'); W=os.path.expanduser('~/work/athena-ii'); FPS=30; LEAD=.25; Z=3
ORDER=[l.split(' | ')[0] for l in open(D+'/plan/script.txt') if ' | ' in l]
out=sys.argv[1]; cues=sys.argv[2:] or ORDER
# a view is centre x, centre y, width, in Atari pixels. Zoomed views stay clear of the prompt line at the top and the figures at the bottom.
WIDE=(320,200,712); FISH=(318,150,410); LOW=(318,218,520); GRID=(322,205,470); ALL=(318,215,520)
def P(x,y,w): return (318+36*x,210-30*y,w)
VIEW={ # cue: [(part of the cue, view)]
 '01a':[(0,ALL)],'01b':[(0,FISH)],'01c':[(0,FISH)],
 '02a':[(0,WIDE)],
 '03a':[(.3,GRID)],'03b':[(0,WIDE),(.22,GRID),(.8,WIDE)],'03c':[(.3,GRID),(.92,WIDE)],
 '04a':[(.25,GRID),(.95,WIDE)],
 '05a':[(0,WIDE),(.6,GRID),(.95,WIDE)],'05b':[(.1,FISH)],'05c':[(0,FISH)],'05d':[(0,WIDE),(.5,FISH)],'05e':[(0,FISH)],
 '06a':[(0,WIDE),(.4,P(3,2,300))],'06b':[(0,P(3,2,300))],
 '07a':[(0,FISH)],'07b':[(0,WIDE),(.42,FISH)],'07c':[(0,FISH)],
 '08a':[(0,WIDE),(.35,P(0,1.5,400))],'08b':[(0,WIDE),(.42,P(-3.2,1.6,260))],'08c':[(0,WIDE),(.5,P(-3.2,1.6,260))],'08d':[(0,WIDE),(.5,P(-3.8,1.4,240))],
 '09a':[(0,WIDE),(.2,GRID),(.75,(212,215,300))],'09b':[(0,(212,215,300)),(.12,FISH)],'09c':[(0,FISH)],
 '10a':[(0,WIDE),(.4,LOW)],'10b':[(0,LOW)],
 '11a':[(0,WIDE),(.5,LOW)],'11b':[(0,LOW)],'11c':[(0,WIDE),(.6,LOW)],'11d':[(0,LOW)],
 '12d':[(.3,ALL)],'13a':[(0,FISH)],'13b':[(0,FISH),(.3,ALL)]}
def dialog(img):
    "where a menu board or an alert is open (its grey is a checkerboard), as x0,y0,x1,y1"
    g=np.unpackbits(img,axis=1).astype(bool); c=(g[:,1:]^g[:,:-1])[:-1]&(g[1:]^g[:-1])[:,:-1]
    b=c[:392,:632].reshape(49,8,79,8).mean((1,3))>.95; b[:,:8]=False; b[:,72:]=False
    if b.sum()<25: return None
    ys,xs=np.nonzero(b); return (xs.min()*8,ys.min()*8,xs.max()*8+8,ys.max()*8+8)
def holds(v,d):
    x,y,w=v; h=w*9/16; return x-w/2<=d[0]-4 and x+w/2>=d[2]+4 and y-h/2<=d[1]-4 and y+h/2>=d[3]+4
def around(d):
    w=max(440,(d[2]-d[0])*1.12,(d[3]-d[1]+10)*16/9)
    return ((d[0]+d[2])/2,(d[1]+d[3])/2,w) if w<=560 else WIDE
def camera():
    "one view for every picture of the film: the plan, pulled back for open menus and for presses on the side icons, then smoothed"
    takes=[np.load(f'{W}/takes/{c}.npz') for c in cues]; plan=[]; dlg=[]; press=[]; off=0; cur=np.array(VIEW.get(cues[0],[(0,WIDE)])[0][1],float); seen={}
    for c,t in zip(cues,takes):
        imgs,seq=t['imgs'],t['seq']; n=len(seq); keys={round(a*n):np.array(v,float) for a,v in VIEW.get(c,[(0,WIDE)])}
        for i in range(n):
            cur=keys.get(i,cur); plan.append(cur)
            k=(c,int(seq[i]))
            if k not in seen: seen[k]=dialog(imgs[seq[i]])
            dlg.append(seen[k])
        press+=[off+int(p[0]) for p in t['presses'] if not p[3] and not 64<=p[1]<=576]; off+=n
    T=np.array(plan)
    for i,d in enumerate(dlg):
        if d:
            for j in range(max(0,i-18),min(off,i+5)):
                if not holds(T[j],d): T[j]=around(d)
    for p in press: T[max(0,p-36):p+9]=WIDE
    k=np.ones(31)/31
    for _ in range(2): T=np.stack([np.convolve(np.pad(T[:,j],15,mode='edge'),k,'valid') for j in range(3)],1)
    # a very slow drift in and out, so the picture never stands dead still while only the small pointer moves
    T[:,2]*=1+.025*(1-np.cos(2*np.pi*np.arange(off)/(FPS*12)))
    return takes,T
def frames():
    takes,T=camera(); g_=0; last=shown=None
    for c,t in zip(cues,takes):
        imgs,seq=t['imgs'],t['seq']
        for i in range(len(seq)):
            view=T[g_]; g_+=1
            key=(c,int(seq[i]),tuple(np.round(view,2)))
            if key!=last:
                if shown!=key[:2]:
                    g=255-np.unpackbits(imgs[seq[i]],axis=1)*255; shown=key[:2]
                    a=np.full((440,760),29,np.uint8); a[20:420,60:700]=np.where(g>0,242,8); big=Image.fromarray(a.repeat(Z,0).repeat(Z,1))
                x,y,w=view; w=min(w,760); h=w*9/16; x=min(760-w/2,max(w/2,x+60)); y=min(440-h/2,max(h/2,y+20))
                pic=big.resize((1920,1080),Image.BILINEAR,box=((x-w/2)*Z,max(0,(y-h/2)*Z),min(760*Z,(x+w/2)*Z),min(440*Z,(y+h/2)*Z))).tobytes(); last=key
            yield pic
def sound(f):
    first=wave.open(f'{W}/voice/{cues[0]}.wav'); r=first.getframerate(); m=[]; pos=0; tl=[]
    for c in cues:
        w=wave.open(f'{W}/voice/{c}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16); n=len(np.load(f'{W}/takes/{c}.npz')['seq'])
        s=round((pos+n)*r/FPS)-round(pos*r/FPS); b=np.zeros(s,np.int16); l=round(LEAD*r); assert l+len(a)<=s,c; b[l:l+len(a)]=a; m.append(b)
        tl.append(f'{c}\t{pos/FPS:.2f}\t{(pos+n)/FPS:.2f}\t{len(a)/r:.2f}'); pos+=n
    with wave.open(f,'wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(r); o.writeframes(np.concatenate(m).tobytes())
    open(f'{W}/timeline.tsv','w').write('cue\tstart\tend\tvoice\n'+'\n'.join(tl)+'\n'); return pos
n=sound(W+'/mix.wav'); print('pictures',n,'seconds',n/FPS,flush=True)
filt='pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6'
rep=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',W+'/mix.wav','-af',filt+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(re.findall(r'\{[^{}]+\}',rep)[-1])
filt+=f":measured_I={j['input_i']}:measured_LRA={j['input_lra']}:measured_TP={j['input_tp']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
p=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo','-pix_fmt','gray','-s','1920x1080','-r','30','-i','-','-i',W+'/mix.wav',
  '-af',filt,'-c:v','libx264','-threads','4','-preset','medium','-tune','animation','-crf','23','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
  '-c:a','aac','-b:a','160k','-ar','48000','-map_metadata','-1','-movflags','+faststart',out],stdin=subprocess.PIPE)
for b in frames(): p.stdin.write(b)
p.stdin.close(); sys.exit(p.wait())
