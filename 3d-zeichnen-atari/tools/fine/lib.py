import os,sys,runpy,time,subprocess,json
W=os.path.expanduser('~/work/3d-zeichnen-atari-data'); R=W+'/run2'; C=W+'/c2'
g=runpy.run_path(W+'/s2/drive.py'); do=g['do']
def d(*a):
    for c in a: do(c)
def w(t): time.sleep(t)
def screen():
    p=subprocess.run(['import','-display',':426','-window','root','-crop','640x400+0+0','+repage','pbm:-'],capture_output=True).stdout
    return p[p.index(b'640 400\n')+8:]
def bit(px,x,y): return px[y*80+x//8]>>(7-x%8)&1
def glyph(px,col,row): return ''.join(str(bit(px,227+8*col+i,108+20*row+j)) for j in range(12) for i in range(8))
TF=R+'/digits.json'
def T():
    try: return json.load(open(TF))
    except Exception: return {}
def read():
    px=screen(); t=T(); out=[]
    for row in range(3):
        def near(k):
            dist,ch=min((sum(a!=b for a,b in zip(k,q)),v) for q,v in t.items())
            return ch if dist<=8 else '?'
        s=''.join(near(glyph(px,c,row)) for c in range(3))
        out.append(int(s) if '?' not in s else None)
    return out
AXIS={'x':(0,lambda v:(v,120),1),'y':(1,lambda v:(100,v+19),3),'z':(2,lambda v:(320+v,120),1)}
def setc(axis,v):
    i,pos,b=AXIS[axis]; aim=v
    for n in range(8):
        px,py=pos(aim); d(f'm:{px},{py}'); w(.35); d(f'c:{px},{py},{b}'); w(.45)
        got=read()[i]
        if got==v: return
        if got is None or n in (3,6): d('home'); w(.3); aim=v
        else: aim=aim+(v-got)
    d('s:setfail'); raise SystemExit(f'cannot set {axis}={v}, read {read()}')
cur=[None,None,None]
def pt(x,y,z):
    r=read()
    for a,i,v in (('x',0,x),('y',1,y),('z',2,z)):
        if read()[i]!=v: setc(a,v)
    if read()!=[x,y,z]: raise SystemExit(f'readout {read()} is not {x},{y},{z}')
    d('t:+'); w(.8)
def star(): d('k:Shift_L+8'); w(.8)
def minus(): d('t:-'); w(1.5)
def H(n,dz):
    d('t:h'); w(1.5); d(f't:{n}'); w(.5); d('k:Return'); w(1.5); d(f't:{dz}'); w(.5); d('k:Return'); w(3)
def dialog_open():
    px=screen()
    return all(bit(px,160,y) for y in range(60,380,7))
def path(n):
    n=n.upper(); return f'{C}/{"PO" if n.endswith(".PO") else "CRD"}/{n}'
def mt(p): return os.stat(p).st_mtime_ns if os.path.exists(p) else None
def wait_dialog(want,t=12):
    for i in range(int(t/0.4)):
        if dialog_open()==want: return True
        w(.4)
    return False
def typename(n):
    d('k:Escape'); w(.6); d(f't:{n}'); w(1)
def finish(shot=None):
    if shot: d('s:'+shot)
    d('k:Return'); w(2)
    for i in range(3):
        if not dialog_open(): break
        d('k:Return'); w(2)
    w(1.5)
def open_dlg(key,menu=None):
    if menu: d('m:85,9'); w(1.5); d(f'c:{menu[0]},{menu[1]}')
    else: d(key)
    if not wait_dialog(True):
        if menu: d('home','c:300,150'); w(1); d('m:85,9'); w(1.5); d(f'c:{menu[0]},{menu[1]}')
        else: d(key)
        if not wait_dialog(True,20): d('s:nodialog'); raise SystemExit('no file box')
    w(1)
def save(n,menu=None):
    p=path(n); old=mt(p)
    open_dlg('k:Shift_L+s',menu); typename(n); finish('dlg_save_'+n.replace('.','_').lower())
    for i in range(10):
        if mt(p)!=old: break
        w(1)
    if mt(p)==old: d('s:fail'); raise SystemExit('NOT saved '+n)
    w(1); return open(p,'rb').read().decode().split()
def load(n,merge=False,menu=None):
    if not os.path.exists(path(n)): raise SystemExit('no file '+n)
    open_dlg('k:Shift_L+m' if merge else 'k:Shift_L+l',menu); typename(n); finish('dlg_load_'+n.replace('.','_').lower()); w(2); d('t:c'); w(2)
def shot(n): d('home','m:265,300'); w(1.2); d('s:'+n)
