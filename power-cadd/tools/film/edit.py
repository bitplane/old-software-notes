#!/usr/bin/env python3
# Outside the box: take/take.json + voice/*.wav -> film/power-cadd.mp4 (1920x1080, 30/s).
# Holds are spread over each cue's pauses so the drawing keeps pace with the words; zooms follow the cue views.
import json, os, wave, array, subprocess, sys, functools, math
from PIL import Image, ImageDraw
from lines import LINES
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=30; TK=sys.argv[1] if len(sys.argv)>1 else 'take'
os.makedirs(W+'/film',exist_ok=True)
take=json.load(open(W+'/'+TK+'/take.json')); dur=json.load(open(W+'/voice/dur.json'))
frames,cues=take['frames'],{c['id']:c for c in take['cues']}
order=[c['id'] for c in take['cues']]
FULL=[0,0,640,480]
def win16(r):                     # any rectangle of the 640x480 screen as a 16:9 window (centre x, centre y, height)
    x,y,w,h=r; return (x+w/2, y+h/2, max(h, w*9/16))
out=[]; audio=[]; marks={}        # out: [img, px, py, click, window, pointer?]
def say(k,at): audio.append((at,k)); marks[k]=at
# opening: the finished wheel, as read back from disk at the end of the take
last=frames[-1][0]
for k,a,b in (('intro',FULL,FULL),('why',FULL,[-58,56,640,360]),('torch',[-58,56,640,360],FULL)):
    n=int((dur[k]+.6)*F); say(k,len(out)+9)
    A,B=win16(a),win16(b)
    for i in range(n):
        s=i/(n-1); out.append([last,0,0,0,tuple(A[j]+(B[j]-A[j])*s for j in range(3)),False])
CUT=len(out)
cur=win16(FULL)
for n_,k in enumerate(order):
    c=cues[k]; a=c['start']; b=cues[order[n_+1]]['start'] if n_+1<len(order) else len(frames)
    need=int((dur[k]+.75)*F); extra=max(0,need-(b-a))
    beats=sorted(set(x for x in c['beats'] if a<x<b))+[b]
    weights=[1]*len(beats); weights[-1]=1.6
    add={}; done=0; acc=0
    for x_,w_ in zip(beats,weights):
        acc+=w_; t=round(extra*acc/sum(weights)); add[x_]=t-done; done=t
    views=c['views']; say(k,len(out)+9)
    for i in range(a,b):
        v=[r for at,r in views if at<=i] or [views[0][1]]
        img,px,py,click=frames[i]
        out.append([img,px,py,click,win16(v[-1]),True])
        for _ in range(add.get(i+1,0)): out.append([img,px,py,0,win16(v[-1]),True])
END=len(out)
for _ in range(45): out.append(out[-1][:3]+[0]+out[-1][4:])
# smooth the zoom: each change of window takes 0.8 s
start=tgt=out[CUT][4]; pos=start; t=1.0
for i in range(CUT,len(out)):
    if out[i][4]!=tgt: start=pos; tgt=out[i][4]; t=0.0
    t=min(1.0,t+1/(F*.8)); s=t*t*(3-2*t)
    pos=tuple(start[j]+(tgt[j]-start[j])*s for j in range(3)); out[i][4]=pos
total=len(out); print('frames',total,'seconds',round(total/F,1))
for k,_ in LINES: print(k, round(marks[k]/F,1), end='; ')
print()
# sound
rate=None; buf=None
for at,k in audio:
    with wave.open(f'{W}/voice/{k}.wav') as w:
        assert w.getnchannels()==1 and w.getsampwidth()==2
        if rate is None: rate=w.getframerate(); buf=array.array('h',bytes(2*int(total*rate/F)))
        d=array.array('h',w.readframes(w.getnframes()))
    o=int(at*rate/F); assert o+len(d)<=len(buf), k
    buf[o:o+len(d)]=d
for (a0,k0),(a1,k1) in zip(audio,audio[1:]): assert a0/F+dur[k0]<=a1/F+.01,(k0,k1)
with wave.open(W+'/film/voice.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(buf.tobytes())
json.dump(marks,open(W+'/film/marks.json','w'))
first=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',W+'/film/voice.wav','-af','loudnorm=I=-16.5:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,check=True).stderr
m=json.loads('{'+first.rsplit('{',1)[1].split('}')[0]+'}')
af=(f"loudnorm=I=-16.5:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
    f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000")
# picture
@functools.lru_cache(maxsize=4)
def big(i):
    c=Image.new('RGB',(854,480)); c.paste(Image.open(f'{W}/{TK}/frames/{i}.png').convert('RGB'),(107,0))
    return c.resize((854*5,480*5),Image.NEAREST)
@functools.lru_cache(maxsize=12)
def base(i,cx,cy,h):
    w=h*16/9; box=[(cx+107-w/2)*5,(cy-h/2)*5,(cx+107+w/2)*5,(cy+h/2)*5]
    dx=min(0,box[0])+max(0,box[2]-4270); dy=min(0,box[1])+max(0,box[3]-2400)
    box=[box[0]-dx,box[1]-dy,box[2]-dx,box[3]-dy]
    return big(i).resize((1920,1080),Image.BOX,box=box), (box[0]/5-107, box[1]/5, 1080/((box[3]-box[1])/5))
ARROW=[(0,0),(0,44),(11,34),(18,50),(27,46),(20,31),(33,31)]
enc=subprocess.Popen(['nice','-n','10','ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-',
    '-i',W+'/film/voice.wav','-af',af,'-c:v','libx264','-preset','medium','-crf','18','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ac','2',
    '-shortest','-movflags','+faststart',W+'/film/power-cadd.mp4'],stdin=subprocess.PIPE)
clicks=[]
for i,(img,px,py,click,(cx,cy,h),ptr) in enumerate(out):
    im,(ox,oy,s)=base(img,round(cx,1),round(cy,1),round(h,1))
    if click: clicks.append((i,px,py))
    clicks=[c for c in clicks if i-c[0]<11]
    if ptr:
        im=im.copy(); d=ImageDraw.Draw(im)
        for at,qx,qy in clicks:
            r=12+4*(i-at); X,Y=(qx-ox)*s,(qy-oy)*s
            d.ellipse([X-r,Y-r,X+r,Y+r],outline=(255,200,40),width=max(2,7-(i-at)//2))
        X,Y=(px-ox)*s,(py-oy)*s
        d.polygon([(X+a,Y+b) for a,b in ARROW],fill=(255,255,255),outline=(0,0,0),width=3)
    enc.stdin.write(im.tobytes())
enc.stdin.close(); assert enc.wait()==0
print('done')
