"""render.py TAKE.pkl OUT.mp4 : camera moves, voice, loudness. Runs in the box, four workers."""
import sys,os,pickle,zlib,wave,subprocess
import numpy as np
from multiprocessing import Pool
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d=pickle.load(open(sys.argv[1],'rb')); pal=np.array(d['pal'],np.float32); seq=d['seq']; OW,OH=1920,1080
def cams():
    out=[]; cur=(160.,100.,1.); ev=sorted(d['cams'],key=lambda e:e[0]); k=0; a=cur; b=cur; t0=0; n=0
    for i in range(len(seq)):
        while k<len(ev) and ev[k][0]<=i: a=cur; b=ev[k][1:4]; t0=ev[k][0]; n=ev[k][4]*30; k+=1
        u=1 if n<=0 else min(1,(i-t0)/n); u=u*u*(3-2*u)
        z=a[2]*(b[2]/a[2])**u; cur=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,z); out.append(tuple(round(v,4) for v in cur))
    return out
def axis(n,src,lo,size):
    s=n/size; u=lo+(np.arange(n)+.5)/s-.5; i=np.floor(u); w=np.clip((u-i-.5)*s+.5,0,1).astype(np.float32)
    return np.clip(i,0,src-1).astype(int),np.clip(i+1,0,src-1).astype(int),w
def draw(a):
    p,(x,y,z)=a; im=np.frombuffer(zlib.decompress(d['pics'][p]),np.uint8).reshape(225,384)
    full=np.empty((225,480),np.uint8); full[:]=im[:,:1]; full[:,48:432]=im
    w,h=480/z,225/z; lx=min(max(80+x-w/2,0),480-w); ly=min(max(12+y-h/2,0),225-h)
    y0,y1,wy=axis(OH,225,ly,h); x0,x1,wx=axis(OW,480,lx,w); r=pal[full]
    r=r[y0]*(1-wy)[:,None,None]+r[y1]*wy[:,None,None]; r=r[:,x0]*(1-wx)[None,:,None]+r[:,x1]*wx[None,:,None]
    return (r+.5).astype(np.uint8).tobytes()
if __name__=='__main__':
    jobs=list(zip(seq,cams())); uniq=[]; rep=[]
    for j in jobs:
        if uniq and uniq[-1]==j: rep[-1]+=1
        else: uniq.append(j); rep.append(1)
    rate=22050; mix=np.zeros(int(len(seq)/30*rate)+rate,np.float32)
    for f,i in d['lines']:
        with wave.open(W+'/voice/%s.wav'%i) as w: a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32); assert w.getframerate()==rate
        o=int(f/30*rate); mix[o:o+len(a)]+=a[:len(mix)-o]
    mix=mix[:int(len(seq)/30*rate)]; t=sys.argv[2]+'.wav'
    with wave.open(t,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(np.clip(mix,-32767,32767).astype(np.int16).tobytes())
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-i',t,
      '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
      '-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-af','loudnorm=I=-15.6:TP=-2.5:LRA=11,aresample=48000','-ac','2','-c:a','aac','-b:a','160k',
      '-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for n,b in zip(rep,p.imap(draw,uniq,chunksize=8)):
            for _ in range(n): ff.stdin.write(b)
    ff.stdin.close(); print(len(seq)/30,'s',len(uniq),'unique; ffmpeg',ff.wait())
