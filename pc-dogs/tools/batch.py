"""batch.py [-c] NAMES - on EMU_HOST: starts the PC, and for each NAME makes a drawing NAME by running NAME.PAR, takes a picture, stops the drawing (saves), and compresses it (with -c).
Files must be in DRAWINGS before the PC starts, since the emulator reads the folder only once."""
import subprocess,sys,time,os
W=os.path.expanduser('~/tmp/pc-dogs-learn'); os.chdir(W)
a=sys.argv[1:]; comp='-c' in a; keep='-k' in a; a=[n for n in a if n[0]!='-']
for n in a:
    if os.path.exists(f'c/DRAWINGS/{n}'): raise SystemExit(n+' exists already')
    if not os.path.exists(f'c/DRAWINGS/{n}.PAR'): raise SystemExit(n+'.PAR is missing')
subprocess.run(['tools/pc','stop']); time.sleep(1); subprocess.run(['tools/pc','start','50','D'],stdout=subprocess.DEVNULL); time.sleep(3)
os.environ['DISPLAY']=':611'; subprocess.run('xdotool mousemove 600 400 click 1',shell=True); sys.path.insert(0,'tools')
import dogs
from dogs import do,grab
def still(t=1.0,most=60):
    e=time.time()+most; p=grab().tobytes(); s=time.time()
    while time.time()<e:
        time.sleep(.2); q=grab().tobytes()
        if q!=p: p=q; s=time.time()
        elif time.time()-s>=t: return True
    print('never still'); return False
do('w:2','l:XX'); still(1)
def pick(x,y):
    "picks a line of the master menu, and makes sure that the cross has gone and a question has come"
    e=time.time()+30
    while not dogs.cross(strict=True) and time.time()<e: time.sleep(.3)
    time.sleep(.3)
    for _ in range(4):
        do(f'{x},{y}','w:.3')
        if dogs.cross() is None: return
    raise SystemExit('the menu does not answer')
for n in a:
    pick(60,74); do('l:'+n); still(.7); do('60,413'); still(.8); do('t:k','w:.5','l:SY2','w:.4','l:'+n+'.PAR'); still(2.0 if n!=a[-1] else 2.5)
    dogs.shot('r_'+n.lower())
    if keep: break
    if dogs.cross(strict=True): print(n,'was aborted'); do('t:k','w:.4')
    do('l:FA40'); still(1)
    if dogs.cross() is None: dogs.shot('stuck'); print(n,'did not come back to the master menu'); break
    if comp:
        pick(60,150); do('l:'+n); still(1)
if not keep: subprocess.run(['tools/pc','stop'])
