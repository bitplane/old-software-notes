#!/usr/bin/env python3
# q.py ACTION...  drive the QEMU machine (run inside tools/box). The VM is paused between calls.
# f:CODE (pop-up function)  w:X (bottom menu word)  sel:x,y / ind:x,y / p:x,y (inches)
# start  t:TEXT(+Enter)  y:TEXT  k:KEY[,KEY]  at:X,Y (mouse to pixel)  c (left click)  r (right)  m (middle)  s:SEC  shot:NAME  quit
import os,sys,socket,time,subprocess
W=os.environ.get('MCW') or os.path.expanduser('~/work/micro-cadam'); S=W+'/mon.sock'
SHOP=os.environ.get('SHOP') or os.path.abspath(__file__).rsplit('/',6)[0]
def start():
    cmd=[SHOP+'/tools/sandbox',W,'--','qemu-system-i386','-m','16','-cpu','pentium','-vga','std',
         '-drive','file=%s/hd/w98.img,format=raw,if=ide'%W,'-drive','file=%s/hd/d.img,format=raw,if=ide,index=1'%W,'-nic','none','-display','none','-rtc','base=localtime',
         '-chardev','socket,id=ms,path=%s/ms.sock,server=on,wait=off'%W,'-serial','chardev:ms',
         '-parallel','file:%s/lpt.out'%W,'-monitor','unix:%s,server,nowait'%S]
    if os.path.exists(S): os.remove(S)
    p=subprocess.Popen(cmd,stdout=open(W+'/qemu.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    open(W+'/qemu.pid','w').write(str(p.pid))
    open(W+'/mouse.pos','w').write('0 384')
    for i in range(50):
        if os.path.exists(S): break
        time.sleep(0.2)
class M:
    def __init__(s):
        s.s=socket.socket(socket.AF_UNIX); s.s.connect(S); s.s.settimeout(30); s.wait()
    def wait(s):
        b=b''
        while not b.rstrip().endswith(b'(qemu)'): b+=s.s.recv(65536)
        return b
    def cmd(s,c):
        s.s.sendall((c+'\n').encode()); return s.wait()
N={' ':'spc','\\':'backslash','.':'dot',':':'shift-semicolon','/':'slash','-':'minus',',':'comma','=':'equal','_':'shift-minus','*':'shift-8','+':'shift-equal','(':'shift-9',')':'shift-0',';':'semicolon',"'":'apostrophe','?':'shift-slash','"':'shift-apostrophe'}
def key(m,k): m.cmd('sendkey %s 60'%k); time.sleep(0.15)
def text(m,v):
    for ch in v:
        key(m, N.get(ch) or ('shift-'+ch.lower() if ch.isupper() else ch))
C=None
def mouse(dx,dy,l=False,r=False,mid=False):
    # Mouse Systems 5-byte packet (the supplied MSMOUSE.COM is Mouse Systems' driver); y counts upwards
    global C
    if C is None:
        C=socket.socket(socket.AF_UNIX); C.connect(W+'/ms.sock'); time.sleep(0.2)
    b0=0x80|(0 if l else 4)|(0 if mid else 2)|(0 if r else 1)
    C.sendall(bytes([b0,dx&255,(-dy)&255,0,0])); time.sleep(0.06)
def move(X,Y):
    while X or Y:
        dx=max(-6,min(X,6)); dy=max(-6,min(Y,6)); mouse(dx,dy); X-=dx; Y-=dy
# pop-up menu cells (F1 pressed with the cursor at 320,240)
POP={'PT':(319,120),'LN':(343,120),'CR':(367,120),'SP':(391,120),'TY':(295,144),'EL':(343,144),'RL':(367,144),'CN':(391,144),'OF':(415,144),
 'GP':(295,168),'SY':(343,168),'DT':(367,168),'DM':(391,168),'AN':(343,192),'NT':(391,192),'FL':(295,216),'SH':(319,216),'AV':(343,216),'OR':(367,216),'WN':(319,240),'YN':(391,240)}
def at(X,Y):
    tx,ty=round(X*0.8),round(Y*0.8)
    px,py=map(int,open(W+'/mouse.pos').read().split())
    move(tx-px,ty-py); open(W+'/mouse.pos','w').write('%d %d'%(tx,ty)); time.sleep(0.6)
def click(op):
    mouse(0,0,l=op=='c',r=op=='r',mid=op=='mid'); time.sleep(0.25); mouse(0,0); time.sleep(1.2)
args=sys.argv[1:]
if args and args[0]=='start': start(); args=args[1:]
m=M(); m.cmd('cont')
for a in args:
    op,_,v=a.partition(':')
    if op=='t': text(m,v); key(m,'ret'); time.sleep(0.6)
    elif op=='y': text(m,v); time.sleep(0.4)
    elif op=='k':
        for k in v.split(','): key(m,k); time.sleep(0.4)
    elif op=='at': at(*map(int,v.split(',')))
    elif op=='p': x,y=map(float,v.split(',')); at(320+75*x,242-75*y)   # inches, window 1.0, origin in the middle
    elif op=='w': at(int(v),435); click('c')                            # a word on the bottom menu line, by pixel x
    elif op=='f': at(320,240); key(m,'f1'); time.sleep(1); at(*POP[v]); click('c'); time.sleep(1)
    elif op in('sel','ind'): x,y=map(float,v.split(',')); at(320+75*x,242-75*y); click('c' if op=='sel' else 'mid')
    elif op=='mv':
        X,Y=map(int,v.split(',')); move(X,Y); time.sleep(0.4)
    elif op in('c','r','mid'): click(op)
    elif op=='s': time.sleep(float(v))
    elif op=='shot':
        p=W+'/shots/'+v+'.ppm'; m.cmd('screendump '+p); time.sleep(0.3)
        from PIL import Image
        Image.open(p).save(W+'/shots/'+v+'.png'); os.remove(p)
    elif op=='quit':
        m.s.sendall(b'quit\n'); time.sleep(1); sys.exit()
m.cmd('stop')
