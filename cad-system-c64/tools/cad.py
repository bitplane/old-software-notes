#!/usr/bin/env python3
"""Drive The CAD System in VICE. Run inside tools/box:  python3 -I cad.py CMD...
 start[:OPTS]  start VICE (program disk in 8, data disk in 9)   quit  Alt+Q
 boot          answer the two boot prompts (drive: RETURN, erase screen: y)
 k:x  tap key (lower case / xdotool keysym)  S:x shift+x  c:x C=+x  t:text type  cr RETURN
 g:X,Y  move the graphics cursor to screen pixel X,Y (0-319,0-199)   f  fire   p:X,Y  move and fire
 h:DIR:SEC hold joystick    w:SEC wait   warp  toggle warp   s:NAME screenshot   cur  print cursor position
Set CADD (work folder), CADDISPLAY, CADDISK, CADDATA to change defaults."""
import os, sys, time, subprocess, io, signal
W=os.environ.get('CADD', os.path.expanduser('~/work/cad-system-c64'))
D=os.environ.get('CADDISPLAY','151')
os.environ['DISPLAY']=':'+D
def _tools():
    """the workshop's tools/ folder: CADTOOLS, else the first parent of this script that has tools/sandbox"""
    d=os.path.dirname(os.path.abspath(__file__))
    while d!='/' and not os.path.exists(d+'/tools/sandbox'): d=os.path.dirname(d)
    return os.environ.get('CADTOOLS', d+'/tools')
TOOLS=_tools()
def sh(*a): return subprocess.run(a,capture_output=True)
def win():
    r=sh('xdotool','search','--name',r'VICE \(C64SC\)').stdout.split()
    return r[-1].decode() if r else None
def kd(k): sh('xdotool','keydown',k)
def ku(k): sh('xdotool','keyup',k)
def tap(k,mod=None,hold=0.12,after=0.18):
    if mod: kd(mod); time.sleep(.15)
    kd(k); time.sleep(hold); ku(k)
    if mod: time.sleep(.1); ku(mod)
    time.sleep(after)
NAMES={' ':'space','.':'period','-':'minus','+':'plus',':':'colon',',':'comma','$':'dollar','>':'greater','*':'asterisk',
 '!':'exclam','#':'numbersign','&':'ampersand','=':'equal','/':'slash','?':'question','"':'quotedbl','(':'parenleft',')':'parenright'}
def typ(s):
    for c in s:
        if c.isalpha() and c.isupper(): tap(c.lower(),'Shift_L')
        else: tap(NAMES.get(c,c))
JOY=dict(up='KP_Divide',down='KP_Multiply',left='KP_Subtract',right='KP_Add',fire='KP_Enter')
def hold(d,sec):
    ks=[JOY[x] for x in d.split('+')]
    for k in ks: kd(k)
    time.sleep(sec)
    for k in ks: ku(k)
    time.sleep(0.08)
_org=[]
def grab():
    from PIL import ImageGrab
    if not _org:
        g=sh('xwininfo','-id',win()).stdout.decode()
        v=lambda k: int(g.split(k+':')[1].split()[0])
        _org.extend([v('Absolute upper-left X'),v('Absolute upper-left Y')])
    x,y=_org
    return ImageGrab.grab(bbox=(x,y,x+720,y+544),xdisplay=':'+D).convert('RGB')
def black(p): return p[0]<60 and p[1]<60 and p[2]<60
def find_cursor():
    """centre of the black crosshair sprite, in screen pixels: the busiest black column and row"""
    import numpy as np
    m=(np.asarray(grab())[95:495,60:660].max(axis=2)<60)
    cols=m.sum(axis=0); rows=m.sum(axis=1)
    if cols.max()<12 or rows.max()<14: return None
    cx=np.nonzero(cols>=cols.max()*0.8)[0].mean(); cy=np.nonzero(rows>=rows.max()*0.8)[0].mean()
    return (int(cx/1.875), int(cy/2))
def find_box():
    """centre of the black box cursor (zoom, stamp, window, RLE): middle of the bounding box of the black pixels"""
    import numpy as np
    m=(np.asarray(grab())[95:495,60:660].max(axis=2)<60)
    ys,xs=np.nonzero(m)
    if len(xs)<10: return None
    return (int((xs.min()+xs.max())/2/1.875), int((ys.min()+ys.max())/4))
def boxgoto(X,Y):
    """bring the box cursor's centre within 3 pixels of X,Y (it need not be exact)"""
    rx=ry=60.0; last=None          # pixels per second of held joystick, learnt as we go; no keys are tapped (they leave zoom)
    for n in range(30):
        c=find_box()
        if c is None: warp(2); continue
        if last:
            (px,py,ax,sec)=last
            v=abs((c[0]-px) if ax=='x' else (c[1]-py))/sec
            if v and ax=='x': rx=v
            if v and ax=='y': ry=v
        dx,dy=X-c[0],Y-c[1]
        if abs(dx)<=5 and abs(dy)<=5: return c
        ax='x' if abs(dx)>5 else 'y'; d=dx if ax=='x' else dy
        sec=max(0.03,abs(d)/(rx if ax=='x' else ry)*0.7)
        hold(('right' if d>0 else 'left') if ax=='x' else ('down' if d>0 else 'up'), sec)
        last=(c[0],c[1],ax,sec); time.sleep(0.3)
    print('boxgoto stopped at',c)
def speed(s,state={}):
    if state.get('s')!=s: tap(str(s),hold=0.07,after=0.05); state['s']=s
def goto(X,Y):
    t0=time.time(); rate=20.0; tiny=0.04; c=find_cursor()
    for i in range(5):
        if c: break
        warp(3); c=find_cursor()
    if c is None: grab().save(W+'/shots/nocursor.png')
    for n in range(60):
        if c is None: raise SystemExit('cursor not found')
        dx,dy=X-c[0],Y-c[1]
        if dx==0 and dy==0:
            if os.environ.get('CADDEBUG'): print('goto',c,n,'moves',round(time.time()-t0,1),'s')
            return c
        both=abs(dx)>=12 and abs(dy)>=12
        ad=min(abs(dx),abs(dy)) if both else max(abs(dx),abs(dy))
        axis='x' if (abs(dx)<=abs(dy))==both else 'y'
        h='right' if dx>0 else 'left'; v='down' if dy>0 else 'up'
        dr=h+'+'+v if both else (h if axis=='x' else v)
        s=9 if ad>=36 else 6 if ad>=18 else 3 if ad>=9 else 2 if ad>=4 else 1
        speed(s)
        steps=ad//s
        dur=tiny if steps<=1 else max(tiny,(steps-0.5)/rate)
        hold(dr,dur)
        c2=find_cursor()
        moved=abs((c2[0]-c[0]) if axis=='x' else (c2[1]-c[1]))
        if steps>2 and moved: rate=max(5,min(80,(moved/s+0.3)/dur))
        if steps<=1:
            if moved==0: tiny=min(0.12,tiny*1.3)
            elif moved>s: tiny=max(0.012,tiny*0.7)
        c=c2
    raise SystemExit('goto failed at %s'%(c,))
def start(opts):
    disk=os.environ.get('CADDISK',W+'/cadv3.d64'); data=os.environ.get('CADDATA',W+'/data.d64')
    boot='boot'
    for o in list(opts):
        if o.startswith('boot='): boot=o[5:]; opts.remove(o); continue
        if o.startswith('data='): data=W+'/'+o[5:]; opts.remove(o)
        elif o.startswith('disk='): disk=W+'/'+o[5:]; opts.remove(o)
    if not os.path.exists('/tmp/.X11-unix/X'+D):
        for name,cmd in (('xvfb',['Xvfb',':'+D,'-screen','0','1024x768x24','-nolisten','tcp']),('openbox',['openbox'])):
            p=subprocess.Popen(cmd,stdout=open(W+'/%s.log'%name,'w'),stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True)
            open(W+'/%s.pid'%name,'w').write(str(p.pid)); time.sleep(1.5)
    open(W+'/vicerc','w').write('[Version]\nConfigVersion=3.9\n\n[C64SC]\nKeySetEnable=1\nKeySet1North=65455\nKeySet1South=65450\nKeySet1West=65453\nKeySet1East=65451\nKeySet1Fire=65421\nVICIIFilter=0\nVICIIGLFilter=0\nAspectMode=0\n')
    r=W+'/roms/'
    cmd=[TOOLS+'/sandbox','--display',D,W,'--','x64sc','-config',W+'/vicerc','+confirmonexit','-kernal',r+'kernal-901227-03.bin',
      '-basic',r+'basic-901226-01.bin','-chargen',r+'chargen-901225-01.bin','-dos1541',r+'dos1541-325302-01+901229-05.bin',
      '-drive8type','1541','-drive9type','1541','-drive8truedrive','-drive9truedrive','+sound',
      '-joydev2','2','-keyset','-9',data]+opts+['-autostart',disk+':'+boot]
    p=subprocess.Popen(cmd,stdout=open(W+'/vice.log','w'),stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True,cwd=W,env=dict(os.environ,LANG='C.UTF-8'))
    open(W+'/vice.pid','w').write(str(p.pid))
def warp(sec):
    for i in (0,1):
        kd('Alt_L'); tap('w'); ku('Alt_L')
        time.sleep(sec if i==0 else 0.5)
def command(k):
    if k.startswith('c-'): tap(k[2:],'Tab')
    elif len(k)==1 and k.isupper(): tap(k.lower(),'Shift_L')
    else: tap(NAMES.get(k,k))
    time.sleep(0.3); warp(1.5)
def saved():
    """wait for the 'Press a key' screen that ends a load or save"""
    for i in range(20):
        im=grab(); n=sum(1 for y in range(111,135) for x in range(60,240) if sum(im.getpixel((x,y)))>600)
        m=sum(1 for y in range(300,330) for x in range(60,660,3) if sum(im.getpixel((x,y)))>600)
        if 100<n and m==0: return
        warp(2.0)
    print('WARNING: no "Press a key" screen')
def focus():
    w=win()
    if w: sh('xdotool','windowactivate','--sync',w); sh('xdotool','windowfocus',w)
def quickload():
    kd('Alt_L'); tap('F10'); ku('Alt_L'); time.sleep(2)   # VICE quickload snapshot
    for d in sh('xdotool','search','--name','VICE Error').stdout.split():   # the sound warning that a snapshot brings up
        sh('xdotool','windowactivate','--sync',d.decode()); tap('Return',after=0.8)
    focus()
focus()
for a in sys.argv[1:]:
    op,_,arg=a.partition(':')
    if op=='start': start(arg.split()); time.sleep(3); focus()
    elif op=='boot': time.sleep(8); warp(14); time.sleep(1); tap('Return'); warp(8); tap('y'); warp(10)
    elif op=='quit': kd('Alt_L'); time.sleep(.1); tap('q'); ku('Alt_L'); time.sleep(3)
    elif op=='k': tap(arg)
    elif op=='S': tap(arg,'Shift_L')
    elif op=='c': tap(arg,'Tab')
    elif op=='t': typ(arg)
    elif op=='cr': tap('Return')
    elif op=='g': goto(*map(int,arg.split(',')))
    elif op=='p': goto(*map(int,arg.split(','))); tap('KP_Enter',hold=0.25,after=0.6)
    elif op=='f': tap('KP_Enter',hold=0.25,after=0.6)
    elif op=='h': d,s=arg.split(':'); hold(d,float(s))
    elif op=='w': time.sleep(float(arg))
    elif op=='warp': kd('Alt_L'); tap('w'); ku('Alt_L'); time.sleep(.3)
    elif op=='cur': print(find_cursor())
    elif op=='bg': boxgoto(*map(int,arg.split(',')))
    elif op=='qs': kd('Alt_L'); tap('F11'); ku('Alt_L'); time.sleep(2)   # VICE quicksave snapshot
    elif op=='ql': quickload()
    elif op=='bm':
        from PIL import Image
        im=grab(); o=Image.new('L',(320,200),0)
        for y in range(200):
            for x in range(320):
                if sum(im.getpixel((int(60+(x+0.5)*1.875),96+2*y)))>600: o.putpixel((x,y),255)
        o.save(W+'/shots/%s.bm.png'%arg)
    elif op=='cmd': command(arg)
    elif op=='ww': warp(float(arg))
    elif op=='clr': tap('Home','Shift_L',after=1.0)
    elif op=='save':
        kind,name=arg.split(':')
        command(dict(hr='c-w',dd='c-s',jj='c-b')[kind]); typ(name); tap('Return'); warp(6.0); saved(); grab().save(W+'/shots/save_%s.png'%name)
    elif op=='load':
        kind,name=arg.split(':')
        command(dict(hr='c-r',dd='c-l',jj='c-a',rle='c-e')[kind]); 
        if kind=='rle': warp(3); tap('KP_Enter',hold=0.25,after=1.0); warp(2)
        typ(name); tap('Return'); warp(6.0); saved(); tap('space'); warp(3); command('b'); warp(2); grab().save(W+'/shots/re_%s_%s.png'%(kind,name))
    elif op=='s': grab().save(W+'/shots/%s.png'%arg)

