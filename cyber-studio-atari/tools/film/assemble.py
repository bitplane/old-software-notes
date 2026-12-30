#!/usr/bin/env python3
"""assemble.py WORK OUT.mp4 - cuts run/take.avi (Hatari, 60.04 frames a second) to the narration: long waits
shortened, zooms on what is being talked about, voice laid over, 1920x1080 at 30 a second.
Run voice lines first (assemble.py does it for any voice/ID.wav that is missing or older than its text)."""
import sys,os,io,struct,json,wave,subprocess,array,hashlib,math
from PIL import Image
W=sys.argv[1]; OUT=sys.argv[2]; T=os.path.dirname(os.path.abspath(__file__))
SPEAK='~/oldcad-data/shared/voice/speak'
exec(open(T+'/lines.py').read()); TEXT={i:t for i,f,t in LINES}
# id: first and last AVI frame of each line's take (from the run/times_*.json logs of this recording)
SEG={'b':(2036,2545),'c':(2545,3204),'d':(3204,3975),'e':(3975,4608),'f':(4608,5588),'g':(5595,6406),'h':(6406,7361),
 'i':(7361,8538),'j':(8538,9038),'k':(9039,9683),'l':(9683,10308),'m':(10308,11554),'n':(11554,13261),'o':(15146,17431),
 'p':(17432,18818),'q':(18854,19724),'r':(19763,20259),'s':(20691,21288),'t':(21288,22099),'u':(22107,22647),
 'x':(27908,28720)}
ORDER='abcdefghijklmnopqrstuxvwyz'; CAM=(-9,28,658)
FULL=(-35.56,0,711.12); TAPE=(160,22,500)
# zooms start at the panel's right edge (x 208), so that no lettering is cut through
TAPE=(208,22,480)
ZOOM={'m':[(0,(208,20,448))],'s':[(0,FULL),(.3,TAPE)],'t':[(0,TAPE)],'u':[(0,TAPE)]}
os.makedirs(W+'/voice',exist_ok=True); VOICE={}
for i in ORDER:
    p=f'{W}/voice/{i}.wav'; h=p+'.txt'
    if not os.path.exists(h) or open(h).read()!=TEXT[i]:
        subprocess.run(['nice',SPEAK,p,TEXT[i]],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60); open(h,'w').write(TEXT[i])
    with wave.open(p) as w: VOICE[i]=(w.getframerate(),w.readframes(w.getnframes()))
# take.avi holds lines b-x; finale.avi (finale.py) holds v, w and y, numbered on after it
data=b''; IDX=[]; BASE=[]
for name in ('take','finale'):
    part=open(W+f'/run/{name}.avi','rb').read(); o=part.find(b'movi')+4; BASE.append(len(IDX))
    while o+8<=len(part):
        k=part[o:o+4]; n=struct.unpack('<I',part[o+4:o+8])[0]
        if k not in (b'00dc',b'00db',b'01wb') or n==0: break
        if k!=b'01wb': IDX.append((len(data)+o+8,n))
        o+=8+n
    data+=part
for i,(f0,f1) in json.load(open(W+'/run/times_finale.json')).items(): SEG[i]=(BASE[1]+f0,BASE[1]+f1)
STILL=SEG['y'][1]-30          # the finished Super View
def png(f): a,n=IDX[min(f,len(IDX)-1)]; return data[a:a+n]
def timeline(i):
    f0,f1=SEG[i]; src=[]; k=0
    while f0+k*60.04/30<f1: src.append(round(f0+k*60.04/30)); k+=1
    runs=[]; last=None
    for f in src:
        h=hashlib.md5(png(f)).digest()
        if h==last: runs[-1].append(f)
        else: runs.append([f]); last=h
    need=int((len(VOICE[i][1])/2/VOICE[i][0]+.8)*30)
    for cap in (21,30,45,66):
        out=[f for r in runs for f in r[:cap]]
        if len(out)>=need: break
    out+= [out[-1]]*(need-len(out))
    return out
plan=[]; prev=FULL
for i in ORDER:
    if i in 'az':
        n=int((len(VOICE[i][1])/2/VOICE[i][0]+1.2)*30)
        def ease(k): return k/n if i=='a' else 1-k/n
        seg=[(STILL,tuple(p+(q-p)*ease(k) for p,q in zip(FULL,CAM))) for k in range(n)]
        prev=FULL
    else:
        fr=timeline(i); n=len(fr); z=ZOOM.get(i,[(0,FULL)]); seg=[]; cur=prev; start=None; want=None
        for k,f in enumerate(fr):
            r=[rc for at,rc in z if k>=at*n][-1]
            if r!=want: want=r; start=k; frm=cur
            u=min(1,(k-start+1)/18); u=u*u*(3-2*u)
            cur=tuple(a+(b-a)*u for a,b in zip(frm,want)); seg.append((f,cur))
        prev=cur
    if i=='y': seg+=[seg[-1]]*45
    # a hold of more than 3.5 s gets a gentle push in and back, so that nothing stands dead still
    key=[(hashlib.md5(png(f)).digest(),r) for f,r in seg]; k=0
    while k<len(seg):
        e=k
        while e<len(seg) and key[e]==key[k]: e+=1
        if e-k>105:
            print('hold',i,round((e-k)/30,1),'s',flush=True)
            for j in range(k,e):
                f,(x,y_,w)=seg[j]; z=.08*math.sin(math.pi*(j-k)/(e-k))
                seg[j]=(f,(x+w*z/2,y_+w*.5625*z/2,w*(1-z)))
        k=e
    plan.append((i,seg))
def picture(f,rect):
    x,y,w=rect; h=w*9/16
    im=Image.open(io.BytesIO(png(f))).convert('RGB')
    pad=100; c=Image.new('RGB',(640+2*pad,400+2*pad)); c.paste(im,(pad,pad))
    ix,iy=int(x+pad),int(y+pad); iw,ih=int(w)+2,int(h)+2
    s=1920/w; up=max(2,int(s)+1)
    big=c.crop((ix,iy,ix+iw,iy+ih)).resize((iw*up,ih*up),Image.NEAREST)
    bx,by=(x+pad-ix)*up,(y+pad-iy)*up
    return big.resize((1920,1080),Image.BOX,box=(bx,by,bx+w*up,by+h*up)).tobytes()
# sound
rate=VOICE['a'][0]; total=sum(len(s) for i,s in plan)/30
snd=array.array('h',bytes(2*int(total*rate+rate))); t=0; CUES=[]
for i,s in plan:
    a=array.array('h'); a.frombytes(VOICE[i][1]); at=int((t+.3)*rate); snd[at:at+len(a)]=a; CUES.append((i,round(t,2),round(len(s)/30,2))); t+=len(s)/30
del snd[int(total*rate):]
with wave.open(W+'/run/voice.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(snd.tobytes())
json.dump(CUES,open(W+'/run/cues.json','w'))
ff=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-',
 '-i',W+'/run/voice.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-c:v','libx264','-threads','4','-preset','medium','-crf','18',
 '-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ac','2','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
key=None
for i,s in plan:
    for f,r in s:
        k=(hashlib.md5(png(f)).digest(),r)
        if k!=key: key=k; buf=picture(f,r)
        ff.stdin.write(buf)
ff.stdin.close()
if ff.wait(): sys.exit('ffmpeg failed')
still=best=0; last=None; at=0
for k,(i,f,r) in enumerate((i,f,r) for i,s in plan for f,r in s):
    h=(hashlib.md5(png(f)).digest(),r); still=still+1 if h==last else 1; last=h
    if still>best: best,at=still,k
print('seconds',round(total,1),'longest identical run',round(best/30,1),'s ending at',round(at/30,1))
