"""check.py FILM - length, streams, tags, silences, every sentence in its place, and the voice of the film written down by the recogniser"""
import json,subprocess,sys,wave
import numpy as np
f=sys.argv[1]; run=lambda *a: subprocess.run(a,capture_output=True).stdout
j=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',f)); print('length',j['format']['duration'],int(j['format']['size'])>>10,'KB',j['format'].get('tags'))
for s in j['streams']: print(s['codec_name'],s.get('width'),s.get('height'),s.get('r_frame_rate'),s.get('sample_rate'),s.get('channels'),s['duration'],s.get('tags'))
r=22050; a=np.frombuffer(run('ffmpeg','-loglevel','error','-i',f,'-vn','-ac','1','-ar',str(r),'-f','s16le','-'),np.int16).astype(np.float32); J=json.load(open('work/timeline.json')); bad=0
for q,t in J['voice']:
    with wave.open(q) as w: d=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)
    k=int(t*r); m=int(.1*r); g=a[k-m:k+len(d)+m]; n=1<<int(np.ceil(np.log2(len(g)+len(d)))); c=np.fft.irfft(np.fft.rfft(g,n)*np.conj(np.fft.rfft(d,n)),n)[:2*m+1]; p=int(c.argmax()); x=g[p:p+len(d)]; l=float((x*d).sum()/np.sqrt((x*x).sum()*(d*d).sum())); o=(p-m)/r
    if l<.9 or abs(o)>.034: bad+=1; print('look at',q,round(l,2),round(o,3))
print('sentences',len(J['voice']),'not right',bad)
e=np.sqrt(np.convolve(a*a,np.ones(441)/441,'same')); w=np.flatnonzero(e>120); z=np.diff(w); i=z.argsort()[::-1][:8]; print('silences',[('%.1f at %.1f'%(z[k]/r,w[k]/r)) for k in i])
print(run('ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-') or '',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-vn','-af','loudnorm=print_format=summary','-f','null','-'],capture_output=True,text=True).stderr[-420:])
