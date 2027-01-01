#!/usr/bin/env python3
"""make.py in NAME... | make.py run NAME... | make.py open NAME...
specs.py holds the drawings; 'in' writes the typed input models (I nn .PER), 'run' loads, does the steps, saves and exports."""
import os,sys,time,subprocess,shutil
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get('WORK',os.path.expanduser('~/work/perspektive-pd-atari'))
sys.path.insert(1,os.path.dirname(HERE))   # drive.py
# specs.py has the drawings; WORK/c holds HIDDEN.PRG; start.sh and stop.sh are one folder up
sys.path.insert(0,HERE)
os.environ['WORK']=W; os.environ['SPEED']='8'
import drive, specs
C=W+'/c'; SH=W+'/run/shots'
S=specs.SPECS
def do(*c):
    for i in c: drive.do(i)
def inname(n): return 'I%03d.PER'%list(S).index(n)
def write_inputs(names):
    for n in names:
        s=S[n]
        for f,t in s.get('extra',{}).items(): open(C+'/'+f,'w',newline='\r\n').write(t)
        if s.get('model') is not None:
            open(C+'/'+inname(n),'w',newline='\r\n').write(s['model'])
def snap(n):
    drive.shot(n); return SH+'/'+n+'.png'
BIG=False
def idle(limit=400):
    """waits until the pointer is drawn again (the program hides it while it draws) and the screen stands still"""
    from PIL import Image,ImageChops
    t0=time.time(); last=None; time.sleep(1)
    while time.time()-t0<limit:
        a=Image.open(snap('idle')).convert('L')
        if ImageChops.difference(a.crop((0,0,640,17)),Image.open(SH+'/TRI.png').convert('L').crop((0,0,640,17))).getbbox() and time.time()-t0>20: print('idle: no menu bar',flush=True); return
        ptr=any(a.getpixel((x,y))<128 for x in range(624,638) for y in range(384,398))
        if ptr and last is not None and ImageChops.difference(a,last).getbbox() is None: return
        last=a if ptr else None; time.sleep(3)
    print('idle: gave up',flush=True)
def filebox(menukey,name):
    do('k:'+menukey,'w:.7','c:300,119','w:.2','k:Escape','t:'+name,'w:.3','k:Return','w:%g'%W_AFTER,'m:630,390')
    if BIG: idle()
W_AFTER=1.3
def load(name,wait=1.3):
    global W_AFTER
    W_AFTER=wait; filebox('Control_L+l',name); W_AFTER=1.3
def field(v,ang):
    if v is None: return
    if ang: t='%07d'%round(v*10000)
    else: t=('-%011d' if v<0 else '%012d')%round(abs(v)*10000)
    do('k:Escape','t:'+t)
def step(st):
    k=st[0]
    if k=='tr':
        do('k:Alt_L+k','w:1.2')
        for i,v in enumerate(st[1:]):
            field(v,i<3)
            if i<5: do('k:Down')
        do('w:.3'); snap('dlg'); do('k:Return','w:2.5')
    elif k=='par':      # ('par','s'|'b'|'m',x,y,z)
        do('k:Alt_L+'+st[1],'w:1.2')
        for i,v in enumerate(st[2:]):
            field(v,False)
            if i<2: do('k:Down')
        do('w:.4'); snap('dlg'); do('k:Return','w:2')
    elif k=='offset':
        do('k:Control_L+n','w:1.2','k:Escape','t:'+st[1],'w:.4'); snap('dlg'); do('k:Return','w:2')
    elif k=='join': filebox('Control_L+m',inname(st[1]) if st[1] in S else st[1])
    elif k=='key':
        do(st[1],'w:1.5')
        if BIG: idle()
    else: raise SystemExit(st)
def alive():
    from PIL import Image,ImageChops
    a=Image.open(snap('alive')).convert('L').crop((0,0,640,17)); b=Image.open(SH+'/TRI.png').convert('L').crop((0,0,640,17))
    return ImageChops.difference(a,b).getbbox() is None
def run(names):
    write_inputs(names)
    for n in names:
        s=S[n]
        global BIG
        BIG=s.get('big',False)
        for x in ('PER','CAD','AOB'):
            if os.path.exists(f'{C}/{n}.{x}'): os.remove(f'{C}/{n}.{x}')
        load(s.get('load') or inname(n), s.get('wait',1.3))
        if not alive(): print(n,'PROGRAM GONE after load',flush=True); return
        for st in s.get('steps',[]): step(st)
        for st in s.get('view',[]): step(st)
        do('m:630,390','w:.5'); snap(n)
        if s.get('per',True): filebox('Control_L+s',n+'.PER')
        for x,key in (('CAD','Control_L+c'),('AOB','Control_L+a')):
            filebox(key,n+'.'+x)
        for st in s.get('undo',[]): step(st)
        got=[x for x in ('PER','CAD','AOB') if os.path.exists(f'{C}/{n}.{x}')]
        print(n,','.join(got),{x:os.path.getsize(f'{C}/{n}.{x}') for x in got},flush=True)
def reopen(names):
    for n in names:
        s=S[n]
        global BIG
        BIG=s.get('big',False)
        f=n if s.get('per',True) else s['src']
        load(f+'.PER',s.get('wait',1.3))
        for st in s.get('view',[]): step(st)
        do('m:630,390','w:.5'); snap('re_'+n)
        for st in s.get('undo',[]): step(st)
        print(n,'opened',flush=True)
if __name__=='__main__':
    cmd,*names=sys.argv[1:]
    if cmd=='in': write_inputs(names)
    elif cmd=='run': run(names)
    elif cmd=='open': reopen(names)
    elif cmd=='do': do(*names)
