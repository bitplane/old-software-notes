"""cut.py [OUT.mp4] - on EMU_HOST: puts the film together from rec/, voice/ and plan/script.txt. Writes plan/timeline.json
Each line is a row of blocks: (sentences, pieces of the recording, close-up). A block lasts as long as the longer of voice and picture."""
import array,json,os,subprocess,sys,wave
R=os.path.expanduser('~/tmp/cadre-film/'); SW,SH=1024,768; W,H,FPS=1920,1080,30; BACK=(20,20,26); INK=(222,222,228); GAP=.38; IN=.1; MOST=3.0; EASE=.4
# close-ups: left, top, width in the recording, always 16:9; F is the whole window, with bars left and right
CAM=dict(F=(-170.7,0,1365.3),NODE=(120,128,790),TITLE=(170,180,680),ELEM=(0,20,1024),S1=(10,345,520),S2=(495,345,520),FIX=(85,50,850),LOAD=(140,65,740),MASS=(66,40,880),BOX=(215,95,520),
 P=(0,44,1024),N=(0,44,640),TAB=(0,175,560),D=(200,220,740),FULL=(24,95,1000),Q=(-78,44,1180),ED=(0,175,1024),MENU=(0,0,1024))
# pieces: '=NAME' is a still, '' holds the last picture; sentences may be '' for a piece without words
B=dict(a1=[('012','S:z1','D')],a2=[('01','=turned','F')],a3=[('01','=blank','F')],
 b1=[('0','b1','F'),('1','b1.1','NODE'),('2','b1.2','NODE'),('3','b1.3','NODE')],b2=[('01','b2','NODE')],
 c1=[('0','c1','ELEM'),('1','c1.1','ELEM'),('2','c1.2','ELEM')],c2=[('01','c2','ELEM'),('2','c2.1','S1'),('3','c2.2','S1'),('4','c2.3','S2'),('5','c2.4','S2')],
 c3=[('0','c3','ELEM'),('1','c3.1','ELEM')],d1=[('01','d1','FIX')],e1=[('01','e1','LOAD')],e2=[('0','e1.1+e2','F'),('1','e2.1','F'),('2','e2.2','F'),('3','','TAB')],e3=[('012','e3','F')],
 f1=[('01','f1','F'),('2','f1.1','P')],f2=[('0','f2','F'),('1','f2.1','F'),('2','f2.2','MASS')],f2b=[('0','f2b','BOX'),('1','f2b.1','BOX')],f3=[('0','f3','F'),('1','f3.1','N')],f4=[('0123'[:3],'f4','N')],
 g1=[('0','g1','P'),('1','S:g1.1','P'),('2','g1.2','N'),('','S:g1.3','P')],h1=[('0','h1','F'),('1','h1.1','NODE')],h2=[('0','h2','F'),('1','h2.1','ED'),('2','h2.2','ED'),('3','h2.3','ED')],
 h3=[('01','h3','ELEM')],h3b=[('0','h3b','FIX')],h4=[('0','h4','F'),('1','h4.1','N'),('23','h4.2','N'),('4','h4.3+S:h4.4','Q')],
 i1=[('0','i1','F'),('1','i1.1+i1.15','NODE+ELEM'),('2','i1.2','FIX')],i2=[('0','i2','F'),('1','i2.1','N'),('2','i2.2','N'),('3','i2.3','Q')],i3=[('01','i3','Q')],
 j1=[('01','j1+S:j1.1','Q')],j2=[('01','j2','Q')],j3=[('01','j3','FULL')])
exec(open(R+'film/tune.py').read()) if os.path.exists(R+'film/tune.py') else None
SENT=json.load(open(R+'voice/sent.json')); rows=[l.rstrip('\n').split('|') for l in open(R+'plan/script.txt') if l[0]!='#' and l.strip()]; ids=[r[1] for r in rows]; EXTRA={r[1]:float(r[3]) for r in rows}
assert set(ids)==set(B)==set(SENT),set(ids)^set(B)
for l in ids: q=''.join(b[0] for b in B[l]); assert q==''.join(map(str,range(len(SENT[l])-1))),(l,q,len(SENT[l])-1)
SEC={}
for sc in ('arm','shake','brace1','brace2'):
    m=json.load(open(f'{R}rec/{sc}.json')); cur=None; out=False
    for (n_,a),(_,b) in zip(m,m[1:]):
        if n_=='(': out=True
        elif n_==')': out=False
        else: cur=n_; out=False
        if cur and not out and b-a>.03: SEC.setdefault(cur,[]).append((sc,a,b))
used={p.replace('S:','') for v in B.values() for _,q,_ in v for p in q.split('+') if p and p[0]!='='}; print('not used:',set(SEC)-used,'missing:',used-set(SEC))
STILL=dict(turned=('shake',SEC['f1.1'][0][2]-.1),blank=('arm',.3))
OFF=.0; T=0.; tl=[]; voice=[]; starts={}; cams=[]; last=None; fast=[]     # tl: (scene, from, to, starts, ends)
def still(p,d):
    global T,last
    tl.append((p[0],p[1],p[1],T,T+d)); T+=d; last=p
for l in ids:
    starts[l]=T; s=SENT[l]
    for k,(q,p,c) in enumerate(B[l]):
        b0=T; cc=c.split('+'); cams.append((T,cc[0])); end=(GAP+EXTRA[l] if k==len(B[l])-1 else IN); v=0
        if q: t=T+(.6 if l=='a1' else 0); i,j=int(q[0]),int(q[-1])+1; voice.append((l,s[i],s[j],t)); v=s[j]-s[i]+t-b0+end
        if p[:1]=='=': still(STILL[p[1:]],v)
        elif p:
            if 'S:' in p:          # clicks first, if any, then a stretch of swinging for as long as the words need
                *pre,sw=p.split('+'); z=[x for n in pre for x in SEC[n]]
                for sc,a,b in z: d=(b-a)/min(MOST,2); tl.append((sc,a,b,T,T+d)); T+=d
                sc,a,b=SEC[sw[2:]][0]; d=max(2.6,b0+v-T); tl.append(('S:'+sw[2:],0,d,T,T+d)); T+=d; last=(sc,a-.1); continue
            z=[x for n in p.split('+') for x in SEC[n]]; whole=sum(b-a for _,a,b in z)
            if 1:
                k1=min(2.2 if p in ('h4','i2') else MOST,max(1,whole/v if v else 1))     # turning a view clicks the same button many times: slower, or it flickers
                fast.append((round(whole/max(v,.01),2),p)); 
                first=SEC[p.split('+')[1]][0] if len(cc)>1 else None
                for sc,a,b in z:
                    if (sc,a,b)==first: cams.append((T,cc[1]))
                    d=(b-a)/k1; tl.append((sc,a,b,T,T+d)); T+=d; last=(sc,b-.05)
                if T<b0+v: still(last,b0+v-T)
        else: still(last,v)
still(last,2.0)
CARD=T; T+=3.5; json.dump(dict(tl=tl,voice=voice,card=CARD,length=T,starts=starts),open(R+'plan/timeline.json','w'))
q=[(round(b[3]-a[3]-a[2]+a[1],1),a[0],b[0]) for a,b in zip(voice,voice[1:])]; print('length %d:%04.1f'%divmod(T,60),'longest silences',sorted(q)[::-1][:8],'fastest',sorted(fast)[::-1][:10])
print('  '.join(l+' %d:%04.1f'%divmod(t,60) for l,t in starts.items()))
if len(sys.argv)<2: sys.exit()
from PIL import Image,ImageDraw,ImageFont
import numpy as np
r=22050; o=array.array('h',bytes(2*int(T*r)))
for l,x,y,t in voice:
    with wave.open(f'{R}voice/{l}.wav') as w: assert w.getframerate()==r; d=array.array('h',w.readframes(w.getnframes()))[int(x*r):int(y*r)]
    k=int(t*r); o[k:k+len(d)]=d
with wave.open(R+'voice/all.wav','w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes(o.tobytes())
STEP=2                             # film frames for each position of the swing
def swing(n):                      # the positions of a swinging stretch, in order. The program draws them faster than 30 a second, so a recording holds them mixed up
    from collections import Counter
    sc,a,b=SEC[n][0]; p=subprocess.run(['ffmpeg','-v','error','-ss',str(a+.4),'-to',str(b-.2),'-i',f'{R}rec/{sc}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; S=SW*SH*3
    line=lambda f: ((lambda x:(x[...,0]>120)&(x[...,1]>120))(np.frombuffer(f,np.uint8).reshape(SH,SW,3)[182:710])).tobytes()
    c=Counter(); rep={}
    for i in range(0,len(p),S): f=p[i:i+S]; q=line(f); c[q]+=1; rep.setdefault(q,f)
    tot=sum(c.values()); P=[rep[q] for q,k in c.items() if k>=.03*tot]
    def mid(f): x=np.frombuffer(f,np.uint8).reshape(SH,SW,3)[182:710]; y,x=np.nonzero((x[...,0]>120)&(x[...,1]>120)); return x.mean(),y.mean()
    M=np.array([mid(f) for f in P]); M=M-M.mean(0); ax=np.linalg.svd(M,full_matrices=False)[2][0]; o=np.argsort(M@ax); P=[P[i] for i in o]; before=next(frames_of(sc,[round((SEC[n][0][1]-1.2)*30)]))
    dif=lambda f: int((np.frombuffer(line(f),bool)!=np.frombuffer(line(before),bool)).sum())
    if dif(P[-1])<dif(P[0]): P.reverse()
    print('swing',n,len(P),'positions from',tot,'frames; places',[round(float(q),1) for q in np.sort(M@ax)],'share kept %.2f'%(sum(c[line(f)] for f in P)/tot)); return P+P[-2:0:-1]
def frames_of(sc,want):            # these frames of a recording, one after another
    if sc[:2]=='S:':
        P=swing(sc[2:])
        for w in want: yield P[w//STEP%len(P)]
        return
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{R}rec/{sc}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=1<<22); n=-1; f=None; S=SW*SH*3
    for w in want:
        while n<w:
            b=p.stdout.read(S)
            if len(b)<S: break
            n+=1; f=b
        yield f
    p.stdout.close(); p.kill(); p.wait()
def cam(t):                        # the close-up at this time: (new, old, how much of the new). Views dissolve into each other, since gliding makes thin lines flicker
    k=max(i for i,(s,_) in enumerate(cams) if s<=t+1e-6); a=cams[k][1]; b=cams[k-1][1] if k else a; u=min(1,(t-cams[k][0]+1/FPS)/EASE); return (a,b,round(u,3)) if a!=b and u<1 else (a,a,1)
def picture(f,c):
    if c[2]<1: return Image.blend(view(f,CAM[c[1]]),view(f,CAM[c[0]]),c[2]).tobytes()
    return view(f,CAM[c[0]]).tobytes()
def view(f,c):
    x,y,w=c; big=Image.new('RGB',(W,H),BACK); im=Image.frombytes('RGB',(SW,SH),f); z=W/w; h=w*9/16
    l,t,r_,b=max(0,x),max(0,y),min(SW,x+w),min(SH,y+h); X0,Y0,X1,Y1=[round(q) for q in((l-x)*z,(t-y)*z,(r_-x)*z,(b-y)*z)]
    big.paste(im.resize((X1-X0,Y1-Y0),Image.BICUBIC,box=(l,t,r_,b)),(X0,Y0)); return big
card=Image.new('RGB',(W,H),BACK); ImageDraw.Draw(card).text((W/2,H/2),'CADRE 1.02, Windows 3.1, 1996',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',50),fill=INK,anchor='mm')
N=round(T*FPS); plan=[]; j=0
for n in range(round(CARD*FPS)):
    t=n/FPS
    while j+1<len(tl) and tl[j+1][3]<=t+1e-6: j+=1
    sc,a,b,s,e=tl[j]; u=a+(b-a)*min(1,(t-s)/(e-s)) if e>s else a; plan.append((sc,round((u+OFF)*FPS)))
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',R+'voice/all.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-threads','8','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-bsf:v','filter_units=remove_types=6','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-shortest','-movflags','+faststart','-map_metadata','-1','-fflags','+bitexact','-flags:v','+bitexact','-flags:a','+bitexact',sys.argv[1]],stdin=subprocess.PIPE)
groups=[]                          # a new pass over a recording whenever the scene changes or time goes back
for x in plan:
    if groups and groups[-1][0]==x[0] and x[1]>=groups[-1][1][-1]: groups[-1][1].append(x[1])
    else: groups.append((x[0],[x[1]]))
lastk=None; raw=None; i=0
for sc,w in groups:
    for f in frames_of(sc,w):
        c=cam(i/FPS)
        if lastk is None or f is not lastk[0] or c!=lastk[1]: raw=picture(f,c); lastk=(f,c)
        enc.stdin.write(raw); i+=1
for n in range(N-i): enc.stdin.write(card.tobytes())
enc.stdin.close(); print('encoder',enc.wait())
