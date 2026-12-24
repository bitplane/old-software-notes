"""run.py FROM TO [REC] - on brett: does the steps FROM..TO at hand speed, notes when each began, and films the screen into rec/REC.mkv"""
import sys,json,time,subprocess,os
import h; h.SPEED=float(os.environ.get('SPEED','1'))
from lamp import *
a,b=ORDER.index(sys.argv[1]),ORDER.index(sys.argv[2])+1; R=h.D+'/'; os.makedirs(R+'rec',exist_ok=True); p=None
if len(sys.argv)>3:
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','x11grab','-framerate','30','-video_size','960x540','-draw_mouse','0','-i',':211+0,0','-c:v','libx264','-preset','ultrafast','-qp','0','-pix_fmt','yuv444p',R+'rec/'+sys.argv[3]+'.mkv'],stdin=subprocess.PIPE); time.sleep(1.5)
t0=time.time(); L=[]; EV=[]
import lamp,stc
def spy(name):       # notes every click and key, so the words can be put where they belong
    f=getattr(h,name)
    def g(*a,**k): EV.append((round(time.time()-t0,2),name,a)); return f(*a,**k)
    for m in (h,stc,lamp): setattr(m,name,g)
for n in ('press','key','typ'): spy(n)
try:
    for k in ORDER[a:b]: L.append((k,round(time.time()-t0,2))); print(*L[-1],flush=True); S[k]()
    L.append(('end',round(time.time()-t0,2))); print(*L[-1]); time.sleep(1.5)
finally:
    if p: p.communicate(b'q')
    json.dump(EV,open(R+'rec/'+(sys.argv[3] if p else 'last')+'.events.json','w')); json.dump(L,open(R+'rec/'+(sys.argv[3] if p else 'last')+'.json','w'))
