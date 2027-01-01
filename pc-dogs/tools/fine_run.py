"""fine_run.py (needs dogs.py from notes/tools beside it, set to display :549 and this folder) MODE NAMES - inside the box: one DOSBox-X in the sandbox on :549. MODE draw (run NAME.PAR into new drawing NAME) | compress | compact | plot (open again, picture, NAME.PLT)"""
import subprocess,sys,time,os,signal
W=os.path.expanduser('~/work/pc-dogs'); os.chdir(W); os.environ['DISPLAY']=':549'; mode=sys.argv[1]; names=sys.argv[2:]
S=os.environ.get('SANDBOX','tools/sandbox')      # the workshop's tools/sandbox
def start(serial=None,cmd='D'):
    a=[S,'--display','549',W,'--','env','SDL_VIDEODRIVER=x11','SDL_AUDIODRIVER=dummy','dosbox-x','-conf',W+'/tools/dc.conf','-set','sdl usescancodes=true','-set','sdl autolock=true','-set','sdl mouse_emulation=locked','-set','cpu cycles=fixed 20000']
    if serial: a+=['-set','serial serial1=file file:'+serial]
    a+=['-c','mount c '+W+'/c','-c','c:','-c',cmd]
    p=subprocess.Popen(a,stdout=open('dosbox.log','w'),stderr=subprocess.STDOUT); time.sleep(6)
    w=subprocess.run('xdotool search --onlyvisible --name "DOS|dosbox" | tail -1',shell=True,capture_output=True,text=True).stdout.strip()
    if w: subprocess.run(f'xdotool windowmove {w} 0 0; xdotool windowfocus {w}',shell=True)
    return p
def stop(p): p.terminate(); p.wait(); time.sleep(.5)
p=start(); time.sleep(3)
subprocess.run('xdotool mousemove 600 400 click 1',shell=True); sys.path.insert(0,'tools')
import dogs
from dogs import do,grab
def still(t=1.0,most=60):
    e=time.time()+most; q0=grab().tobytes(); s=time.time()
    while time.time()<e:
        time.sleep(.3); q=grab().tobytes()
        if q!=q0: q0=q; s=time.time()
        elif time.time()-s>=t: return True
    print('never still'); return False
def pick(x,y,most=30):
    e=time.time()+most
    while not dogs.cross(strict=True) and time.time()<e: time.sleep(.3)
    time.sleep(.3)
    for _ in range(4):
        do(f'{x},{y}','w:.4')
        if not dogs.cross(strict=True): return
    dogs.shot('stuck'); raise SystemExit('the menu does not answer')
try:
    do('w:2','l:XX'); still(1)
    for n in names:
        if mode=='draw':
            if os.path.exists(f'c/DRAWINGS/{n}'): print(n,'exists, skipped'); continue
            pick(60,74); do('l:'+n); still(.8); do('60,413'); still(.9); do('t:k','w:.5','l:SY2','w:.4','l:'+n+'.PAR'); still(2.0)
            dogs.shot('r_'+n.lower())
            if dogs.cross(strict=True): print(n,'was aborted'); do('t:k','w:.4')
            do('l:FA40'); still(1)
            if dogs.cross() is None: dogs.shot('stuck'); print(n,'did not come back'); break
        elif mode=='compress':
            for tries in range(3):
                time.sleep(.5); still(.8); do('60,150' if n==names[0] or tries else 'k:space','w:.6'); still(.8); do('l:'+n); t=time.time()+8
                while not os.path.exists(f'c/DRAWINGS/{n}.CPS') and time.time()<t: time.sleep(.5)
                still(1)
                if os.path.exists(f'c/DRAWINGS/{n}.CPS'): break
            else: print('no CPS',n); dogs.shot('stuck'); break
        else:
            pick(60,131 if mode=='compact' else 112,4); still(.6); do('l:'+n); still(1.2)
            if mode=='compact': do('l:OK'); still(1); continue
            do('t:k','w:.4','l:VS1','w:.3','l:1,0','w:.5','l:FA1'); still(1.5); dogs.shot('b_'+n.lower())
            do('l:FA17','w:.5','l:'+n+'.PLT','w:.5','k:Return'); still(1.5)
            z={'TXTBIG':'90,Y=60','DIMCOPY':'130,Y=140','DIMCPOFF':'130,Y=140','DIMARROW':'130,Y=110'}.get(n) or ('90,Y=50' if n.startswith('TXT') else '130,Y=70' if n.startswith('DIM') else None)
            if mode=='window': do('l:VS9','w:.4','l:X=30,Y=30','w:.4','l:X=90,Y=60','w:.4'); still(1.5); dogs.shot('w_'+n.lower()); do('l:FA17','w:.5','l:'+n+'W.PLT','w:.5','k:Return'); still(1.5)
            if z: do('l:VS9','w:.4','l:X=30,Y=20','w:.4','l:X='+z,'w:.4'); still(1.5); dogs.shot('z_'+n.lower())
            do('l:FA40'); still(1)
        print('ok',n,flush=True)
finally: stop(p)
