"""cad.py - names for the parts of CAD-3D 1.0 on the 640x400 black and white screen. Uses h.py.
Every step that makes the program work ends with idle(), which waits until the pointer is an arrow again."""
import sys,time
from h import *
MENU=dict(Desk=40,File=88,Modes=140,Views=196,Light=252,Generate=320,Join=384,Objects=440)
ROWS=dict(File='New Load SaveAll SaveGroup Merge Printout - SavePic - StartAni Record StopAni - Degas Colr Neo - Quit'.split(),
 Modes='Wire Hidden Solid Outlined - Colors - 7 14 - White Black - All Edges'.split(),
 Views='Top Bottom Right Left Front Back - Updates - Super Look'.split(),Light='A B C Ambient'.split(),
 Generate='Spin Extrude - Sphere1 Sphere2 Sphere3 Torus Cube Wedge'.split(),Join='Join Info'.split(),
 Objects='Select Delete - One All - Omni Vertical Horizontal - Home - Universe Group - Rotate Scale - Reshade'.split(),
 Desk=['About'])
YS=1     # 1 on the 400-line screen, .5 on the 200-line one
def grab(x,y,w,h): return subprocess.run(['import','-display',DISP,'-window','root','-crop',f'{w}x{h}+{x}+{y}','+repage','-depth','8','gray:-'],capture_output=True).stdout
def idle(limit=120,make=False):
    """waits for the arrow; the pointer goes to the empty end of the menu bar"""
    f=D+'/arrow.raw'; move(600,60); move(600,2); time.sleep(.4)
    if make: open(f,'wb').write(grab(592,1,24,16)); return
    a=open(f,'rb').read(); t=time.time(); ok=0; k=0
    while time.time()-t<limit:
        ok=ok+1 if grab(592,1,24,16)==a else 0
        if ok==3: return time.time()-t
        if time.time()-t>25*(1+k): k+=1; home(); move(4,60); move(600,60); move(600,2); time.sleep(.3)     # in case the pointer's place was lost
        time.sleep(.15)
    shot('stuck'); sys.exit('still busy after %d s'%limit)
def menu(m,item,mod=None,wait=True):
    x=MENU[m]; move(x,60); move(x,10); time.sleep(.5); move(x+12,28+16*ROWS[m].index(item)); time.sleep(.1)
    if mod: raw(mod,1); time.sleep(.1)
    press()
    if mod: time.sleep(.6); raw(mod,0)
    time.sleep(.5)
    if wait: idle()
def click(x,y,w=.4,b=1): move(x,y); press(b); time.sleep(w)
def alt(k,w=1): key('Alt_L+'+k); time.sleep(w)
def tap(k,n=1):
    for i in range(n): key(k); time.sleep(.35)
def win(n): key(str(n)); time.sleep(.6); idle()
CX,CY=309,219
def pts(*p,w=.35):
    """points in the spin or extrude tool, in screen pixels from the middle, y up"""
    for x,y in p: move(CX+x,CY-y); time.sleep(.1); press(); time.sleep(w)
def name(n,shade=None,col=None):
    """fills in the box for name and shade"""
    if shade: click(188+32*shade,185)
    if col: click(272 if col==1 else 368,217)
    for i in range(8): key('BackSpace')
    typ(n); key('Return'); time.sleep(.4); idle()
def fsel(n):
    """types a file name into the file box, which is open"""
    for i in range(12): key('BackSpace')
    typ(n); key('Return'); time.sleep(.8); idle()
def saveall(n): menu('File','SaveAll'); fsel(n)
def new(): menu('File','New'); click(355,247,.5); idle()
def load(n,empty=False):
    """empty: nothing is in memory, so the notice about New doesn't come"""
    menu('File','Load')
    if not empty: click(355,247,.8); idle()
    fsel(n)
def light(which,strength=None,tb=None,lr=None,fb=None):
    """opens the box of light A, B or C and clicks; tb, lr, fb: 0 to 2, top to bottom of each column"""
    menu('Light',which)
    if strength is not None: click(207+32*strength,185 if which!='Ambient' else 217)
    for x,v in ((224,tb),(320,lr),(416,fb)):
        if v is not None: click(x,217+16*v)
    key('Return'); time.sleep(.4); idle()
def switch(which): menu('Light',which,'Shift_L')
def gen(what,n,**k): menu('Generate',what); name(n,**k)
def snap():
    """turns the grid's snap on; to be done once"""
    menu('Generate','Extrude'); alt('s'); alt('a'); idle()
def extrude(n,*p,seg=None,**k):
    """draws an outline in the extrude tool (pixels from the middle, 10 to a unit, clockwise) and makes the object; seg: (wanted, now)"""
    menu('Generate','Extrude'); alt('r',1)
    if seg: segs(*seg)
    pts(*p); shot('tool'); alt('d',2); name(n,**k)
def spin(n,*p,seg=None,connect=None,**k):
    menu('Generate','Spin'); alt('r',1)
    if connect: alt('c')
    if seg: segs(*seg)
    pts(*p); shot('tool'); alt('d',2); name(n,**k)
def segs(n,now):
    """sets the number of segments in the spin or extrude tool: shift+arrow is ten, arrow is one"""
    d=n-now; k='Right' if d>0 else 'Left'; tap('Shift_L+'+k,abs(d)//10); tap(k,abs(d)%10)
def tick(x,y,n=1):
    """short presses, so that each counts once"""
    move(x,y)
    for i in range(n): press(1,.03); time.sleep(.35)
_r=[0]
def value():
    """reads the three digits in the rotate or scale box"""
    import json
    d=json.load(open(D+'/digits0.json')); v=0
    for i in range(3): v=v*10+d.index(grab(276+8*i,274,8,15).hex())
    g=grab(268,274,8,15); return -v if any(b<128 for b in g) else v
def _slide(k,v):
    """clicks until the box shows v; it starts from what it showed last time"""
    for i in range(200):
        n=v-value()
        if not n: break
        b=value()
        if abs(n)>=10: tick(391 if n>0 else 250,248)
        else: tick(404 if n>0 else 236,248)
        if value()==b: tick(404 if n>0 else 236,248)
    else: sys.exit('the box will not go to '+str(v))
    _r[0]+=1; shot(f'rot{_r[0]}'); key('Return'); time.sleep(.5); idle()
def rotate(w,deg):
    """rotates by the dialog, about the axis of window w (2 top, 3 right, 4 front); clockwise is plus"""
    win(w); menu('Objects','Rotate'); _slide('rot',deg)
def scale(pc):
    """scales by the dialog; 60 to 130 is safe, further out the slider's thumb is under the clicks"""
    menu('Objects','Scale'); _slide('size',pc)
def slot(i): return 200+72*(i%4),145+16*(i//4)
def boxup():
    """whether the box with the bar of a join is on the screen: no line of a window at its lower left"""
    b=grab(188,246,26,38); return min(b)>200
def joinwait(limit=1200):
    t=time.time(); n=0
    while not boxup() and time.time()-t<12: time.sleep(.2)     # it takes some seconds to appear at 8 MHz
    while time.time()-t<limit:
        n=0 if boxup() else n+1
        if n==5: idle(); return time.time()-t
        time.sleep(.3)
    sys.exit('the join goes on and on')
def join(a,b,op,n,s=None,fresh=True):
    """a, b: places in the list, from 0; op Add Subtract And Stamp. The two leave the list and the result comes first"""
    menu('Join','Join'); click(*slot(a)); click(*slot(b)); click(dict(Add=212,Subtract=284,And=356,Stamp=428)[op],273); typ(n)
    if s: shot(s)
    key('Return'); time.sleep(1.5); t=joinwait(); shot('joined'); return t
def select(*i,box='Select',shotname=None):
    """leaves only the given places of the list chosen"""
    menu('Objects',box)
    if box=='Select': click(364,261)
    for k in i: click(slot(k)[0],slot(k)[1]+16)
    if shotname: shot(shotname)
    key('Return'); time.sleep(.6); idle()
def drag(x1,y1,x2,y2,s=None):
    move(x1,y1); btn(1,1); time.sleep(.5); move(x2,y2,t=.8); time.sleep(.3)
    if s: shot(s)
    btn(1,0); time.sleep(.5); idle()
def toggle():
    """the box at the left of the window's title: zoom or turning, sizing or turning; done again if the line under the title stays as it is"""
    a=_line()
    for i in range(3):
        key('Escape'); time.sleep(.7); idle()
        if _line()!=a: return
def _line(): return grab(2,46,60,20)
def view(h=0,v=0,zoom=0,persp=0):
    """turns the camera by so many tens and changes zoom and perspective by so many tens; the camera window shows zoom and perspective before and after"""
    win(1)
    for a,b,esc in ((zoom,persp,0),(h,v,1)):
        if not(a or b): continue
        if esc: toggle()
        tap('Shift_L+'+('Right' if a>0 else 'Left'),abs(a)); tap('Shift_L+'+('Up' if b>0 else 'Down'),abs(b)); idle(); shot('view'); click(20,100); idle()
        if esc: toggle()
def superview(s,wait=60):
    """draws the full-screen picture, takes it and goes back"""
    menu('Views','Super',wait=False); t=time.time(); a=b''
    while time.time()-t<wait:
        time.sleep(1.5); b=grab(0,0,640,400)
        if a==b: break
        a=b
    shot(s); press(); time.sleep(1.5); home(); move(4,60); idle()
def upd():
    """makes all four windows follow; the camera does already"""
    menu('Views','Updates'); [click(320,y,.3) for y in (193,225,257)]; key('Return'); time.sleep(.5); idle()
def record(s=None):
    """draws a picture of the camera window into the animation; it stays on until a click"""
    menu('File','Record',wait=False); time.sleep(4)
    if s: shot(s)
    press(); time.sleep(1.5); home(); move(4,60); idle()
