import json,signal,subprocess
from drive import *
import drive
n=NN; os.makedirs(D+'/rec',exist_ok=True); out=f'{D}/rec/t{n}'
R=subprocess.Popen(['ffmpeg','-y','-loglevel','info','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1280x960','-draw_mouse','0','-i',':441','-vf','scale=640:480:flags=neighbor','-c:v','libx264rgb','-preset','veryfast','-threads','4','-qp','0',out+'.mkv'],stdin=subprocess.DEVNULL,stderr=open(out+'.log','w')); t=time.time()
while time.time()-t<20 and 'Output #0' not in open(out+'.log').read(): time.sleep(.02)
t0=time.time(); ok=False
try: time.sleep(.5); take(s,n); LOG.append(('end',time.time())); time.sleep(.6); ok=True
finally: R.send_signal(signal.SIGINT); R.wait(); json.dump(dict(ok=ok,marks=[(k,round(a-t0,3)) for k,a in LOG],notes=[]),open(out+'.json','w')); print('RECORDED',ok,os.path.getsize(out+'.mkv')>>10,'KB',flush=True)
