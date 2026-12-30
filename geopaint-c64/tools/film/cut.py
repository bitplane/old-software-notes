# cut.py OUT.mp4 : opens on the finished drawing, then the recorded frames with the logged camera moves and the voice.
import sys,os,json,struct,zlib,subprocess,wave
from multiprocessing import Pool
import numpy as np
from PIL import Image
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,W+'/scripts')
from vice import PAL
pal=np.array(PAL,np.uint8).reshape(16,3)
EXTRA=[('x01', '03b', 6.8), ('x02', '04b', 9.6), ('x03', '04b', 19.5), ('x04', '05a', 7.9), ('x05', '06a', 8.5), ('x06', '06c', 7.9), ('x07', '06c', 15.7), ('x08', '07b', 8.1), ('x09', '07c', 6.2), ('x10', '08a', 8.5), ('x11', '08b', 6.9), ('x18', '08b', 11.4), ('x12', '09a', 7.5), ('x13', '09a', 15.0), ('x14', '09c', 6.6), ('x15', '09d', 5.1), ('x16', '10a', 7.4), ('x17', '10a', 15.4)]   # (line, after which line, seconds after its start): remarks over the longer bits of work
def dur(i): w=wave.open(f'{W}/voice/{i}.wav'); return w.getnframes()/w.getframerate()
def load():
    d=open(f'{W}/rec/film.bin','rb').read(); i=0; fr=[]; last=None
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
        s=n if c is None else c(e[1]); c=(lambda s,n,e,T:(lambda q: n if T<=0 else s+(n-s)*ease((q-e[1])/T)))(s,n,e,T)
    return c(t) if c is not None else np.array([160.,100,380])
def draw(a):
    z,(cx,cy,w)=a; h=w*.9365*9/16
    x0=min(max(cx+32-w/2,32),352-w) if w<=320 else min(max(cx+32-w/2,4),384-w); y0=min(max(cy+35-h/2,35),max(35,235-h))
    im=np.frombuffer(zlib.decompress(z),np.uint8).reshape(272,384)&15
    im=np.pad(im,((0,0),(32,32)),'edge')
    if w>378: x0=224-w/2; y0=135-h/2
    else: x0+=32
    im=Image.fromarray(np.repeat(np.repeat(pal[im],5,0),5,1))
    return im.resize((1920,1080),Image.BILINEAR,box=(x0*5,y0*5,(x0+w)*5,(y0+h)*5)).tobytes()
def adjust(jobs):   # stretches where little but the pointer moves get a slow zoom
    cache={}; frames=[]
    for z,c in jobs:
        if z not in cache: cache[z]=np.frombuffer(zlib.decompress(z),np.uint8).reshape(272,384)&15
        frames.append(cache[z])
    cams=[list(c) for z,c in jobs]; a=0
    for k in range(1,len(frames)+1):
        if k==len(frames) or (frames[k]!=frames[a]).sum()>500 or abs(cams[k][2]-cams[a][2])>6:
            if k-a>=75:
                A=min(.07,.016*(k-a)/30)
                for j in range(a,k):
                    d=A*np.sin(np.pi*(j-a)/(k-a)); cams[j][2]*=(1+d) if cams[j][2]<300 else (1-d)
            a=k
    return [(z,tuple(c)) for (z,_),c in zip(jobs,cams)]
if __name__=='__main__':
    out=sys.argv[1]; j=json.load(open(f'{W}/rec/film.json')); fr=load()
    pre=[(0.4,'00a'),(0.4+dur('00a')+.5,'00b')]; T=pre[1][0]+dur('00b')+.6; n=int(T*30)
    last=fr[-1]; jobs=[]
    pev=[['cam',0,180,87,268,0],['cam',.1,180,87,282,pre[1][0]-.3],['cam',pre[1][0],160,100,380,4.0]]
    jobs=[(last,tuple(camat(pev,k/30))) for k in range(n)]
    t0=n/30; says=pre+[(t0+e[1],e[2]) for e in j['ev'] if e[0]=='say']
    jobs+=[(z,tuple(camat(j['ev'],k/30))) for k,z in enumerate(fr)]
    at={i:t for t,i in says}; says=sorted([(t+{'03c':-.5,'04d':-.3}.get(i,0),i) for t,i in says]+[(at[a]+o,i) for i,a,o in EXTRA])
    jobs=adjust(jobs); tot=len(jobs)/30; print('length',tot)
    R=48000; au=np.zeros(int(tot*R)+1,np.float32)
    txt=dict(l.rstrip('\n').split('|',1) for l in open(W+'/script.txt'))
    with open(W+'/timeline.tsv','w') as f:
        for t,i in says: f.write(f'{t:.2f}\t{i}\t{txt[i]}\n')
    for t,i in says:
        r=subprocess.run(['ffmpeg','-v','error','-i',f'{W}/voice/{i}.wav','-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True).stdout
        a=np.frombuffer(r,np.float32); k=int(t*R); a=a[:len(au)-k]; au[k:k+len(a)]+=a
    au[:-1].tofile(W+'/voice.f32')
    raw=['-f','f32le','-ar',str(R),'-ac','1','-i',W+'/voice.f32']
    m=subprocess.run(['ffmpeg','-nostats','-hide_banner',*raw,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=float([l for l in m.splitlines() if 'I:' in l][-1].split()[1]); g=-16.2-I; print('loudness',I,'gain',g)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-',*raw,
      '-af',f'volume={g}dB,alimiter=limit=0.72:level=false','-ar','48000','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
      '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-threads','4','-c:a','aac','-b:a','128k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(draw,jobs,8): p.stdin.write(b)
    p.stdin.close(); print('ffmpeg',p.wait())
