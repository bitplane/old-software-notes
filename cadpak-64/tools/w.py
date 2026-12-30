# pause/resume wrapper: emulator only runs while a step script runs
import os,sys,time,re,signal,atexit,subprocess,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vc import *
from r3 import cmd,f1
os.chdir(W)
def xpid():
    root=int(open(W+'/vice.pid').read()); kids={}
    for l in subprocess.check_output(['ps','-eo','pid=,ppid=,comm='],text=True).splitlines():
        p,pp,c=l.split(None,2); kids.setdefault(int(pp),[]).append((int(p),c))
    q=[root]
    while q:
        for p,c in kids.get(q.pop(),[]):
            if c.startswith('x64sc'): return p
            q.append(p)
def pause():
    p=xpid()
    if p:
        try: mon('warp off')
        except Exception as e: print('warp off',e)
        os.kill(p,signal.SIGSTOP)
def resume():
    p=xpid(); os.kill(p,signal.SIGCONT); time.sleep(0.5); mon('warp on')
def shot(n): subprocess.run(['import','-window',win(),'-crop','720x544+0+0','+repage','%s/shots4/%s.png'%(W,n)])
def gfx(n,extra=2):
    time.sleep(extra)
    if not bitmap(): x('F7',0.6,2)
    time.sleep(1); shot(n)
def txt(n=''): shot(n) if n else None; show(n)
def cur(dx,dy,n=None):
    "in cursor mode: dx right (neg left), dy down (neg up) steps"
    for i in range(abs(dx)): x('Right' if dx>0 else 'Left',0.15,0.25)
    for i in range(abs(dy)): x('Down' if dy>0 else 'Up',0.15,0.25)
def sheet4(out,names,c=2):
    from PIL import Image,ImageDraw
    S=Image.new('RGB',(c*520,((len(names)+c-1)//c)*345),(128,0,128))
    for i,n in enumerate(names):
        im=Image.open('%s/shots4/%s.png'%(W,n)).convert('RGB').crop((40,40,680,500)).resize((515,330))
        S.paste(im,(i%c*520,i//c*345)); ImageDraw.Draw(S).text((i%c*520+4,i//c*345+332),n,fill=(255,255,255))
    S.save('%s/%s'%(W,out))
def slow(): mon('warp off'); time.sleep(0.5)
def fast(): mon('warp on')
signal.signal(signal.SIGTERM,lambda *a: sys.exit(1))
def sh(tag):
    "compact look: text screen on one line per row, main menu summarised"
    if bitmap(): print('--',tag,'[graphic]',flush=True); return
    s=scr()
    if 'screen2=' in s:
        L=s.split('\n'); print('--',tag,'MAIN |',' / '.join(l[28:].strip() for l in L[:9] if l[28:].strip() and not l[2:].startswith('cadpak')),'|',[l for l in L if 'screen2=' in l][0],flush=True)
    else: print('--',tag,'|',' | '.join(' '.join(l.split()) for l in s.split('\n') if l.strip())[:600],flush=True)
def home():
    for i in range(3):
        if not bitmap() and 'screen2=' in scr(): return
        x('F1',0.5,4)
        if not bitmap() and 'screen2=' in scr(): return
        x('F5',0.5,3); x('F1',0.5,4)
    print('NOT HOME'); sh('nothome'); shot('nothome')
def keys(s,tag,w=4): k(s,w); sh(tag)
def step(f):
    print('=====',f.__name__,flush=True)
    try: home(); f()
    except SystemExit: print('step failed',f.__name__,flush=True); shot('fail-'+f.__name__)
def ram(a,b):
    v=[]
    for l in mon('bank ram','m %04x %04x'%(a,b),'bank cpu').splitlines():
        m=re.search(r'>C:[0-9a-f]{4}  (.{0,50})',l)
        if m: v+=[int(t,16) for t in m.group(1).split()]
    return bytes(v[:b-a+1])
