# cut.py OUT.mp4 SEG...  draws the recorded C64 frames with the logged camera moves, lays the voice, encodes.
import sys,os,json,struct,zlib,subprocess,wave
from multiprocessing import Pool
import numpy as np
from PIL import Image
W=os.environ.get('W') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,W+'/scripts')
os.environ.setdefault('WORKD',W)
from vice import PAL
pal=np.array(PAL,np.uint8).reshape(16,3)
def load(n):
    d=open(f'{W}/rec/{n}.bin','rb').read(); i=0; fr=[]; last=None
    while i<len(d):
        l=struct.unpack('<I',d[i:i+4])[0]; i+=4
        if l: last=d[i:i+l]; i+=l
        fr.append(last)
    return fr
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def camat(ev,t):
    c=None
    for e in ev:
        if e[1]>t+1e-6: break
        if e[0]!='cam': continue
        n=np.array(e[2:5],float); T=e[5]
        u=1 if T<=0 else ease((t-e[1])/T)
        # start from where the camera stood when this move began
        s=n if c is None else c(e[1]); c=(lambda s,n,e,T:(lambda q: n if T<=0 else s+(n-s)*ease((q-e[1])/T)))(s,n,e,T)
    return c(t) if c is not None else np.array([162.,100,380])
def draw(a):
    z,(cx,cy,w)=a; h=w*.9365*9/16
    x0=min(max(cx+32-w/2,4),384-w); y0=min(max(cy+34-h/2,34),272-h) 
    im=np.frombuffer(zlib.decompress(z),np.uint8).reshape(272,384)&15
    im=im.copy(); im[:,:6]=im[:,6:7]; im[:,-6:]=im[:,-7:-6]; im[:34]=im[33]   # border colour to the edges
    im=np.pad(im,((0,0),(32,32)),'edge')   # more border, for slight zooming out
    if w>380.01: x0=224-w/2; y0=134-h/2
    else: x0+=32
    im=Image.fromarray(np.repeat(np.repeat(pal[im],5,0),5,1))
    return im.resize((1920,1080),Image.BOX if abs(w-380)<.01 else Image.BILINEAR,box=(x0*5,y0*5,(x0+w)*5,(y0+h)*5)).tobytes()
def adjust(jobs):
    ref=np.frombuffer(zlib.decompress(load('02')[150]),np.uint8).reshape(272,384)&15   # the menu tablet
    cache={}; frames=[]
    for z,c in jobs:
        if z not in cache: cache[z]=np.frombuffer(zlib.decompress(z),np.uint8).reshape(272,384)&15
        frames.append(cache[z])
    cams=[list(c) for z,c in jobs]
    for k,f in enumerate(frames):   # the tablet is always shown whole
        if (f[35:235,32:352]==ref[35:235,32:352]).mean()>.8: cams[k]=[162,100,380]
    a=0; runs=[]
    for k in range(1,len(frames)+1):   # stretches where little but the pointer moves get a slow zoom
        if k==len(frames) or (frames[k]!=frames[a]).sum()>700 or abs(cams[k][2]-cams[a][2])>8:
            if k-a>=100: runs.append((a,k))
            a=k
    for a,b in runs:
        A=min(.07,.012*(b-a)/30)
        for k in range(a,b):
            s=np.sin(np.pi*(k-a)/(b-a)); d=A*s
            cams[k][2]*=(1+d) if cams[k][2]>370 else (1-d)
    print('slow zooms',[(round(a/30,1),round(b/30,1)) for a,b in runs])
    return [(z,tuple(c)) for (z,_),c in zip(jobs,cams)]
if __name__=='__main__':
    out,segs=sys.argv[1],sys.argv[2:]; jobs=[]; says=[]; tl=[]
    for n in segs:
        j=json.load(open(f'{W}/rec/{n}.json')); fr=load(n); t0=len(jobs)/30; tl.append((n,t0))
        for e in j['ev']:
            if e[0]=='say': says.append((t0+e[1],e[2]))
        jobs+=[(z,tuple(camat(j['ev'],k/30))) for k,z in enumerate(fr)]
    jobs=adjust(jobs)
    tot=len(jobs)/30; print('length',tot); R=48000; au=np.zeros(int(tot*R)+1,np.float32)
    txt=dict((l.split('|')[0].strip(),l.split('|')[1].strip()) for l in open(W+'/script.txt'))
    with open(W+'/timeline.tsv','w') as f:
        for t,i in says: f.write(f'{t:.2f}\t{i}\t{txt[i]}\n')
    for t,i in says:
        r=subprocess.run(['ffmpeg','-v','error','-i',f'{W}/voice/{i}.wav','-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True).stdout
        a=np.frombuffer(r,np.float32); k=int(t*R); a=a[:len(au)-k]; au[k:k+len(a)]+=a
    au[:-1].tofile(W+'/voice.f32')
    raw=['-f','f32le','-ar',str(R),'-ac','1','-i',W+'/voice.f32']
    m=subprocess.run(['ffmpeg','-nostats','-hide_banner',*raw,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=float([l for l in m.splitlines() if 'I:' in l][-1].split()[1]); g=-16.2-I; print('loudness',I,'gain',g)
    p=subprocess.Popen(['nice','-n','10','ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-',*raw,
      '-af',f'volume={g}dB,alimiter=limit=0.72:level=false','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
      '-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-threads','4','-c:a','aac','-b:a','128k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    prev=None
    with Pool(4) as P:
        for b in P.imap(draw,jobs,8): p.stdin.write(b)
    p.stdin.close(); print('ffmpeg',p.wait()); print(tl)
