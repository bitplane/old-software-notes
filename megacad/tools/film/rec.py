"""rec.py N - records take N of the film in the running program: rec/tN.mkv, and its marks and rings in rec/tN.json"""
import json,signal,subprocess,sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/megacad-film/tools'))
from drive import *
import drive
n=int(sys.argv[1]); os.makedirs(D+'/rec',exist_ok=True); out=f'{D}/rec/t{n}'
if n==0: fresh()
elif n==1 or 'live' in sys.argv: V[:]=FV
else: reopen(NAME[0],107)
R=subprocess.Popen(['ffmpeg','-y','-loglevel','info','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1440x960','-draw_mouse','1','-i',':461','-c:v','libx264rgb','-preset','ultrafast','-threads','6','-qp','0',out+'.mkv'],stdin=subprocess.DEVNULL,stderr=open(out+'.log','w')); t=time.time()
while time.time()-t<20 and 'Output #0' not in open(out+'.log').read(): time.sleep(.02)
t0=time.time(); ok=False
try: time.sleep(.5); take(n,False); LOG.append(('end',time.time())); time.sleep(.6); ok=True
finally:
    R.send_signal(signal.SIGINT); R.wait(); json.dump(dict(ok=ok,marks=[(k,round(a-t0,3)) for k,a in LOG],rings=[(round(a-t0,3),round(b-t0,3),*q) for a,b,*q in RINGS],notes=[]),open(out+'.json','w')); print('RECORDED',ok,os.path.getsize(out+'.mkv')>>10,'KB',flush=True)
