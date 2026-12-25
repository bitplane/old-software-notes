"""check.py FILM - measures the finished film: length, streams, metadata, silences, flashing, and whether every line is there whole and in its place"""
import os,json,subprocess,sys,wave,array
sys.path.insert(0,os.path.expanduser('~/tmp/megacad-film/film')); import numpy as np, plan, stills
f=sys.argv[1]; run=lambda *a: subprocess.run(a,capture_output=True).stdout
j=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',f)); print('length',j['format']['duration'],'size',int(j['format']['size'])//1000,'kB'); print('tags',j['format'].get('tags'),[s.get('tags') for s in j['streams']])
for s in j['streams']: print(s['codec_name'],s.get('width'),s.get('height'),s.get('r_frame_rate'),s.get('pix_fmt'),s.get('sample_rate'),s.get('channels'),'start',s['start_time'],'dur',s['duration'])
r=22050; a=np.frombuffer(run('ffmpeg','-loglevel','error','-i',f,'-vn','-ac','1','-ar',str(r),'-f','s16le','-'),np.int16).astype(np.float32); T=len(a)/r
# every piece of every line: found where the timeline puts it, and as loud there as it should be
tl,voice,TT=stills.whole_film(); bad=0; off=[]; said={}
for l,x,y,t in sorted(voice,key=lambda v:v[3]):
    with wave.open(f'{plan.R}takes/{plan.TAKE[l]}.wav') as w: d=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)[int(x*r):int(y*r)]
    k=int(t*r); m=int(.25*r); seg=a[max(0,k-m):k+len(d)+m]; n=1<<int(np.ceil(np.log2(len(seg)+len(d)))); c=np.fft.irfft(np.fft.rfft(seg,n)*np.conj(np.fft.rfft(d,n)),n)[:2*m+1]; p=int(c.argmax()); q=seg[p:p+len(d)]; d=d[:len(q)]; g=float((q*d).sum()/np.sqrt((q*q).sum()*(d*d).sum())); o=(p-min(m,k))/r; off.append(o); said.setdefault(l,[]).append((x,y,g,round(o*1000,1)))
    if g<.9 or abs(o)>.034: bad+=1; print('  look at',l,x,y,'likeness %.2f, off by %.0f ms'%(g,o*1000))
want=[q.split('|')[1] for q in open(plan.R+'plan/script.txt') if q[0]!='#']; print('lines in the script',len(want),'found',len(said),'missing',[w for w in want if w not in said],'pieces not right',bad,'sound off by %.1f to %.1f ms'%(min(off)*1000,max(off)*1000))
for l in want:
    s=sorted(said[l]); assert abs(s[0][0])<.001 and abs(s[-1][1]-plan.dur(l))<.01 and all(abs(p[1]-q[0])<.001 for p,q in zip(s,s[1:])),('not whole',l)
print('every line is whole')
v=sorted((t,t+y-x,l) for l,x,y,t in voice); assert all(q[0]>=p[1]-.02 for p,q in zip(v,v[1:])),'lines on top of each other'
g=[(round(q[0]-p[1],1),p[2],q[2],round(p[1],1)) for p,q in zip(v,v[1:])]; print('longest gaps by the timeline',sorted(g,reverse=True)[:5],'after the last word %.1f'%(TT-v[-1][1]))
e=np.sqrt(np.convolve(a*a,np.ones(441)/441,'same')); q=e>120; w=np.flatnonzero(q); z=np.diff(w); i=z.argsort()[::-1][:5]; print('longest silences measured',[('%.1f s at %.1f'%(z[k]/r,w[k]/r)) for k in i])
# flashing: in each place on the screen (64x36), a flash is a change of brightness of a tenth or more and back again
W_,H_=64,36; p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f,'-an','-vf',f'scale={W_}:{H_}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); ref=None; dirn=np.zeros((H_,W_),int); turns=[]; mean=[]; n=0
while len(b:=p.stdout.read(W_*H_*3))==W_*H_*3:
    x=np.frombuffer(b,np.uint8).reshape(H_,W_,3)/255.; x=np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4)@np.array([.2126,.7152,.0722]); mean.append(x.mean())
    if ref is None: hi=x.copy(); lo=x.copy(); ref=x
    up=(x-lo>=.1)&(dirn<=0)&(lo<.8); dn=(hi-x>=.1)&(dirn>=0)&(x<.8); t=up|dn; dirn[up]=1; dirn[dn]=-1; hi=np.where(up|dn,x,np.maximum(hi,x)); lo=np.where(up|dn,x,np.minimum(lo,x)); turns.append(t); n+=1
turns=np.array(turns); c=np.cumsum(np.concatenate([np.zeros((1,H_,W_),int),turns]),0); s=c[30:]-c[:-30]; worst=s.max(axis=(1,2)); area=(s>=6).mean(axis=(1,2)); area4=(s>=4).mean(axis=(1,2)); full=turns.mean(axis=(1,2)); 
print('frames',n); k=area.argmax(); print('most of the screen that flashes 3 times or more within a second: %.1f%% at %.1f s; twice or more: %.1f%% at %.1f s'%(area[k]*100,k/30,area4.max()*100,area4.argmax()/30)); print('most brightness turns in one place in a second',int(worst.max()),'at %.1f s (a flash is two)'%(worst.argmax()/30))
big=np.flatnonzero(full>.25); print('moments when over a quarter of the screen changes a tenth or more:',len(big),[round(x/30,1) for x in big][:80]); b=[((big>=x)&(big<x+30)).sum() for x in big]; print('most of those within a second',max(b,default=0),'at',round(big[int(np.argmax(b))]/30,1) if len(big) else '-')
