#!/usr/bin/env python3
"""cut.py TAKE WAVDIR WORK OUT.mp4 [still SEC NAME ...] - frames the take (zooms, a light ring round the small Atari pointer, a marker over
the numbers being talked about), lays the voice under it and encodes. VIEWS and MARKS below are given per cue, times as a part of the cue."""
import json,math,os,subprocess,sys,wave
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent; FPS=30; LEAD=.25; BG=(23,23,23)
TAKE,WAV,WORK,OUT=sys.argv[1:5]; WORK=os.path.abspath(WORK); os.makedirs(WORK,exist_ok=True)
I=[]; S=[]; P=[]; C={}; PR=[]
for f in TAKE.split(','):      # cues of a later take replace the same cues of an earlier one
    z=np.load(f+'.npz'); J=json.load(open(f+'.json')); o=len(S)
    S+=[int(i)+len(I) for i in z['seq']]; P+=[tuple(map(int,q)) for q in z['ptr']]; I+=list(z['imgs'])
    PR+=[(q[0]+o,)+tuple(q[1:]) for q in J['presses']]; C.update({c:(v[0]+o,v[1]+o,v[2]) for c,v in J['cues'].items()})
ORDER=['01a','01b']+[c for c in C if c not in('01a','01b','09a')]+[c for c in ['09a'] if c in C]; ORDER=[c for c in ORDER if c in C]
A=(0,0,640); SEL=(0,37,640); YD=(150,60,464)
VIEWS={ # cue: [(when, x, y, width)]; the height is 9/16 of the width
 '01a':[(0,)+A,(.5,)+YD],'01b':[(0,)+YD,(.3,180,140,300),(.8,)+YD],
 'intro':[(0,)+A,(.05,120,50,448)],'01c':[(0,)+A],'02a':[(0,)+A,(.05,0,20,480)],
 '02b':[(0,0,0,480),(.1,0,0,320)],'02c':[(0,0,0,320)],'02d':[(0,0,0,320),(.35,0,20,320)],
 '02e':[(0,0,130,384)],'02f':[(0,0,130,384)],'03a':[(0,)+A],
 '03b':[(0,)+A,(.12,0,0,400),(.55,)+SEL],'03c':[(0,)+SEL,(.02,)+A,(.2,140,90,336)],
 '03d':[(0,140,0,448),(.6,140,60,384)],'03e':[(0,140,60,384),(.55,160,100,320)],
 '04a':[(0,160,100,320),(.3,)+A,(.62,220,0,400)],'04b':[(0,220,0,400),(.02,140,100,360),(.93,)+A],'04c':[(0,)+A,(.05,0,0,400),(.55,)+SEL],
 '04d':[(0,)+SEL,(.03,)+A,(.5,)+A],'04e':[(0,)+A],'04f':[(0,)+A,(.45,150,150,320)],
 '05a':[(0,150,150,320),(.05,)+A,(.4,)+SEL,(.85,)+A],'05b':[(0,)+A,(.05,80,0,400),(.3,10,60,620)],
 '05c':[(0,10,60,620),(.05,310,90,320)],'05d':[(0,310,90,320),(.1,170,120,400),(.7,)+A],
 '05e':[(0,)+A,(.3,0,0,400),(.58,)+SEL],'06a':[(0,)+SEL,(.02,)+A,(.4,140,100,360)],'06b':[(0,140,100,360),(.05,)+A,(.5,)+SEL],
 '06c':[(0,)+SEL,(.03,)+A],'06d':[(0,)+A,(.05,200,190,240)],'06e':[(0,200,190,240),(.15,)+YD],
 '09a':[(0,)+A,(.2,)+YD],
 '07a':[(0,)+YD,(.03,)+A,(.2,150,0,440)],'07b':[(0,150,0,440),(.1,210,110,320)],
 '07c':[(0,210,110,320),(.05,60,0,440),(.3,130,120,380),(.93,)+A],'07d':[(0,)+A,(.2,150,90,384),(.6,)+A],
 '08a':[(0,)+A,(.35,)+SEL],'08b':[(0,)+SEL,(.1,250,0,380),(.55,)+SEL],'08c':[(0,)+SEL,(.05,0,0,400),(.9,)+A]}
MARKS={ # cue: [(from, to, x, y, w, h)] marker
 '02b':[(.05,1,0,0,60,16)],'02c':[(0,.42,0,16,60,16),(.42,1,0,32,60,16)],
 '02d':[(.08,.47,0,48,92,16),(.47,.84,0,48,92,16),(.86,1,0,48,92,16)],
 '02e':[(0.02,.2,0,208,92,16),(.22,.36,0,224,124,16),(.36,.5,0,224,20,16),(.5,1,22,224,98,16)],'02f':[(0,.55,22,224,98,16)]}
tl=[]; at=0   # (cue, first film picture, first take picture, how many, stands still?)
for c in ORDER:
    s,e,d=C[c]; n=e-s
    if c=='01c' and '08a' in C:   # the program is introduced over the finished yard, then comes the empty desktop
        m=int(n*.52); tl+=[('intro',at,C['08a'][0],m,True),(c,at+m,s+m,n-m,False)]
    else: tl.append((c,at,s,n,False))
    at+=n
TOTAL=at
def ease(u): u=min(1,max(0,u)); return u*u*u*(10-15*u+6*u*u)
def cam(c,k,n):
    ks=VIEWS.get(c,[(0,)+A]); v=np.array(ks[0][1:],float); T=26
    for a,*w in ks[1:]: v=v+(np.array(w,float)-v)*ease((k-a*n)/T)
    x,y,w=v; h=w*9/16
    return (min(max(x,0),640-w),min(max(y,0),400-h),w,h)
cache={}
def base(i):
    a=np.unpackbits(I[i],axis=1)*255
    return Image.fromarray(np.kron(a,np.ones((4,4),np.uint8))).convert('RGB')
@__import__('functools').lru_cache(None)
def gui(i): return bool((np.unpackbits(I[i][14:22],axis=1).mean(1)<.02).any())
INSET={'02d':.3,'02e':0,'02f':0}   # the program's own picture of the henhouse beside its numbers, with the five corners of the front marked
if not (HERE/'front.json').exists(): INSET={}
else: FRONT=json.load(open(HERE/'front.json')); PIC=Image.open(HERE/'front.png').convert('RGB'); FONT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44)
def inset(out,c,u,n):
    x0,y0,w,h=FRONT['crop']; f=960/w; pic=PIC.resize((960,round(h*f)),Image.BOX,box=(x0,y0,x0+w,y0+h)); lay=pic.convert('RGBA'); d=ImageDraw.Draw(lay)
    q=[((x-x0+.5)*f,(y-y0+.5)*f) for x,y in FRONT['corners']]; q.append(q[0]); walk=[]; dots=[]
    if c=='02d': dots=[0] if u>.45 else []
    elif c=='02e':
        v=(u-.53)/.31*5                 # one, two, three, four, five, back to one
        dots=[i for i in range(5) if v>=i] or ([0] if u<.03 else []); walk=v
    else: walk=(u*n/30/3.2*5)%5; dots=range(5)
    if c!='02d' and walk>0:
        p=[q[0]]; w=min(5,walk) if c=='02e' else walk
        for i in range(5):
            t=min(1,w-i)
            if t<=0: break
            p.append((q[i][0]+(q[i+1][0]-q[i][0])*t,q[i][1]+(q[i+1][1]-q[i][1])*t))
        d.line(p,fill=(235,150,20,255),width=11,joint='curve'); x,y=p[-1]; d.ellipse((x-15,y-15,x+15,y+15),fill=(235,150,20,255))
    cx=sum(x for x,_ in q[:5])/5; cy=sum(y for _,y in q[:5])/5
    for i in dots:
        x,y=q[i]; d.ellipse((x-13,y-13,x+13,y+13),fill=(235,150,20,255)); L=math.hypot(x-cx,y-cy); d.text((x+(x-cx)/L*46,y+(y-cy)/L*46),str(i+1),font=FONT,fill=(200,90,0,255),anchor='mm')
    a=ease((u-INSET[c])*n/20) if c=='02d' else ease((1-u)*n/10) if c=='02f' else 1
    X,Y=920,(1080-lay.height)//2; bg=out.crop((X,Y,X+960,Y+lay.height)); out.paste(Image.blend(bg,lay.convert('RGB'),a),(X,Y)); return out
def render(c,sk,k,n):
    im=base(S[sk]); d=ImageDraw.Draw(im,'RGBA')
    x,y,w,h=cam(c,k,n)
    for a,b,mx,my,mw,mh in MARKS.get(c,[]):
        if a*n<=k<b*n:
            box=(mx*4,my*4,(mx+mw)*4,(my+mh)*4); q=im.crop(box); r=Image.composite(Image.new('RGB',q.size,(255,214,70)),Image.new('RGB',q.size,(0,0,0)),q.convert('L')); im.paste(r,box[:2])
    if gui(S[sk]):   # the Atari has no pointer on its text screens
        px,py=P[sk]; px+=.5; py+=.5; f=w/640; r=11*f**.6
        pr=[sk-p[0] for p in PR if 0<=sk-p[0]<12]
        lay=Image.new('RGBA',(400,400),(0,0,0,0)); q=ImageDraw.Draw(lay); R=r*4
        if pr:
            g=R*(1.0+pr[-1]*.05); q.ellipse((200-g,200-g,200+g,200+g),fill=(240,130,30,int(150*(1-pr[-1]/12))+30))
        q.ellipse((200-R,200-R,200+R,200+R),fill=(255,205,40,95))
        im.paste(lay,(round(px*4)-200,round(py*4)-200),lay)
    out=im.resize((1920,1080),Image.BOX if w>=640 else Image.BILINEAR,box=(x*4,y*4,(x+w)*4,(y+h)*4),reducing_gap=None)
    return inset(out,c,k/n,n) if c in INSET else out
def key(c,sk,k,n):
    m=tuple(a*n<=k<b*n for a,b,*_ in MARKS.get(c,[])); pr=[sk-p[0] for p in PR if 0<=sk-p[0]<12]
    return (S[sk],tuple(P[sk]),tuple(round(v,3) for v in cam(c,k,n)),m,tuple(pr),c in INSET and k)
def frame(t):
    for c,a,s,n,still in tl:
        if t<a+n: return c,(s if still else s+t-a),t-a,n
def part(i,a,b):
    f=f'{WORK}/part{i}.mp4'
    p=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
      '-c:v','libx264','-preset','superfast','-crf','16','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f],stdin=subprocess.PIPE)
    last=None
    for t in range(a,b):
        q=frame(t); k=key(*q)
        if k!=last: buf=render(*q).tobytes(); last=k
        p.stdin.write(buf)
    p.stdin.close(); assert p.wait()==0; return f
def stamp(s): return f'{int(s//60)}:{s%60:04.1f}'
if len(sys.argv)>5 and sys.argv[5]=='still':
    for s in sys.argv[6:]: render(*frame(int(float(s)*30))).save(f'{WORK}/still-{s}.png')
elif len(sys.argv)>5 and sys.argv[5]=='sheet':   # a quick look at each cue: start, middle, end
    ims=[]
    for c,a,s,n,still in tl:
        for u in(.3,.62,.97):
            k=int((n-1)*u); im=render(*frame(a+k)).resize((480,270),Image.BILINEAR); ImageDraw.Draw(im).text((4,255),f'{c} {u} {stamp((a+k)/30)}',fill=(220,0,0)); ims.append(im)
    for g in range(0,len(ims),30):
        m=Image.new('RGB',(5*484,6*274),(200,0,0))
        for j,im in enumerate(ims[g:g+30]): m.paste(im,(j%5*484,j//5*274))
        m.save(f'{WORK}/sheet{g//30}.png')
else:
    if __name__=='__main__':
        from multiprocessing import Pool
        N=16; b=[TOTAL*i//N for i in range(N+1)]
        with Pool(4) as p: fs=p.starmap(part,[(i,b[i],b[i+1]) for i in range(N)])
        open(f'{WORK}/list','w').write(''.join(f"file '{f}'\n" for f in fs))
        rate=22050; mix=np.zeros(int(TOTAL/30*rate)+1,np.int16)
        with open(f'{WORK}/timeline.tsv','w') as tf:
            for c,a,s,n,still in tl:
                if c=='01c': continue
                c='01c' if c=='intro' else c
                with wave.open(f'{WAV}/{c}.wav') as w: v=np.frombuffer(w.readframes(w.getnframes()),np.int16); assert w.getframerate()==rate
                o=int((a/30+LEAD)*rate); v=v[:len(mix)-o]; mix[o:o+len(v)]=v; print(c,stamp(a/30),sep='\t',file=tf)
        with wave.open(f'{WORK}/mix.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(mix.tobytes())
        subprocess.run(['nice','-n','10','ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{WORK}/list','-i',f'{WORK}/mix.wav','-map','0:v','-map','1:a','-map_metadata','-1','-c:v','copy',
          '-af','pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-2,apad','-t',f'{TOTAL/30:.3f}','-ar','48000','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT],check=True)
        print('film',stamp(TOTAL/30))
