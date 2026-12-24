"""film.py [film] - on brett: draws the boat in the program at a person's speed, in one go, and with film records the hidden screen as rec/boat.mkv, with its moments in rec/boat.json. Start at the program's own main menu"""
import json,os,signal,subprocess,sys,time
from studio import *; from boat import *
FILM='film' in sys.argv; out=D+'/rec/boat'; awake(1); s=Studio(speed=1.0); time.sleep(1.5); R=None
def shot(n): grab(640,480).save(f'{D}/shots/{n}.png')
def crash(m): print('PROBLEM',m); shot('problem')
ok=False
try:
    if FILM:
        os.makedirs(D+'/rec',exist_ok=True); log=open(out+'.log','w'); R=subprocess.Popen(['ffmpeg','-y','-loglevel','info','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1440x960','-draw_mouse','0','-i',':191','-c:v','libx264','-preset','ultrafast','-threads','4','-crf','4','-pix_fmt','yuv444p',out+'.mkv'],stdin=subprocess.DEVNULL,stderr=log)
        t=time.time()
        while time.time()-t<10 and 'Output #0' not in open(out+'.log').read(): time.sleep(.02)
    w=Boat(s,rate=.15,shot=shot); w.log=[]; w.t0=time.time(); time.sleep(.5)
    w.mark=lambda n: w.log.append((n,round(time.time()-w.t0,3)))
    for f in SCENES: f(w); print(f.__name__,round(time.time()-w.t0,1),flush=True)
    w.mark('end'); time.sleep(.6); ok=True
except BaseException as e: crash(e)
finally:
    if R: R.send_signal(signal.SIGINT); R.wait()
    if ok: json.dump(dict(ok=ok,marks=w.log,notes=[]),open(out+'.json','w')); s.k('space',wait=.5); s.item('MODEL'); w.ok('all'); print(w.n,'keys',w.pts,'points')
    s.close(); awake(0)
