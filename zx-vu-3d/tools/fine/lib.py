"""Drive VU-3D in Fuse on display 439 (from the film's vu.py): keys, screen reading with the ROM font."""
import subprocess, time, os, re, signal, zlib, struct
from PIL import Image, ImageGrab
W=os.path.dirname(os.path.abspath(__file__)); D=':439'; os.environ['DISPLAY']=D
T=os.environ['OC']+'/tools'   # OC = the workshop folder
# Work folder = the folder of this file: put 48.rom, vu3d-a.tzx and ../vu3d.py here, make out/ shots/ pics/.
# fresh.szx = a Fuse snapshot (F2) at the first screen, "Create a new figure".
rom=open(W+'/48.rom','rb').read()
FONT={rom[0x3d00+8*i:0x3d08+8*i]:chr(32+i) for i in range(96)}
PROCS=[]; FUSE=[None]
def xvfb():
    for cmd in (['Xvfb',D,'-screen','0','640x480x24','-nolisten','tcp'],['openbox']):
        p=subprocess.Popen(cmd,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True); PROCS.append(p); time.sleep(1.2)
def grab(): return ImageGrab.grab(bbox=(161,140,481,380),xdisplay=D).convert('RGB')
def row(px,r):
    line=''
    for c in range(32):
        cols=[px[32+8*c+x,24+8*r+y] for y in range(8) for x in range(8)]
        bg=max(set(cols),key=cols.count)
        b=bytes(sum((128>>x) for x in range(8) if cols[y*8+x]!=bg) for y in range(8))
        line+=FONT.get(b) or FONT.get(bytes(255-v for v in b)) or '~'
    return line
def text():
    px=grab().load(); return [row(px,r) for r in range(24)]
def screen(): return '\n'.join(x for x in text() if x.strip(' ~'))
def bar(): 
    px=grab().load(); return ' | '.join(x.strip() for x in (row(px,r) for r in (21,22,23)) if x.strip())
def xdo(*a): subprocess.run(['xdotool',*a],check=True,timeout=10)
def press(k,hold=0.12,after=0.25):
    xdo('keydown',k); time.sleep(hold); xdo('keyup',k); time.sleep(after)
def waitfor(s,n=60):
    t=time.time()
    while time.time()-t<n:
        if re.search(s,screen()): return
        time.sleep(0.2)
    raise SystemExit('waited for %r, screen:\n%s'%(s,screen()))
def start(*args):
    stop()
    FUSE[0]=subprocess.Popen([T+'/sandbox','--display',D[1:],W,'--','env','SDL_VIDEODRIVER=x11','SDL_AUDIODRIVER=dummy',
      'fuse-sdl','--no-sound','--no-auto-load','--no-statusbar','--machine','48','--rom-48',W+'/48.rom',*args],
      stdout=open(W+'/fuse.log','w'),stderr=subprocess.STDOUT,start_new_session=True,cwd=W)
    time.sleep(3)
def stop():
    p=FUSE[0]
    if not p: return
    if p.poll() is None:
        press('F10',0.2,0.8); press('Return',0.2,1)
    try: p.wait(3)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid,signal.SIGTERM); p.wait(5)
    FUSE[0]=None
def end():
    stop()
    for p in reversed(PROCS):
        os.killpg(p.pid,signal.SIGTERM); p.wait(5)
def fdialog(key,name):
    press(key,0.15,1.2); press('Tab',0.15,0.5)
    for ch in name: press({'.':'period','-':'minus'}.get(ch,ch),0.1,0.15)
    press('Return',0.15,2)
def fresh(): start('--snapshot',W+'/fresh.szx'); waitfor('Create a new',20)
def mem(path):
    """the 12330 bytes at 32812 in a .szx snapshot"""
    d=open(path,'rb').read(); p=8
    while p<len(d):
        tag=d[p:p+4]; n=struct.unpack_from('<I',d,p+4)[0]; b=d[p+8:p+8+n]; p+=8+n
        if tag==b'RAMP' and b[2]==2:
            page=zlib.decompress(b[3:]) if b[0]&1 else b[3:]
            return page[0x2c:0x2c+12330]
# ---- the drawing board
def pos():
    for i in range(150):
        m=re.search(r'X=(\d+) +Y=(\d+)',bar())
        if m: return (int(m[1]),int(m[2]))
        time.sleep(0.02)
    raise SystemExit('no cursor:\n'+screen())
def settle():
    a=pos()
    while True:
        time.sleep(0.2); b=pos()
        if a==b: return b
        a=b
def move(x,y):
    for axis,tgt,neg,posk in ((0,x,'5','8'),(1,y,'6','7')):
        for tries in range(60):
            cur=settle()[axis]; d=tgt-cur
            if d==0: break
            k=posk if d>0 else neg
            if abs(d)>7:
                xdo('keydown',k); t=time.time()
                while time.time()-t<4 and abs(tgt-pos()[axis])>6 and (tgt-pos()[axis])*d>0: time.sleep(0.005)
                xdo('keyup',k)
            else:
                xdo('keydown','Shift_L'); time.sleep(.02); xdo('keydown',k); t=time.time()
                while time.time()-t<1.2 and pos()[axis]==cur: time.sleep(0.005)
                xdo('keyup',k); xdo('keyup','Shift_L')
    assert settle()==(x,y),(settle(),x,y)
def tapw(k,after=0.2,timeout=5.0,must=True):
    """hold key until the bottom lines change, then let go: one step"""
    v=bar(); xdo('keydown',k); t=time.time()
    while time.time()-t<timeout and bar()==v: time.sleep(0.004)
    xdo('keyup',k); time.sleep(after)
    if must and bar()==v: raise SystemExit('key %s did nothing: %r'%(k,v))
def create():
    press('1',after=0.6); press('Return',after=1); waitfor('Z=000',20); time.sleep(1)
def poly(pts,end_=True):
    press('o',after=0.8); waitfor('CURSOR AT',20); time.sleep(0.5)
    move(*pts[0]); press('s',after=0.7)
    for p in pts[1:]:
        move(*p); press('l',after=0.9)
    if end_: press('e',after=1); waitfor('CENTRE',20); time.sleep(0.6)
def rect(x0,y0,x1,y1): poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def zed(): return int(re.search(r'Z=(\d+)',bar())[1])
def plane(z):
    tries=0
    while zed()<z:
        was=zed(); press('n',0.3,0.1); t=time.time()
        while zed()==was and time.time()-t<12: time.sleep(0.05)
        wait_still(0.8,15); tries+=1
        assert tries<z+10
    assert zed()==z,(zed(),z)
def key(k,n=1):
    """one Magnify/Reduce/Figure etc."""
    for i in range(n):
        if k in ('m','r'):
            tapw(k,after=0.3,timeout=30,must=False); time.sleep(0.7)
            m=re.search(r'MAG= *[0-9]*\.[0-9]+',bar()); note('     ',k,m and m[0])
        else: press(k,0.12,1.2)
def centre():
    m=re.search(r'CENTRE\D*(\d+)\D+(\d+)',bar()); return (int(m[1]),int(m[2]))
def shift_to(x,y):
    """move the chosen figure until its centre reads x,y"""
    for axis,tgt,neg,posk in ((0,x,'5','8'),(1,y,'6','7')):
        for tries in range(150):
            d=tgt-centre()[axis]
            if d==0: break
            k=posk if d>0 else neg; cur=centre()[axis]
            xdo('keydown','Shift_L'); time.sleep(.02); xdo('keydown',k); t=time.time()
            while time.time()-t<1.5 and centre()[axis]==cur: time.sleep(0.005)
            xdo('keyup',k); xdo('keyup','Shift_L'); time.sleep(0.4)
def shift_exact(x,y):
    for i in range(6):
        shift_to(x,y); time.sleep(2)
        if centre()==(x,y): return
    raise SystemExit('centre %s wanted %s'%(centre(),(x,y)))
def close(top_open=False):
    press('c',after=0.6); waitfor('TOP OPEN',20); press('y' if top_open else 'n',after=2.5)
def quit_create():
    press('q',after=1); waitfor('MAIN MENU',90); time.sleep(0.5)
def menu(n): press(str(n),after=0.5); press('Return',after=1.5)
def save(name,tape=True):
    menu(5); waitfor('File name')
    for ch in name: press(ch,0.12,0.25)
    press('Return',after=1.5); waitfor('press any key'); press('a',after=3); waitfor('MAIN MENU',120); time.sleep(0.5)
    if os.path.exists(W+'/'+name+'.tzx'): os.rename(W+'/'+name+'.tzx',W+'/out/'+name+'.old')
    fdialog('F6',name+'.tzx')
    os.rename(W+'/'+name+'.tzx',W+'/out/'+name+'.tzx')
# ---- reopening
def wait_still(q=1.0,n=90):
    a=grab().tobytes(); t=time.time(); last=t
    while time.time()-t<n:
        time.sleep(0.1); b=grab().tobytes()
        if b!=a: a=b; last=time.time()
        elif time.time()-last>q: return
def turn(a,b):
    """a presses of 8 (first angle) and b of 7 (second angle)"""
    for k,n in (('8',a),('7',b)):
        for i in range(n): tapw(k,timeout=30); wait_still(0.5)
def picture(name):
    wait_still(1.5); grab().convert('P',palette=Image.ADAPTIVE,colors=16).save(W+'/pics/'+name+'.png',optimize=True)
def filebytes(name):
    d=open(W+'/out/'+name+'.tzx','rb').read(); i=d.index(b'\x10',10)
    return d
def reopen(name,view=(4,4),memcheck=True):
    """restart, Load by name, compare memory with the file, picture"""
    import vu3d
    data=dict(vu3d.files(W+'/out/'+name+'.tzx'))
    assert list(data)==[name],list(data)
    start('--snapshot',W+'/fresh.szx','--tape',W+'/out/'+name+'.tzx'); waitfor('Create a new',20)
    menu(2); waitfor('File name')
    for ch in name: press(ch,0.12,0.25)
    press('Return',after=1.5); waitfor('MAIN MENU',120); time.sleep(0.5)
    if memcheck:
        if os.path.exists(W+'/chk.szx'): os.replace(W+'/chk.szx',W+'/chk.old')
        fdialog('F2','chk.szx'); diff=sum(a!=b for a,b in zip(mem(W+'/chk.szx'),data[name]))
    else: diff=None
    menu(6); waitfor('ROT'); wait_still(1.5)
    if view: turn(*view)
    b=bar(); picture(name)
    print('REOPEN %s: memory differs in %s bytes; %s'%(name,diff,b.split('|')[-1].strip()),flush=True)
    return diff
def dbar(): return bar().split('|')[-1].strip()
def display():
    menu(6); waitfor('ROT'); wait_still(1.5)
def dtap(k,n=1):
    for i in range(n): tapw(k,timeout=40); wait_still(0.8)
def leave_display():
    press('q',after=2); waitfor('MAIN MENU',60); time.sleep(0.5)
def shade(a,b,shot=None):
    press('p',after=2); press('s',after=2); waitfor('source'); press(a,after=1.5); press(b,after=3); wait_still(5,200)
    if shot: picture(shot)
def note(*a):
    print(*a,flush=True); open(W+'/log.txt','a').write(' '.join(map(str,a))+'\n')
