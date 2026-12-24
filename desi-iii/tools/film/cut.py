"""cut.py [OUT.mp4] - runs on EMU_HOST: puts the film together from rec/, voice/ and plan/script.txt. Writes plan/timeline.json
Each line is a row of blocks. A block says some sentences while one piece of the recording plays, and lasts as long as the longer of the two."""
import array,json,os,subprocess,sys,wave,re
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/desi-film/'); W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); OFF=.03; GAP=.4; IN=.1; MOST=2.5; IDLE=.4
exec(open(R+'blocks.py').read())      # B: the blocks of each line, FAST: other limits for the speed
SENT=json.load(open(R+'voice/sent.json')); ids=[l.split('|')[1] for l in open(R+'plan/script.txt').read().split('\n') if l and l[0]!='#']; assert set(ids)==set(B)==set(SENT),(set(ids)^set(B),set(ids)^set(SENT))
SEC={}; ORDER=[]
for sc in ('s1','s2','s3','s4'):
    m=json.load(open(f'{R}rec/{sc}.json')); mv=np.load(f'{R}rec/{sc}.npy'); cur=None
    for (n,a),(_,b) in zip(m,m[1:]):
        if n=='(': continue
        if n!=')': cur=n; assert n not in SEC,n; SEC[cur]=(sc,[]); ORDER.append(n)
        i,j=round((a+OFF)*FPS),round((b+OFF)*FPS); x=i      # a stretch in which nothing moves is cut down to IDLE
        while x<j:
            y=x
            while y<j and mv[min(y,len(mv)-1)]>0: y+=1
            z=y
            while z<j and mv[min(z,len(mv)-1)]==0: z+=1
            e=min(z,y+int(IDLE*FPS)); SEC[cur][1].append((x/FPS,e/FPS)); x=z
used=[]
T=0.; tl=[]; voice=[]; starts={}; last=None; info=[]      # tl: (scene, from, to, starts, ends)
def still(p,d):
    global T,last
    tl.append((p[0],p[1],p[1],T,T+d)); T+=d; last=p
def expand(p):
    o=[]
    for q in p.split('+'):
        if '~' in q: a,b=q.split('~'); o+=ORDER[ORDER.index(a):ORDER.index(b)+1]
        else: o.append(q)
    return o
for l in ids:
    starts[l]=T; s=SENT[l]
    for k,(q,p) in enumerate(B[l]):
        b0=T; t=T+(.6 if l=='a1' else 0); v=0
        if q: i,j=int(q[0]),int(q[-1])+1; v=s[j]-s[i]; voice.append((l,s[i],s[j],t)); v+=t-b0+(GAP if k==len(B[l])-1 else IN)
        if l=='k3': v+=3.0                      # the last picture stays for a while
        if p[:4]=='hold': still(last,float(p[4:]))
        elif p[:1]=='=': still((p[1:],0),v)
        elif p:
            ns=expand(p); used+=ns; whole=sum(b-a for n in ns for a,b in SEC[n][1]); k1=max(1,min(FAST.get(l+'.'+str(k),FAST.get(l,MOST)),whole/v if v else MOST))
            for n in ns:
                sc,z=SEC[n]
                for a,b in z: d=(b-a)/k1; tl.append((sc,a,b,T,T+d)); T+=d; last=(sc,b-1/FPS)
            info.append((l,k,p,round(whole,1),round(v,1),round(k1,2),round(max(0,T-b0-v),1),round(max(0,b0+v-T),1)))
            if T<b0+v: still(last,b0+v-T)
        else: still(last,v)
print('not used',[n for n in ORDER if n not in used and n!='end'],'twice',[n for n in set(used) if used.count(n)>1])
for i in info: print('%-5s %d %-22s move %5.1f voice %4.1f speed %4.2f longer %4.1f still %4.1f'%i)
CARD=T; T+=3; json.dump(dict(tl=tl,voice=voice,card=CARD,length=T,starts=starts),open(R+'plan/timeline.json','w'))
q=[(round(b[3]-a[3]-a[2]+a[1],1),a[0],b[0]) for a,b in zip(voice,voice[1:])]; print('length %d:%04.1f'%divmod(T,60),'longest silences',sorted(q)[::-1][:8])
print('  '.join(l+' %d:%04.1f'%divmod(t,60) for l,t in starts.items()))
if len(sys.argv)<2: sys.exit()
r=22050; o=array.array('h',bytes(2*int(T*r)))
for l,x,y,t in voice:
    with wave.open(f'{R}voice/{l}.wav') as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))[int(x*r):int(y*r)]
    k=int(t*r); o[k:k+len(d)]=d
with wave.open(R+'voice/all.wav','w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(o.tobytes())
def frames_of(sc,want):            # these frames of a recording, one after another
    if sc in PICS:
        f=Image.open(PICS[sc][0]).convert('RGB')
        for w in want: yield f
        return
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{R}rec/{sc}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=1<<22); n=-1; f=None
    for w in want:
        while n<w:
            b=p.stdout.read(1024*768*3)
            if len(b)<1024*768*3: break
            n+=1; f=b
        yield f
    p.stdout.close(); p.kill(); p.wait()
def picture(f,box=None):
    im=f if isinstance(f,Image.Image) else Image.frombytes('RGB',(1024,768),f)
    if box: im=im.crop(box); o=Image.new('RGB',(W,H),(0,0,0))
    else: im=im.crop((0,24,1024,768)); o=Image.new('RGB',(W,H),BACK)      # without the title bar
    w=round(im.width*H/im.height); o.paste(im.resize((w,H),Image.LANCZOS),((W-w)//2,0)); return o.tobytes()
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'DESI-III 6.03, DOS, 2011',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
N=round(T*FPS); plan=[]; j=0
for n in range(round(CARD*FPS)):
    t=n/FPS
    while j+1<len(tl) and tl[j+1][3]<=t+1e-6: j+=1
    sc,a,b,s,e=tl[j]; u=a+(b-a)*min(1,(t-s)/(e-s)) if e>s else a; plan.append((sc,round(u*FPS)))
enc=subprocess.Popen(['nice','ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'voice/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','12','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
groups=[]                          # a new pass over a recording whenever the scene changes or time goes back
for x in plan:
    if groups and groups[-1][0]==x[0] and x[1]>=groups[-1][1][-1]: groups[-1][1].append(x[1])
    else: groups.append((x[0],[x[1]]))
print('passes',[(g[0],len(g[1])) for g in groups],flush=True); lastf=None; raw=None; i=0
for sc,w in groups:
    for f in frames_of(sc,w):
        if f is not lastf and f!=lastf or i==0: raw=picture(f,PICS[sc][1] if sc in PICS else None); lastf=f
        enc.stdin.write(raw); i+=1
    lastf=None
for n in range(N-i): enc.stdin.write(card.tobytes())
enc.stdin.close(); print('encoder',enc.wait())
