"""checkfilm.py FILM - length, streams, silences, loudness, whether every sentence is in its place, and flashes over the whole film"""
import json,subprocess,sys,wave,re
import numpy as np
f=sys.argv[1]; run=lambda *a: subprocess.run(a,capture_output=True).stdout
j=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',f)); print('length',j['format']['duration'],'kB',int(j['format']['size'])//1000,'tags',j['format'].get('tags'),[s.get('tags') for s in j['streams']])
for s in j['streams']: print(s['codec_name'],s.get('width'),s.get('height'),s.get('r_frame_rate'),s.get('pix_fmt'),s.get('sample_rate'),s.get('channels'),s['start_time'],s['duration'])
r=22050; a=np.frombuffer(run('ffmpeg','-loglevel','error','-i',f,'-vn','-ac','1','-ar',str(r),'-f','s16le','-'),np.int16).astype(np.float32); J=json.load(open('timeline.json')); V=J['voice']; off=[]; bad=0; m=int(.25*r)
for l,t in V:
    with wave.open(f'voice/{l}.wav') as w: d=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)
    k=int(t*r); seg=a[max(0,k-m):k+len(d)+m]; n=1<<int(np.ceil(np.log2(len(seg)+len(d)))); c=np.fft.irfft(np.fft.rfft(seg,n)*np.conj(np.fft.rfft(d,n)),n)[:2*m+1]; p=int(c.argmax()); q=seg[p:p+len(d)]; d=d[:len(q)]; g=float((q*d).sum()/np.sqrt((q*q).sum()*(d*d).sum())); o=(p-min(m,k))/r; off.append(o)
    if g<.9 or abs(o)>.04: bad+=1; print('  look at',l,'likeness %.2f off %.0f ms'%(g,o*1000))
print('sentences',len(V),'of',len(json.load(open('voice/list.json'))),'not right',bad,'off by %.0f to %.0f ms'%(min(off)*1000,max(off)*1000))
e=np.sqrt(np.convolve(a*a,np.ones(441)/441,'same')); w=np.flatnonzero(e>120); z=np.diff(w); i=z.argsort()[::-1][:12]; print('longest silences',[('%.1f at %d:%04.1f'%(z[k]/r,*divmod(w[k]/r,60))) for k in i])
print([q for q in subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.splitlines() if re.match(r'\s+(I|LRA|Peak):',q)][-3:])
for W_,H_ in ((64,36),(192,108)):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f,'-an','-vf',f'scale={W_}:{H_}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); hi=lo=None; dirn=np.zeros((H_,W_),int); turns=[]
    while len(b:=p.stdout.read(W_*H_*3))==W_*H_*3:
        x=np.frombuffer(b,np.uint8).reshape(H_,W_,3)/255.; x=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722])
        if hi is None: hi=x.copy(); lo=x.copy()
        up=(x-lo>=.1)&(dirn<=0)&(lo<.8); dn=(hi-x>=.1)&(dirn>=0)&(x<.8); t=up|dn; dirn[up]=1; dirn[dn]=-1; hi=np.where(t,x,np.maximum(hi,x)); lo=np.where(t,x,np.minimum(lo,x)); turns.append(t)
    T=np.array(turns); c=np.cumsum(np.concatenate([np.zeros((1,H_,W_),np.int32),T]),0); s=c[30:]-c[:-30]; print(f'{W_}x{H_}: frames',len(T),'most turns in one place in a second',int(s.max()),'(a flash is two)')
    for K in (4,7): A=(s>=K).mean(axis=(1,2)); k=int(A.argmax()); print('  %d turns or more within a second: most %.1f%% of the frame, at %d:%04.1f; seconds with any: %s'%(K,A[k]*100,*divmod(k/30,60),sorted({int(q/30) for q in np.flatnonzero(A>.002)})[:60]))
    full=T.mean(axis=(1,2)); print('  most of the frame that changes in one picture %.1f%%'%(full.max()*100))
