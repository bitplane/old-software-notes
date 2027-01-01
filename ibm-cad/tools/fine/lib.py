import os,subprocess,time,shutil,hashlib,glob
W=os.environ['HOME']+'/tmp/oc-data-ibm-cad'
G=W+'/run/guest/IBMCAD'
SHOP=os.environ['WORKSHOP']
D=':482'
env=dict(os.environ,DISPLAY=D)
def sh(*a,**k): return subprocess.run(a,env=env,capture_output=True,**k)
def grab(path): sh('import','-window','root',path)
def sig():
    return hashlib.md5(subprocess.run(['import','-window','root','-depth','8','rgb:-'],env=env,capture_output=True).stdout).hexdigest()
def wait_stable(still=1.2,timeout=60):
    t0=time.time(); last=None; since=t0
    while time.time()-t0<timeout:
        s=sig()
        if s!=last: last=s; since=time.time()
        elif time.time()-since>=still: return True
        time.sleep(0.3)
    return False
def key(k='space'):
    sh('xdotool','keydown',k); time.sleep(0.15); sh('xdotool','keyup',k)
class Session:
    def __init__(s,macro,cycles=30000,args='',preclear=True):
        shutil.copy(G+'/SYSTEM/DATA.BAK',G+'/WORKING/DATA')
        lines=['FAST-MACRO',*macro,'End_Macro']
        open(G+'/WORKING/AUTOEXEC.MAC','wb').write(('\r\n'.join(lines)+'\r\n\x1a').encode('latin-1'))
        conf=open(W+'/scripts/dosbox.conf').read()
        conf=conf.replace('autolock=true','autolock=false').replace('fixed 10000','fixed %d'%cycles).replace('mount c guest','mount c run/guest')
        if args: conf=conf.rstrip()+' '+args+'\n'
        open(W+'/run/dosbox.conf','w').write(conf)
        s.x=subprocess.Popen(['Xvfb',D,'-screen','0','800x600x24','-nolisten','tcp'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        time.sleep(1)
        assert s.x.poll() is None,'display busy'
        s.p=subprocess.Popen([SHOP+'/tools/sandbox','--display','482',W,'--','env','SDL_VIDEODRIVER=x11','dosbox-x','-conf','run/dosbox.conf','-nomenu','-exit'],env=env,stdout=open(W+'/dosbox.log','w'),stderr=subprocess.STDOUT)
        time.sleep(2.5); wait_stable(1.0,20)
        sh('xdotool','search','--class','dosbox-x','windowmove','%@','0','0'); sh('xdotool','mousemove','300','240')
        key('space')
    def close(s):
        s.p.kill(); s.p.wait(); s.x.terminate(); s.x.wait()
