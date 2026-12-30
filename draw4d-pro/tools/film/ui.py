"""Drive Draw4D-Pro in FS-UAE and keep a log of clean stills for the edit. Positions are pointer tip positions."""
import os, subprocess, sys, time, json
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=os.environ.get('DISP',':321'); os.environ['DISPLAY']=D
from PIL import Image, ImageGrab, ImageChops
BOX=(50,24,973,744); PARK=(960,740)
KEYS=dict(zip(' `-=[]\\;\',./','space grave minus equal bracketleft bracketright backslash semicolon apostrophe comma period slash'.split()))
SHIFT=dict(zip('~!@#$%^&*()_+{}|:"<>?','`1234567890-=[]\\;\',./'))
LOG=None; EV=[]; N=0; HOLD=.16
def x(*a): subprocess.run(['xdotool',*map(str,a)],check=True,timeout=60)
def grab(): return ImageGrab.grab(bbox=BOX,xdisplay=D).convert('RGB')
def mv(p): x('mousemove',round(p[0])+7,round(p[1])+2)
def park(): mv(PARK)
def stable(limit=40,gap=.3,need=2):
    t=time.time(); last=grab(); same=0
    while time.time()-t<limit and same<need:
        time.sleep(gap); c=grab(); same=same+1 if not ImageChops.difference(c,last).getbbox() else 0; last=c
    return last
def save(im):
    global N
    N+=1; f='s%04d.png'%N; im.save(f'{LOG}/{f}'); return f
def ev(k,**a):
    if LOG: EV.append(dict(k=k,**a)); json.dump(EV,open(LOG+'/ev.json','w'),indent=0)
def cue(n): ev('cue',name=n)
def rec(d):
    global LOG,EV,N
    os.makedirs(d,exist_ok=True); LOG=d; EV=[]; N=0; park(); time.sleep(.4); ev('still',im=save(stable()))
def still():
    park(); time.sleep(.25); im=stable()
    if LOG: ev('still',im=save(im))
    return im
def click(px,py,b=1,wait=.3):
    mv((px,py)); time.sleep(.35)
    if LOG: a=save(stable(3,.1,1))
    x('mousedown',b); time.sleep(HOLD); x('mouseup',b); time.sleep(wait)
    if LOG:
        ev('click',p=[px,py],b=b,ptr=a); still()
def slide(b,pts,n=12,hold=.3,settle=.14):
    """press b at pts[0], go through pts with n steps a leg, release; raw stills on the way"""
    mv(pts[0]); time.sleep(.35)
    a=save(stable(3,.1,1)) if LOG else None
    x('mousedown',b); time.sleep(hold); fr=[]
    if LOG: fr.append([list(pts[0]),save(grab())])
    for p,q in zip(pts,pts[1:]):
        for i in range(1,n+1):
            r=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); mv(r); time.sleep(settle)
            if LOG: fr.append([list(r),save(grab())])
    time.sleep(.3); x('mouseup',b); time.sleep(.3)
    if LOG: ev('slide',b=b,ptr=a,fr=fr); still()
def menu(tx,ix,iy):
    n=max(3,int((iy-48)/10.7)) if LOG else 4
    slide(3,[(tx,48),(ix,64),(ix,iy)] ,n) if not LOG else _menu(tx,ix,iy,n)
def _menu(tx,ix,iy,n): slide(3,[(tx,48),(ix,iy)],n)
def key(k,sh=False,show=True):
    if sh: x('keydown','Shift_L'); time.sleep(.04)
    x('keydown',k); time.sleep(.09); x('keyup',k)
    if sh: x('keyup','Shift_L')
    time.sleep(.08)
def press(k):
    key(k); time.sleep(.3)
    if LOG: ev('key',key=k); still()
def field(px,py,t,ret=True):
    """click a field, empty it, type t"""
    click(px,py)
    for _ in range(7): key('BackSpace')
    for _ in range(7): key('Delete')
    if LOG: time.sleep(.2); ev('erase',im=save(stable(5,.15,1)))
    fr=[]
    for c in str(t):
        s=c in SHIFT or c.isupper(); c=SHIFT.get(c,c).lower(); key(KEYS.get(c,c),s)
        if LOG: time.sleep(.12); fr.append(save(grab()))
    if LOG and fr: time.sleep(.2); fr[-1]=save(stable(5,.15,1)); ev('type',text=str(t),fr=fr)
    if ret:
        key('Return'); time.sleep(.2)
        if LOG: ev('still',im=save(stable(6,.2,1)))
def shot(n): park(); time.sleep(.3); im=stable(); im.save(f'{W}/amiga/shots/{n}.png'); return im
def raw(n): grab().save(f'{W}/amiga/shots/{n}.png')
# ---- Draw4D-Pro -----
BASE=None
def base():
    global BASE
    park(); time.sleep(.3); BASE=stable()
def corner(which='right'):
    """screen position of an extreme point of what is new since base()"""
    im=stable(); d=ImageChops.difference(im,BASE).convert('L').crop((36,40,778,548)); b=d.getbbox(); px=d.load()
    pts=[(i,j) for j in range(b[1],b[3]) for i in range(b[0],b[2]) if px[i,j]]
    f={'right':lambda p:(-p[0],p[1]),'left':lambda p:(p[0],p[1]),'top':lambda p:(p[1],p[0]),'bottom':lambda p:(-p[1],p[0])}[which]
    p=min(pts,key=f); return p[0]+36+50+1,p[1]+40+24+1
def fields(x0,ys,vals,ret=True):
    """fields one under another; only those that are not None"""
    for y,v in zip(ys,vals):
        if v is not None: field(x0,y,v)
AX={'x':(849,116),'y':(887,116),'z':(925,116)}
def arc(axis,r,cx,cy,cz,seg=None,first=True):
    click(*AX[axis]); base(); menu(225,260,86.5); time.sleep(.4)
    click(492,359); field(612,213,r); click(598,479)
    fields(558,(290,307,324,342),(seg,cx,cy,cz)); click(563,382); time.sleep(.4)
def rect(lx,ly,lz,cx,cy,cz):
    base(); menu(225,260,97); time.sleep(.4)
    fields(RX,RY,(lx,ly,lz,cx,cy,cz)); click(543,395); time.sleep(.4)
def pick(which='right'): click(*corner(which))
def paint(r,g,b):
    menu(225,260,76); time.sleep(.4); fields(665,(250,266,282),(r,g,b)); click(662,405); time.sleep(.3)
def exset(ox,oy,oz,fx=None,fy=None,fz=None):
    click(861,438,3); time.sleep(.4); fields(541,(205,222,240,257,274,292),(ox,oy,oz,fx,fy,fz)); click(556,402); time.sleep(.3)
def extrude():
    click(861,438); slide(1,[(300,480),(360,450)],8); click(360,450,3); time.sleep(.5)
def view(a,b,c):
    click(915,160,3); time.sleep(.4); fields(548,(297,316,334),(a,b,c)); click(558,359); time.sleep(.5)
RX=544;RY=(208,225,243,260,277,295)
def new():
    menu(150,130,65); time.sleep(.6); click(125,102); time.sleep(.8); press('space')
def extrude():
    click(861,438); time.sleep(.3); click(360,450,3); time.sleep(.5)
def clset(*o):
    click(861,498,3); time.sleep(.4); fields(534,(297,314,333),o); click(565,357)
def clone(): click(861,498); time.sleep(.5)
def esc(): press('Escape')
def selall(): menu(225,260,108)
def isreq():
    c=grab().crop((190,70,230,84)); return sum(c.convert('L').getdata())/ (40*14) < 95
def chk(n=''):
    if isreq(): raw('ERR'); sys.exit('requester up at '+n)

def opens(f,*a,**k):
    """do f until the screen has changed (a dialog has opened or closed)"""
    global N
    for t in range(4):
        park(); time.sleep(.2); b=stable(8); n0=len(EV); f(*a,**k); t0=time.time()
        while time.time()-t0<4:
            park(); time.sleep(.15); d=ImageChops.difference(grab(),b).getbbox()
            if d and (d[2]-d[0])*(d[3]-d[1])>400: time.sleep(.3); return
        del EV[n0:]; print('again',a)
    raw('ERR'); sys.exit('no change after %s %s'%(f.__name__,a))
def M(*a): opens(menu,*a)
def C(*a): opens(click,*a)
def arc(axis,r,cx,cy,cz,seg=None):
    click(*AX[axis]); base(); M(225,260,86.5); C(492,359); field(612,213,r); C(598,479)
    fields(558,(290,307,324,342),(seg,cx,cy,cz)); C(563,382); chk('arc')
def rect(lx,ly,lz,cx,cy,cz):
    base(); M(225,260,97); fields(RX,RY,(lx,ly,lz,cx,cy,cz)); C(551,395); chk('rect')
def pick(which='right'): click(*corner(which)); chk('pick')
def paint(r,g,b):
    M(225,260,76); chk('paint'); fields(665,(250,266,282),(r,g,b)); C(662,405)
def exset(ox,oy,oz,fx=None,fy=None,fz=None):
    C(861,438,3); fields(541,(205,222,240,257,274,292),(ox,oy,oz,fx,fy,fz)); C(556,402)
def extrude():
    C(861,438); chk('extrude'); click(360,450,3); time.sleep(.5)
def view(a,b,c):
    C(915,160,3); fields(548,(297,316,334),(a,b,c)); C(558,359)
def clset(*o):
    C(861,498,3); fields(534,(297,314,333),o); C(565,357)
def new():
    if isreq(): C(125,102)
    M(150,130,65)
    if isreq(): C(125,102)
    time.sleep(1); press('space'); time.sleep(1); chk('new')
    im=grab().crop((740,40,833,60))
def light():
    M(400,430,97); chk('light'); C(678,377)
def part(a,col,ex,side='right'):
    exset(*ex); (arc if isinstance(a[0],str) else rect)(*a); pick(side); paint(*col); extrude()
def render(): M(225,260,269); time.sleep(3)
def fields(x0,ys,vals,ret=True):
    follow=False; time.sleep(.3)
    for y,v in zip(ys,vals):
        if v is None: follow=False; continue
        if not follow: click(x0,y)
        put(v); follow=True
FLD=None
def cur():
    """left edge of the blue cursor in the field being typed, or None"""
    x0,y=FLD; im=grab().crop((x0-50-90,y-24-6,x0-50+90,y-24+7)); W=im.width
    xs=[i%W for i,(r,g,b) in enumerate(im.getdata()) if b>200 and g>140 and r<60]
    return min(xs) if len(xs)>8 else None
def put(v,n=7):
    v=str(v); num=v.lstrip('-').isdigit() and FLD is not None and FLD[0]!=354
    for t in range(4):
        n0=len(EV)
        for k in ['BackSpace']*n+['Delete']*n: key(k)
        fr=[]; time.sleep(.3); stable(5,.15,1); c0=cur() if num else None
        if LOG: ev('erase',im=save(grab()))
        for c in v:
            s=c in SHIFT or c.isupper(); c=SHIFT.get(c,c).lower(); key(KEYS.get(c,c),s)
            if LOG: time.sleep(.12); fr.append(save(grab()))
        time.sleep(.3); im=stable(5,.15,1)
        if LOG and fr: fr[-1]=save(im); ev('type',text=v,fr=fr)
        if not num: break
        c1=cur(); got=None if c0 is None or c1 is None else (c1-c0)/13.3
        if got is not None and abs(got-len(v))<.45: print('  typed',v,round(got,2),flush=True); break
        del EV[n0:]; print('retype',v,c0,c1,flush=True)
    else: raw('ERR'); sys.exit('typing '+v)
    key('Return'); time.sleep(.3)
    if LOG: ev('still',im=save(stable(6,.15,1)))
def watch(sec,name='watch'):
    """what the screen shows for sec seconds, equal pictures left out"""
    t=time.time(); last=None; fr=[]
    while time.time()-t<sec:
        g=grab()
        if last is None or ImageChops.difference(g,last).getbbox():
            fr.append([round(time.time()-t,2),save(g)]); last=g
        time.sleep(.05)
    ev(name,fr=fr)
def active(x0,y):
    c=grab().crop((x0-50-55,y-24-6,x0-50+45,y-24+7)); return sum(1 for r,g,b in c.getdata() if b>200 and g>140 and r<60)>8
def fields(x0,ys,vals,ret=True):
    global FLD
    follow=False; time.sleep(.3)
    for y,v in zip(ys,vals):
        if v is None: follow=False; continue
        if follow and not active(x0,y): time.sleep(.7); follow=active(x0,y)
        if not follow:
            for t in range(6):
                n0=len(EV); click(x0,y); park(); time.sleep(.2)
                if active(x0,y): break
                del EV[n0:]; print('field again',x0,y)
            else: raw('ERR'); sys.exit('field %s %s'%(x0,y))
        if not active(x0,y): raw('ERR'); sys.exit('field lost %s %s'%(x0,y))
        FLD=(x0,y); put(v); follow=True
def axis(a):
    X,Y=AX[a]
    for t in range(6):
        n0=len(EV); click(X,Y); park(); time.sleep(.2)
        c=grab().crop((X-50-9,64,X-50+9,76))
        if sum(1 for r,g,b in c.getdata() if r>180 and g<60)>8: return
        del EV[n0:]
    sys.exit('axis')
def opens(f,*a,**k):
    for t in range(4):
        park(); time.sleep(.2); b=stable(8); n0=len(EV); f(*a,**k); t0=time.time()
        while time.time()-t0<4:
            park(); time.sleep(.15); d=ImageChops.difference(grab(),b).getbbox()
            if d and (d[2]-d[0])*(d[3]-d[1])>150: time.sleep(.3); return
        del EV[n0:]; print('again',a)
    raw('ERR'); sys.exit('no change after %s %s'%(f.__name__,a))
def arc(a,r,cx,cy,cz):
    axis(a); base(); M(225,260,86.5); C(492,359); fields(612,(213,),(r,)); C(598,479)
    fields(558,(307,324,342),(cx,cy,cz)); C(563,382); chk('arc')
def pick(which='right'): C(*corner(which)); chk('pick')
def clone(): C(861,498); chk('clone')
def selall(): M(225,260,108); chk('sel')

def rect(lx,ly,lz,cx,cy,cz):
    base(); M(225,260,97); fields(RX,RY[:3],(lx,None if ly==0 else ly,lz)); fields(RX,RY[3:],(cx,cy,cz)); C(551,395); chk('rect')

# ---- checks: selected shapes are drawn white, so count white in the drawing
W0=None
def white():
    park(); time.sleep(.2); c=stable(6,.2,2).crop((36,40,778,548))
    return sum(1 for r,g,b in c.getdata() if r>220 and g>220 and b>220)
def esc():
    """deselect; again until nothing is left white"""
    for t in range(6):
        if white()<=W0+12: return
        n0=len(EV); press('Escape'); time.sleep(.4)
        if white()<=W0+12: return
        del EV[n0:]; print('escape again',white(),W0,flush=True)
    raw('ERR'); sys.exit('still selected')
def pick(which='right'):
    for t in range(5):
        n0=len(EV); C(*corner(which)); chk('pick')
        w=white()
        if w>W0+15: print('  picked',w-W0,flush=True); return
        del EV[n0:]; print('pick again',w,W0,flush=True)
    raw('ERR'); sys.exit('pick')
def drawn(): return grab().crop((36,40,778,548))
def extrude():
    park(); time.sleep(.2); b=stable(8)
    C(861,438); chk('extrude'); click(360,450,3); time.sleep(.8)
    d=ImageChops.difference(stable(8).crop((36,40,778,548)),b.crop((36,40,778,548))).convert('L').point(lambda v:255 if v>40 else 0)
    n=sum(1 for v in d.getdata() if v); print('  extruded',n,flush=True)
    if n<60: raw('ERR'); sys.exit('extrude did nothing')
def arc(a,r,cx,cy,cz):
    esc(); axis(a); base(); M(225,260,86.5); C(492,359); fields(612,(213,),(r,)); C(598,479)
    fields(558,(307,324,342),(cx,cy,cz)); C(563,382); chk('arc')
def rect(lx,ly,lz,cx,cy,cz):
    esc(); base(); M(225,260,97); fields(RX,RY[:3],(lx,None if ly==0 else ly,lz)); fields(RX,RY[3:],(cx,cy,cz)); C(551,395); chk('rect')

# ---- selected = white pixels that the empty view (axis only) doesn't have
AXM=None
def mask(im): return set(i for i,(r,g,b) in enumerate(im.getdata()) if r>220 and g>220 and b>220)
def white(bbox=False):
    global AXM
    if AXM is None: AXM=mask(Image.open(os.path.dirname(LOG)+'/01/s0001.png').convert('RGB').crop((36,40,778,548)))
    park(); time.sleep(.2); new=mask(stable(8,.25,2).crop((36,40,778,548)))-AXM
    if bbox:
        xs=[i%742 for i in new]; ys=[i//742 for i in new]
        return len(new),(max(xs)-min(xs),max(ys)-min(ys)) if new else (0,0)
    return len(new)
def esc():
    for t in range(6):
        if white()<=10: return
        n0=len(EV); press('Escape'); time.sleep(.6)
        if white()<=10: return
        del EV[n0:]; print('escape again',white(),flush=True)
    raw('ERR'); sys.exit('still selected')
def pick(which='right',at=None,small=False):
    n0=len(EV); p=at or corner(which); C(*p); chk('pick'); n,size=white(True)
    print('  picked',n,size,p,flush=True)
    if n<6 or (small and max(size)>400): raw('ERR'); sys.exit('pick')
def base():
    global BASE
    park(); time.sleep(.6); BASE=stable(20,.4,3)

# ---- the new shape = black where nothing has been black before (a redraw restores old lines, those don't count)
EVER=set()
def dark(im): return set(i for i,(r,g,b) in enumerate(im.crop((36,40,778,548)).getdata()) if r<60 and g<60 and b<60)
def base():
    global BASE
    park(); time.sleep(.6); BASE=stable(20,.4,3); EVER.update(dark(BASE))
def corner(which='right'):
    im=stable(); d=dark(im); new=d-EVER; EVER.update(d)
    pts=[(i%742,i//742) for i in new]
    f={'right':lambda p:(-p[0],p[1]),'left':lambda p:(p[0],p[1]),'top':lambda p:(p[1],p[0]),'bottom':lambda p:(-p[1],p[0])}[which]
    p=min(pts,key=f); return p[0]+36+50+1,p[1]+40+24+1
