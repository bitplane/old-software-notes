"""take.py NAME ID... - on EMU_HOST: does these lines in the program at hand speed and records the hidden screen as rec/NAME.mkv, with its moments in rec/NAME.json"""
import json,os,signal,subprocess,sys,time
from pc3d import *; import film
NAME,*IDS=sys.argv[1:]; out=f'{D}/rec/{NAME}'; os.makedirs(D+'/rec',exist_ok=True); awake(1); s=Pc3d(speed=1.0); ok=False; film.SAVED=os.path.exists(f'{D}/c/PROTOCAD/{film.NAME}.PCF')
def shot(n,box=None): im=grab(); (im.crop(box) if box else im).save(f'{D}/shots/{n}.png')
if IDS[0]=='all': IDS=[l.split('|')[1] for l in open(D+'/script.txt') if l[0]!='#' and l.split('|')[1]!='a1']
if os.environ.get('PRE'):      # off camera: go back to the save, with the king's outline drawn and close up
    s.esc(3); film.g5(s); s.settle(1); film.LOG.clear(); A=film.at; A.x0,A.y0,A.k,A.px,A.py=30,50,416/106,263.3,251.2; s.move(300,20); print('off camera: loaded')
time.sleep(1.5); log=open(out+'.log','w')
R=subprocess.Popen(['ffmpeg','-y','-loglevel','info','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1600x1200','-draw_mouse','0','-i',':171','-c:v','libx264rgb','-preset','ultrafast','-threads','6','-qp','0',out+'.mkv'],stdin=subprocess.DEVNULL,stderr=log)
t=time.time()
while time.time()-t<10 and 'Output #0' not in open(out+'.log').read(): time.sleep(.02)
t0=time.time()
try:
    time.sleep(.4); film.go(s,shot,*IDS); film.LOG.append(('end',time.time())); time.sleep(.6); ok=True
except BaseException as e: print('PROBLEM',repr(e)); shot('problem')
finally:
    R.send_signal(signal.SIGINT); R.wait(); json.dump(dict(ok=ok,marks=[(n,round(a-t0,3)) for n,a in film.LOG],notes=[]),open(out+'.json','w')); s.close(); awake(0); print('ok' if ok else 'NOT ok',os.path.getsize(out+'.mkv')>>20,'MB')
