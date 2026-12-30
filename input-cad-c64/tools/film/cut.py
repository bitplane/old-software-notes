# cut.py OUT.mp4 [FROM TO] : make the film from rec/ and voice/ (1920x1080, 30 pictures a second); FROM TO in seconds for a test
import sys, os, math, json, zlib, subprocess, wave, array, bisect
from PIL import Image, ImageDraw, ImageFont
import script
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS=30; FW,FH=384,216
out=sys.argv[1]; F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ch=[]; w0=wave.open(W+'/voice/00.wav'); INTRO=w0.getnframes()/w0.getframerate()+.7; t0=INTRO
for name,_,lines in script.C:
    r=json.load(open(W+'/rec/%s.json'%name)); r['f']=open(W+'/rec/%s.pic'%name,'rb'); r['t0']=t0; r['len']=len(r['idx'])/r['hz']; r['pal']=[c for p in r['pal'] for c in p]
    ch.append(r); t0+=r['len']
TOTAL=t0; cams=[]; keys=[]; starts=[(0.25,'00')]
for r in ch:
    g=lambda f: r['t0']+f/r['hz']
    cams+=[(g(f),c) for f,c in r['cams']]; keys+=[(g(f),k) for f,k in r['keys']]; starts+=[(g(f),i) for i,f in r['starts']]
cams+=[(66.4,[128,150,256]),(69.6,[192,108,384])]; cams.sort(key=lambda c:c[0])   # look at the numbers while he presses them
def clamp(c):
    x,y,w=c; h=w*FH/FW; return (min(max(x,w/2),FW-w/2),min(max(y,h/2),FH-h/2),w)
def cam(t):
    p=(192,108,384); q=p; s=-9
    for a,c in cams:
        if a>t: break
        p=ease(p,q,(a-s)/.9); q=clamp(c); s=a
    return ease(p,q,(t-s)/.9)
def ease(p,q,u):
    u=min(max(u,0),1); u=u*u*(3-2*u); return tuple(a+(b-a)*u for a,b in zip(p,q))
NAMES=dict(RET='RETURN',STOP='STOP',SPACE='SPACE',HOME='HOME',PLUS='+',MINUS='-',DOT='.',COMMA=',')
ARR=dict(LEFT=(-1,0),RIGHT=(1,0),UP=(0,-1),DOWN=(0,1))
fonts={}
def font(n): return fonts.setdefault(n,ImageFont.truetype(F,n))
def cap(d,x,y,w,h,down,label=None,arrow=None,step=False):
    o=5 if down else 0; body=(104,90,78,255) if down else (74,62,52,255)
    d.rounded_rectangle((x,y+7,x+w,y+h+7),14,fill=(28,24,20,255)); d.rounded_rectangle((x,y+o,x+w,y+h+o),14,fill=body,outline=(140,126,112,255),width=2)
    cx,cy=x+w/2,y+h/2+o; ink=(240,236,226,255)
    if arrow:
        dx,dy=arrow; L=30 if not step else 36
        d.line((cx-dx*L,cy-dy*L,cx+dx*(L-8),cy+dy*(L-8)),fill=ink,width=8)
        d.polygon([(cx+dx*L,cy+dy*L),(cx+dx*(L-20)-dy*16,cy+dy*(L-20)-dx*16),(cx+dx*(L-20)+dy*16,cy+dy*(L-20)+dx*16)],fill=ink)
    else:
        n=54 if len(label)<=2 else 27; d.text((cx,cy),label,font=font(n),fill=ink,anchor='mm')
capcache={}
def keycap(k,down):
    if (k,down) in capcache: return capcache[k,down]
    im=Image.new('RGBA',(160,230)); d=ImageDraw.Draw(im); sh=k.startswith('SH') and len(k)==3
    if sh: cap(d,12,10,136,58,down,'SHIFT'); k=k[2]
    if k in ARR: cap(d,30,100,100,100,down,arrow=ARR[k])
    elif k=='STEP': cap(d,30,100,100,100,down,arrow=(-1,0),step=True)
    else:
        l=NAMES.get(k,k.upper()); w=100 if len(l)<=2 else 144; cap(d,80-w/2,100,w,100,down,l)
    capcache[k if not sh else 'SH'+k,down]=im; return im
kt=[k[0] for k in keys]
def overlay(im,t):
    j=bisect.bisect_right(kt,t)-1
    if j<0: return im
    a=t-kt[j]
    if a>1.15: return im
    nxt=kt[j+1]-kt[j] if j+1<len(kt) else 9
    c=keycap(keys[j][1],a<min(.13,nxt*.6)); 
    if a>.9: c=c.copy(); c.putalpha(c.getchannel('A').point(lambda v:int(v*(1.15-a)/.25)))
    im=im.copy(); im.paste(c,(1760,800),c); return im
cur=0; memo=(None,None)
def still(t):
    "the finished drawing, slowly closer and back, for the opening"
    r=ch[-1]; o,n=r['idx'][-1]; r['f'].seek(o); im=Image.frombytes('P',(FW,FH),zlib.decompress(r['f'].read(n))); im.putpalette(r['pal']); im=im.convert('RGB').resize((FW*5,FH*5),0)
    u=t/INTRO; u=u*u*(3-2*u); w=384-76*u; h=w*FH/FW; x,y=192,108-7*u
    return im.resize((1920,1080),Image.BILINEAR,box=(max(0,(x-w/2)*5),max(0,(y-h/2)*5),min(FW*5,(x+w/2)*5),min(FH*5,(y+h/2)*5)))
def sig(t):
    r=[c for c in ch if c['t0']<=t+1e-6][-1]; i=min(int((t-r['t0'])*r['hz']+.001),len(r['idx'])-1); return (r['t0'],r['idx'][i][0],tuple(round(v,1) for v in cam(t)))
drift={}
def set_drift():
    "where nothing would move for over 3.4 s, a slow move closer and back"
    N=int(TOTAL*FPS); a=None; q=None
    for n in range(int(INTRO*FPS)+1,N+1):
        k=sig(n/FPS) if n<N else None
        if k!=q:
            if q is not None and n-a>3.4*FPS:
                for j in range(a,n): drift[j]=1-.07*math.sin(math.pi*(j-a)/(n-a))
            a,q=n,k
    for t0,d in [(19.33,4.43),(45.23,4.73),(54.53,5.8),(64.2,5.67),(72.7,4.27),(115.33,5.0)]:   # only tiny things move here (ffmpeg freezedetect)
        for j in range(int(t0*FPS),int((t0+d)*FPS)): drift[j]=1-.08*(1-abs(2*(j/FPS-t0)/d-1))
def frame(t):
    global memo
    if t<INTRO: return still(t)
    r=[c for c in ch if c['t0']<=t+1e-6][-1]; i=min(int((t-r['t0'])*r['hz']+.001),len(r['idx'])-1); o,n=r['idx'][i]; c=cam(t); c=(c[0],c[1],c[2]*drift.get(int(round(t*FPS)),1)); key=(id(r),o,tuple(round(v,3) for v in c))
    if memo[0]!=key:
        r['f'].seek(o); im=Image.frombytes('P',(FW,FH),zlib.decompress(r['f'].read(n))); im.putpalette(r['pal']); im=im.convert('RGB')
        x,y,w=c; h=w*FH/FW
        if w==384: im=im.resize((1920,1080),0)
        else: im=im.resize((FW*5,FH*5),0).resize((1920,1080),Image.BILINEAR,box=(max(0,(x-w/2)*5),max(0,(y-h/2)*5),min(FW*5,(x+w/2)*5),min(FH*5,(y+h/2)*5)))
        memo=(key,im)
    return overlay(memo[1],t)
def sound(f):
    R=22050; a=array.array('h',bytes(2*int(TOTAL*R)))
    for t,i in starts:
        w=wave.open(W+'/voice/%s.wav'%i); assert w.getframerate()==R; b=array.array('h',w.readframes(w.getnframes())); p=int(t*R); a[p:p+len(b)]=b
    a=a[:int(TOTAL*R)]; w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(a.tobytes()); w.close()
if __name__=='__main__':
    set_drift()
    A,B=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (0,TOTAL)
    if out.endswith('.png'): frame(A).save(out); sys.exit()
    snd=W+'/rec/sound.wav'; sound(snd); N=int((B-A)*FPS)
    ln='pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-2:LRA=7'
    m=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',snd,'-af',ln+':print_format=json','-f','null','-'],stderr=subprocess.PIPE,text=True).stderr
    m=json.loads(m[m.rindex('{'):m.rindex('}')+1]); ln+=':measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true'%tuple(m[k] for k in('input_i','input_tp','input_lra','input_thresh','target_offset'))
    p=subprocess.Popen(['nice','-n','10','ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-ss',str(A),'-t',str(N/FPS),'-i',snd,
      '-af',ln+',aresample=48000,apad','-t',str(N/FPS),'-vf','fade=in:0:15,fade=out:%d:24'%(N-24),'-c:v','libx264','-preset','medium','-crf','17','-threads','4','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-map_metadata','-1','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for n in range(N): p.stdin.write(frame(A+n/FPS).tobytes())
    p.stdin.close(); p.wait(); print(out,N/FPS,'s')
    json.dump(starts,open(W+'/rec/starts.json','w'))
