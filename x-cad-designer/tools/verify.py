# verify.py [NAME...] : after a fresh boot, open each saved drawing, picture it, plot it to HPGL. One custom button
# strip per drawing holds the typed commands; one click of it moves on to the next drawing.
import os,sys,subprocess,time,hashlib; W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
from drawings import D
os.environ['DISPLAY']=':527'
names=sys.argv[1:] or [e['name'] for e in D if e['name']!='again']
CL='\x15\x11\x15'; RUN=int(time.time())%10000
for i,n in enumerate(names):
    nxt=f'plot hpgl to drawings:{n}.hpgl\nclose drawing name drawings:v{RUN}_{n}\n'
    if i+1<len(names): nxt+=f'open drawing name drawings:{names[i+1]}\nopen menu name menus:m{i+1:03d}\n'
    open(f'{W}/sys/menus/m{i:03d}','w').write(f':NEXT"{CL}{nxt}"\n')
open(f'{W}/sys/s/XcadDesigner-startup','w').write(f'open drawing name drawings:{names[0]}\nopen menu name menus:m000\n')
subprocess.run(['bash',f'{W}/run.sh','527'],check=True,stdout=subprocess.DEVNULL)
def x(*a): subprocess.run(['xdotool',*map(str,a)],check=True)
def click(px,py):
    x('mousemove',px,py); time.sleep(.2); x('mousedown',1); time.sleep(.15); x('mouseup',1)
def grab(crop): return subprocess.run(['import','-window','root','-crop',crop,'+repage','-depth','8','rgb:-'],capture_output=True,check=True).stdout
def px(a,b): return subprocess.run(['import','-window','root','-crop',f'1x1+{a}+{b}','txt:-'],capture_output=True,text=True).stdout.split('\n')[1]
def stable(prev_title):
    # the title must be active (white bar), show new text, and the window must not change for 3.6 s
    last=None; n=0; title=b''
    for t in range(80):
        time.sleep(1.2)
        s=grab('856x674+84+40'); title=bytes(1 if p>128 else 0 for p in grab('600x20+90+46')[0::3])
        n=n+1 if s==last else 0; last=s
        if n>=2 and title!=prev_title and sum(title)>len(title)//2: return title,True
    return title,False
prev=None
x('mousemove',886,200)
for i,n in enumerate(names):
    prev,ok=stable(prev)
    os.makedirs(f'{W}/pic',exist_ok=True)
    subprocess.run(['import','-window','root','-crop','856x674+84+40','+repage',f'{W}/pic/{n}.png'],check=True)
    print(i,n,'ok' if ok else 'TITLE-UNCHANGED',flush=True)
    if not ok: break
    click(886,116); x('mousemove',886,200); last=None; t0=time.time()
    while time.time()-t0<20:
        time.sleep(.5)
        if grab('1x1+320+275')==b'\xaa\x00\x00': click(358,411); x('mousemove',886,200); last=time.time()
        elif last and time.time()-last>2: break
    if not last: print('  no box for',n,flush=True)
    time.sleep(.5)
time.sleep(5)
subprocess.run(['import','-window','root',f'{W}/shots/verify-end.png'])
subprocess.run(['bash',f'{W}/stop-all.sh'],stdout=subprocess.DEVNULL)
