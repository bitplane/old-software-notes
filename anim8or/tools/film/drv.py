import subprocess as sp, os, time, sys, re
J=os.path.dirname(os.path.abspath(__file__)); W=os.path.expanduser('~/work/anim8or'); os.environ['DISPLAY']=':348'
SHOP=os.environ.get('SHOP','.')
def xd(*a): sp.run(['xdotool',*map(str,a)],timeout=30,stdout=sp.DEVNULL)
def run(name,cmd,wait=None,to=60):
    log=f'{W}/cmd/{name}.log'
    if os.path.exists(log): os.remove(log)
    open(f'{W}/cmd/{name}.tmp','w').write(cmd+'\n'); os.rename(f'{W}/cmd/{name}.tmp',f'{W}/cmd/{name}.sh')
    if wait:
        t=time.time()
        while time.time()-t<to:
            if os.path.exists(log) and wait in open(log,errors='replace').read(): return open(log,errors='replace').read()
            time.sleep(.1)
        print('TIMEOUT',name)
def wins(*a,to=60):
    out=run('wn',"wine $HOME/../t/wins.exe "+' '.join(f"'{x}'" for x in a)+"; echo done",'done\n',to) or ''
    return out.replace('\r','')
def dl(*a): return wins('dlg',*a)
def cmd(i): wins('cmd',i); time.sleep(.6)
def a8(f=''): run('a8',f'cd $WINEPREFIX/drive_c/Anim8or && LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe LP_NUM_THREADS=4 exec wine explorer /desktop=cad,1280x720 Anim8or.exe {f}')
def up():
    if sp.run(['xdotool','getdisplaygeometry'],stdout=sp.DEVNULL,stderr=sp.DEVNULL).returncode:
        p=sp.Popen(['setsid','Xvfb',':348','-screen','0','1280x720x24','-nolisten','tcp','-extension','MIT-SHM','+bs'],stdin=sp.DEVNULL,stdout=open(J+'/xvfb.log','w'),stderr=sp.STDOUT); open(J+'/xvfb.pid','w').write(str(p.pid)); time.sleep(2)
        p=sp.Popen(['setsid',SHOP+'/tools/sandbox','--display','348',W,'--','bash',W+'/t/server.sh'],stdin=sp.DEVNULL,stdout=open(J+'/server.log','w'),stderr=sp.STDOUT); open(J+'/sandbox.pid','w').write(str(p.pid)); time.sleep(1)
def restart(f=''):
    run('k','wineserver -k; sleep 1; echo done','done\n')
    # no list of recent files in the File menu: it would show test files of ours
    run('r','for i in 1 2 3 4 5 6 7 8; do wine reg delete "HKCU\\\\Software\\\\Silicon Valley Software\\\\Anim8or" /v File$i /f; done >/dev/null 2>&1; echo done','done\n'); a8(f)
    for i in range(60):
        time.sleep(1)
        if 'Anim8or' in wins('win') : break
    time.sleep(2); wins('max'); time.sleep(2)
def snap(n): sp.run(['import','-window','root',n if '/' in n else f'{J}/shots/{n}.png'],timeout=60)
def key(*k):
    for q in k: xd('key',q); time.sleep(.12)
def typ(t): xd('type','--delay','40','--',t); time.sleep(.2)
def move(x,y): xd('mousemove',x,y); time.sleep(.12)
def click(x,y,b=1): move(x,y); xd('mousedown',b); time.sleep(.1); xd('mouseup',b); time.sleep(.4)
def dbl(x,y): move(x,y); xd('click','--repeat',2,'--delay',110,1); time.sleep(.8)
def drag(x1,y1,x2,y2,b=1,n=6):
    move(x1,y1); xd('mousedown',b); time.sleep(.2)
    for i in range(1,n+1): xd('mousemove',x1+(x2-x1)*i//n,y1+(y2-y1)*i//n); time.sleep(.12)
    time.sleep(.2); xd('mouseup',b); time.sleep(.4)
def openf(f): cmd(102); time.sleep(1); typ('C:\\a8\\'+f); key('Return'); time.sleep(2)
def redraw(): run('rd','wine $HOME/../t/redraw.exe'); time.sleep(1.5)
