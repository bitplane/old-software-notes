import subprocess as sp, time, os, sys, hashlib
W=os.path.expanduser('~/work/pd-cadd'); D=W+'/dos/PDC'
os.environ['DISPLAY']=':480'
def run(*a): return sp.run(a,capture_output=True,text=True).stdout
def win():
    return run('xdotool','search','--onlyvisible','--name','^PD CADD - DOSBox').split()[-1]
def K(s,wait=.25):
    run('xdotool','key','--delay','85',*s.split()); time.sleep(wait)
def T(s,wait=.3,ret=True):
    run('xdotool','type','--delay','65',s)
    if ret: time.sleep(.1); run('xdotool','key','Return')
    time.sleep(wait)
def cmd(c,wait=.4):  # two-letter command
    K(' '.join(c.lower()),wait)
def M(x,y,wait=.25):
    run('xdotool','mousemove',str(x),str(y)); time.sleep(wait)
def C(x,y,b=1,wait=.45):
    run('xdotool','mousemove',str(x-1),str(y)); time.sleep(.1)
    run('xdotool','mousemove',str(x),str(y)); time.sleep(.2)
    run('xdotool','mousedown',str(b)); time.sleep(.15); run('xdotool','mouseup',str(b)); time.sleep(wait)
def grab(path=None):
    path=path or '/tmp/g.png'
    run('import','-window',win(),path); return path
def sig():
    return sp.run(['import','-window',win(),'-crop','640x408+0+0','+repage','rgb:-'],capture_output=True).stdout
def settle(t=.4,n=40):
    a=sig()
    for i in range(n):
        time.sleep(t); b=sig()
        if a==b: return
        a=b
def shot(name,park=True):
    if park: M(600,440,.35)
    grab(W+'/shots/%s.png'%name)
def save(name,ext='DWG'):
    p=D+'/%s.%s'%(name,ext)
    if os.path.exists(p): os.remove(p)
    cmd('ds' if ext=='DWG' else 'bs',.6); T(name,.6)
    for i in range(30):
        if os.path.exists(p) and os.path.getsize(p)>0:
            s=os.path.getsize(p); time.sleep(.3)
            if os.path.getsize(p)==s: return True
        time.sleep(.3)
    print('NO FILE',name); return False
def clear():
    cmd('ed',.5); K('y',.6)
def di(name):
    cmd('di',.5); T(name+'.DI',.5); settle()
def home():
    K('Escape',.2); M(300,200); M(320,220)
