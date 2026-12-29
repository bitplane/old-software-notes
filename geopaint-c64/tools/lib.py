# helpers: import inside the box.  Coordinates are C64 screen pixels (320x200).
import os, subprocess, socket, time, io, re, sys
from PIL import Image
W=os.path.expanduser('~/work/geopaint-c64'); env=dict(os.environ, DISPLAY=':154')
def mon(*cmds):
    s=socket.socket(socket.AF_UNIX); s.connect(W+'/ex/mon.sock'); s.sendall('\n'.join(cmds).encode())
    s.shutdown(socket.SHUT_WR); out=b''
    while True:
        d=s.recv(65536)
        if not d: break
        out+=d
    s.close(); return out.decode(errors='replace')
def win():
    return subprocess.check_output(['xdotool','search','--name',r'VICE \(C64SC\)'],env=env,text=True).split()[0]
def focus(): subprocess.run(['xdotool','windowfocus',win()],env=env,stderr=subprocess.DEVNULL)
def key(*ks,d=.15,after=.2):
    for k in ks: subprocess.run(['xdotool','keydown',k],env=env)
    time.sleep(d)
    for k in reversed(ks): subprocess.run(['xdotool','keyup',k],env=env)
    time.sleep(after)
def warp(): key('Alt_L','w',d=.05,after=.3)
def at(sx,sy):
    """put the GEOS pointer at screenshot pixel sx,sy by writing mouseXPos/mouseYPos"""
    atc(int((sx-60)/1.875+.5),int((sy-95)//2))
def atc(x,y):
    """same in C64 screen pixels (320x200)"""
    mon('> 003a %02x %02x %02x'%(x&255,x>>8,y)); time.sleep(.2)
def nudge(x,y):
    """a short joystick tap makes geoPaint notice where the pointer now is"""
    at(x,y); key('KP_Add',d=.05,after=.15); at(x,y)
def click(x=None,y=None,d=.25,w=.6):
    if x is not None: nudge(x,y)
    key('KP_Enter',d=d,after=w)
def dclick(x,y,w=1):
    at(x,y); key('KP_Enter',d=.1,after=.15); key('KP_Enter',d=.08,after=w)
def shot(name):
    png=subprocess.check_output(['import','-window',win(),'-crop','720x544+0+0','png:-'],env=env)
    im=Image.open(io.BytesIO(png)).convert('RGB'); im.save(W+'/ex/%s.png'%name); return im
def scr(name,scale=2):
    """320x200 screen area only"""
    im=shot(name).crop((60,95,660,495)); im.resize((320*scale,200*scale),Image.NEAREST).save(W+'/ex/%s.png'%name); return im
def typ(s):
    names={' ':'space','.':'period',',':'comma','-':'minus',':':'colon','/':'slash'}
    for c in s:
        if c.isupper(): key('Shift_L',c.lower(),d=.12,after=.15)
        else: key(names.get(c,c),d=.12,after=.15)
def attach(path,unit): mon('attach "%s" %d'%(path.replace(W,W),unit))

def sheet(name,parts,cols=2):
    ims=[p for p in parts]; w=max(i.width for i in ims); h=max(i.height for i in ims)
    c=Image.new('RGB',((w+6)*cols,(h+6)*((len(ims)+cols-1)//cols)),'red')
    for n,i in enumerate(ims): c.paste(i,((n%cols)*(w+6),(n//cols)*(h+6)))
    c.save(W+'/ex/%s.png'%name)
def menu_open(x): click(x,107,w=1.5)
def item(x,y,w=1.5):
    for yy in range(125,y,16): at(x,yy)
    click(x,y,w=w)
def drag(x,y,tx,ty,wait=30):
    """GEOS drag: click selects, second click picks up the ghost, third drops"""
    click(x,y,w=2); click(w=1.5); at(tx,ty); time.sleep(.5); click(w=1); warp(); time.sleep(wait/6); warp(); time.sleep(2)
def tool(n): 
    xy={'move':(90,142),'box':(120,142),'fill':(90,174),'spray':(120,174),'ruler':(90,206),'line':(120,206),
        't4l':(90,238),'t4r':(120,238),'t5l':(90,270),'text':(120,270),'rect':(90,302),'frect':(120,302),
        'ell':(90,334),'fell':(120,334),'color':(105,367),'undo':(105,398),'pattern':(105,455)}[n]
    click(*xy,w=1.5)
def two(a,b,w=1.5): click(*a,w=.8); click(*b,w=w)
def stroke(pts,step=4):
    """pen down at first point, glide through the others, pen up"""
    click(*pts[0],w=.5); x,y=pts[0]
    for tx,ty in pts[1:]:
        n=max(1,int(max(abs(tx-x),abs(ty-y))/step))
        for i in range(1,n+1):
            at(x+(tx-x)*i/n,y+(ty-y)*i/n)
        x,y=tx,ty
    click(w=.8)
def panel(): return shot('p').crop((145,418,650,495))
def fmenu(mx,y,w=4):
    """open the menu at screenshot x=mx and pick the item at screenshot y"""
    at(mx,107); key('KP_Add',d=.05,after=.15); at(mx,107); key('KP_Enter',d=.25,after=2)
    for yy in range(125,y,16): at(mx+5,yy)
    at(mx+5,y); key('KP_Enter',d=.25,after=w)
MENU={'geos':85,'file':131,'edit':171,'options':230,'fonts':293}
