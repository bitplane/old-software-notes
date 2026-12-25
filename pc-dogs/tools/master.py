"""master.py LINE NAMES - on EMU_HOST: starts the PC and does one line of the master menu for each name. LINE: compress | compact | retrieve (REDRAW, picture, out again) | plot (the same, and a plot file NAME.PLT)"""
import subprocess,sys,time,os
W=os.path.expanduser('~/tmp/pc-dogs-learn'); os.chdir(W); what=sys.argv[1]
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
    print('never still')
def pick(x,y):
    e=time.time()+30
    while not dogs.cross(strict=True) and time.time()<e: time.sleep(.3)
    time.sleep(.3)
    for _ in range(4):
        do(f'{x},{y}','w:.3')
        if not dogs.cross(strict=True): return
    dogs.shot('stuck'); raise SystemExit('the menu does not answer')
do('w:2','l:XX'); still(1)
if what=='compress':       # wait for the question, then for the file. If the name isn't found, it asks again
    for n in sys.argv[2:]:
        pick(60,150); still(.6)
        for _ in range(2):
            do('l:'+n); t=time.time()+15
            while not dogs.cross(strict=True) and time.time()<t: time.sleep(.3)
            if os.path.exists(f'c/DRAWINGS/{n}.CPS') and dogs.cross(strict=True): break
        else: print('no',n)
    subprocess.run(['tools/pc','stop']); raise SystemExit
for n in sys.argv[2:]:
    pick(60,{'compress':150,'compact':131,'retrieve':112,'plot':112}[what]); still(.6); do('l:'+n); still(1.2)
    if what=='compact': dogs.shot('m_'+n.lower()); do('l:OK'); still(1)
    if what in('retrieve','plot'):
        do('t:k','w:.4','l:VS1','w:.3','l:1,0','w:.5','l:FA1'); still(1.5); dogs.shot('b_'+n.lower())
        if what=='plot': do('l:FA17','w:.5','l:'+n.split('.')[0]+'.PLT','w:.5','k:Return'); still(1.5); dogs.shot('q_'+n.lower())
        do('l:FA40'); still(1)
subprocess.run(['tools/pc','stop'])
