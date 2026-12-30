# driver, runs in the box beside VICE. Display 150.
import socket,os,subprocess,time,re,signal,sys
W=os.path.expanduser('~/work/cadpak-64'); D=':150'; os.environ['DISPLAY']=D
def mon(*cmds):
    cmds=cmds+('bank cpu',)   # VICE sends a prompt on entry: without one more command the last output is missed
    u=socket.socket(socket.AF_UNIX); u.settimeout(150); u.connect(W+'/mon.sock')
    u.sendall(('\x1f'.join(cmds)+'\n').encode('latin1')); b=b''
    while True:
        d=u.recv(65536)
        if not d: break
        b+=d
    return b.decode('latin1')
def scr():
    "text screen at $0400, 25 lines"
    t=mon('bank ram','m 0400 07e7','bank cpu'); v=[]
    for l in t.splitlines():
        m=re.search(r'>C:[0-9a-f]{4}  (.{0,50})',l)
        if m: v+=[int(x,16) for x in m.group(1).split()]
    def ch(c):
        c&=127
        if c==0: return '@'
        if c<27: return chr(96+c)
        if 32<=c<64: return chr(c)
        if 65<=c<91: return chr(c)
        return '#'
    s=''.join(ch(c) for c in v[:1000])
    return '\n'.join(s[i:i+40].rstrip() for i in range(0,1000,40))
def bitmap():
    m=re.findall(r'>C:d011  ([0-9a-f]{2})',mon('m d011 d011'))
    return bool(m) and bool(int(m[0],16)&0x20)
def show(tag=''):
    if bitmap(): print('--',tag,'[graphic screen]')
    else: print('--',tag); print('\n'.join(l for l in scr().split('\n') if l.strip()))
    sys.stdout.flush()
SP={'R':13,'F1':133,'F3':134,'F5':135,'F7':136,'F2':137,'F4':138,'F6':139,'F8':140,'DOWN':17,'UP':145,'RIGHT':29,'LEFT':157,'HOME':19,'DEL':20,'SP':32,'LARR':95,'ESC':3}
def k(s,w=1.5):
    "type via the KERNAL buffer; {R} {F1} {DOWN} ... ; lower case = unshifted letters"
    out=''
    for tok in re.findall(r'\{[A-Z0-9]+\}|.',s):
        if len(tok)>1: out+='\\x%02x'%SP[tok[1:-1]]
        else:
            o=ord(tok)
            if 'a'<=tok<='z': o=o-32
            elif 'A'<=tok<='Z': o=o+128
            out+='\\x%02x'%o
    mon('keybuf %s'%out); time.sleep(w)
def win():
    return subprocess.check_output(['xdotool','search','--name',r'VICE \(C64SC\)']).split()[-1].decode()
def x(key,hold=0.5,w=0.6):
    "a real key held down (for Tab = C=, Control_L = CTRL)"
    wn=win(); subprocess.run(['xdotool','windowfocus',wn]); subprocess.run(['xdotool','keydown',key]); time.sleep(hold)
    subprocess.run(['xdotool','keyup',key]); time.sleep(w)
def warp():
    wn=win(); subprocess.run(['xdotool','windowfocus',wn]); subprocess.run(['xdotool','keydown','Alt_L','key','w','keyup','Alt_L']); time.sleep(0.5)
def shot(n):
    subprocess.run(['import','-window',win(),'-crop','720x544+0+0','+repage','%s/shots3/%s.png'%(W,n)])
def wait(pat,t=90,gfx=None,tag=''):
    t0=time.time()
    while time.time()-t0<t:
        b=bitmap()
        if gfx is not None:
            if b==gfx: return
        elif not b and re.search(pat,scr(),re.I): return
        time.sleep(1)
    show('TIMEOUT waiting for %s %s'%(pat or gfx,tag)); shot('err'); raise SystemExit(1)
def menu(tag=''):
    wait('screen2=',150,tag=tag); time.sleep(3)
def pt(a,w=3):
    "exact point: C= , A, x,y  (inches from lower left)"
    time.sleep(1); x('Tab',0.7,1)
    wait('crsr|rel',60,tag='pt '+a); k('a',1.5); wait(r'x,y',60,tag='pt-xy '+a); k(a+'{R}',w)
    wait('',90,gfx=True,tag='after pt '+a)
def start(prg='kbcadpak-64',disk='s1.g64',boot=True):
    os.chdir(W)
    if not os.path.exists('/tmp/.X11-unix/X150'):
        p=subprocess.Popen(['Xvfb',D,'-screen','0','1024x768x24','-nolisten','tcp'],stdout=open('xvfb.log','w'),stderr=2,start_new_session=True); open('xvfb.pid','w').write(str(p.pid)); time.sleep(1.5)
        p=subprocess.Popen(['openbox'],stdout=open('openbox.log','w'),stderr=subprocess.STDOUT,start_new_session=True); open('openbox.pid','w').write(str(p.pid)); time.sleep(1)
    open('vicerc','w').write('[Version]\nConfigVersion=3.9\n\n[C64SC]\nKeySetEnable=1\n')
    R=W+'/roms/'
    cmd=['setsid','~/oldcad-data/tools/sandbox','--display','150',W,'--','python3','-I',W+'/x/ctl.py','x64sc','-config',W+'/vicerc','+confirmonexit',
     '-kernal',R+'kernal-901227-03.bin','-basic',R+'basic-901226-01.bin','-chargen',R+'chargen-901225-01.bin','-dos1541',R+'dos1541-325302-01+901229-05.bin',
     '-remotemonitor','-remotemonitoraddress','ip4://127.0.0.1:6510',
     '-drive8type','1541','-drive8truedrive','+sound','-drive9type','1541','-drive9truedrive','-9',W+'/draw.d64',
     '-device4','1','-iecdevice4','-pr4drv','raw','-pr4output','text','-pr4txtdev','0','-prtxtdev1',W+'/print.raw',
     '-attach8ro','-8',W+'/'+disk]
    try: os.unlink(W+'/mon.sock')
    except OSError: pass
    subprocess.run(['bash','-c','LANG=C.UTF-8 "$@" >sandbox.log 2>&1 </dev/null & echo $! >vice.pid','x']+cmd)
    for i in range(60):
        time.sleep(1)
        if os.path.exists(W+'/mon.sock'): break
    time.sleep(8)
    if not boot: return
    load(prg)
def stop():
    wn=win(); subprocess.run(['xdotool','windowfocus',wn]); subprocess.run(['xdotool','keydown','Alt_L','key','q','keyup','Alt_L']); time.sleep(8)
    print('left:',subprocess.run('ps -eo pid,args|grep "[x]64sc.*oc-try-cadpak-64"',shell=True,capture_output=True,text=True).stdout[:200])
def load(prg='kbcadpak-64'):
    wait(r'ready',120); warp(); k('load"%s",8{R}'%prg,3)
    wait(r'loading[\s\S]*ready|error',600,tag='load'); show('loaded')
    k('run{R}',3); wait(r'printer',400,tag='run'); time.sleep(3); show('printer')
    k('3{R}',4)
def restore(name):
    wait(r'measure|validate',90,tag='restore')
    if 'validate' not in scr(): cmd('di',6)
    k('r',3); show('restore prompt'); k(name+'{R}',5)
    wait(r'measure',200,tag='restored '+name); time.sleep(1.5)
def view(n):
    "F7 shows the picture, F5 goes back"
    x('F7',0.6,2); wait('',60,gfx=True,tag='F7'); time.sleep(1.5); shot(n); x('F1',0.6,4); menu('after view')
def sheet(out,names,c=3):
    from PIL import Image,ImageDraw
    S=Image.new('RGB',(c*360,((len(names)+c-1)//c)*236),(128,0,128))
    for i,n in enumerate(names):
        im=Image.open('%s/shots3/%s.png'%(W,n)).convert('RGB').crop((40,70,680,475)).resize((356,225))
        S.paste(im,(i%c*360,i//c*236)); ImageDraw.Draw(S).text((i%c*360+4,i//c*236+226),n,fill=(255,255,255))
    S.save('%s/%s'%(W,out))
def cmd(letters,w=5):
    menu('cmd '+letters)
    for i in range(4):
        k(letters,w)
        if bitmap() or 'screen2=' not in scr(): return
        print('retry',letters,flush=True); k('{SP}',2); time.sleep(2)   # one stray letter leaves the 2-letter menu off by one
def new():
    cmd('cl',6); k('y',5); k('1{R}',6); k('2{R}',6); k('s',4)
    for i in range(4): k('{R}',4)
    menu('new')
def done(n,extra=6):
    time.sleep(extra); wait('',90,gfx=True,tag='done '+n); shot(n); x('F1',0.6,4); menu('done')
def save(name):
    cmd('di',6); wait(r'validate',90); k('s',4); show('save prompt'); k(name+'{R}',8); menu('saved '+name)
def answers():
    k('s',4); 
    for i in range(3): k('{R}',4)
    k('{R}',6); menu('boot')
    mon('attach "%s/t.d64" 9'%W); cmd('di',6); k('u',4); k('9{R}',6); show('unit 9')
    k('{F1}',2); x('F1',0.6,4); menu('after unit')
