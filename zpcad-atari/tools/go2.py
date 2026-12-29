# go.py - closed-loop pointer for ZPCAD in Hatari.
# Atari pointer = X pointer (window coordinates) + an offset that only changes when the Atari pointer hits a screen edge
# or the program moves it. The offset is measured by nudging the pointer and comparing two screen grabs.
# go.py STEP...  STEP = X,Y (go + left click) | rX,Y (right click) | mX,Y (move) | dX,Y (double click) | dr X,Y
#                       k:KEY | t:TEXT | w:SEC | s:NAME (screen to shots/NAME.png)
import sys,os,io,time,subprocess
exec(open(sys.path[0]+'/drive.py').read().split("if __name__")[0])
from PIL import Image, ImageChops
def grab():
    r=subprocess.run(['import','-display',DISP,'-window','root','-crop','640x400+100+100','+repage','png:-'],capture_output=True,check=True).stdout
    return Image.open(io.BytesIO(r)).convert('L')
def xw(x,y):
    T.XTestFakeMotionEvent(d,-1,100+x,100+y,0); X.XFlush(d); save(x,y)
def here(): return tuple(int(v) for v in pos())
def slide(x,y):
    x0,y0=here(); n=max(1,int(max(abs(x-x0),abs(y-y0))//6))
    for i in range(1,n+1): xw(round(x0+(x-x0)*i/n),round(y0+(y-y0)*i/n)); time.sleep(.012)
    time.sleep(.15)
def sweep():
    # both corners, so that the offset becomes zero
    for p in ((639,399),(1,1),(639,399),(320,200)): slide(*p); time.sleep(.1)
def locate():
    x0,y0=here()
    for nx,ny in ((8,0),(-8,0),(0,8),(0,-8),(-24,-24),(24,24)):
        if not (0<x0+nx<640 and 0<y0+ny<400): continue
        a=grab(); slide(x0+nx,y0+ny); b=grab(); slide(x0,y0)
        df=ImageChops.difference(a,b); df.paste(0,(0,0,640,16))
        bb=df.getbbox()
        if bb and bb[2]-bb[0]<60 and bb[3]-bb[1]<60:
            x,y=(bb[0]+bb[2])/2-nx/2, (bb[1]+bb[3])/2-ny/2
            if bb[2]-bb[0]-abs(nx)<20: x,y=x-6,y-7    # small shape: the arrow (panel, forms), its tip is the hot spot
            return (x,y)
    return None
def goto(tx,ty):
    p=None
    for tries in range(5):
        p=locate()
        if not p: sweep(); continue
        x0,y0=here(); nx,ny=round(tx-(p[0]-x0)),round(ty-(p[1]-y0))
        if abs(nx-x0)<=3 and abs(ny-y0)<=3: return p
        if os.environ.get('TRACE'): print('at',p,'X',(x0,y0),'to',(nx,ny))
        if not (1<=nx<=638 and 1<=ny<=398): sweep(); continue
        slide(nx,ny)
    print('pointer not placed at',tx,ty,p); return p
def button(b,t=.4):
    x0,y0=here(); xw(x0+1,y0); time.sleep(.05); xw(x0,y0); time.sleep(.3); btn(b,1); time.sleep(t); btn(b,0); time.sleep(.6)
OFFF="offset"
def setoff():
    p=locate()
    if not p: sweep(); p=locate()
    x0,y0=here(); open(OFFF,'w').write(f'{p[0]-x0} {p[1]-y0}')
def rawgo(tx,ty):
    ox,oy=map(float,open(OFFF).read().split()); slide(round(tx-ox),round(ty-oy)); time.sleep(.2)
def cross():
    im=grab().point(lambda v:255 if v<128 else 0)
    col=max(range(2,572),key=lambda x:sum(1 for y in range(18,382) if im.getpixel((x,y))))
    row=max(range(18,382),key=lambda y:sum(1 for x in range(2,572) if im.getpixel((x,y))))
    return col,row
def setcross():
    slide(320,200); c=cross(); x0,y0=here(); open(OFFF,'w').write(f'{c[0]-x0} {c[1]-y0}'); print('cross',c,'X',(x0,y0))
for s in sys.argv[1:]:
    if s=='o': setoff()
    elif s=='C': setcross()
    elif s=='P': print('cross',cross())
    elif s[0] in '@!~':
        x,y=map(int,s[1:].split(',')); rawgo(x,y)
        if s[0]=='@': button(1)
        elif s[0]=='!': button(3)
    elif s.startswith(('k:','t:','w:')) or s in('down','up'): do(s); time.sleep(.3)
    elif s.startswith('s:'): grab().save(f'{D}/shots/{s[2:]}.png')
    elif s=='sweep': sweep()
    else:
        mode=s[0] if s[0] in 'rmd' else 'l'
        x,y=map(int,s.lstrip('rmd').split(',')); goto(x,y)
        if mode=='l': button(1)
        elif mode=='r': button(3)
        elif mode=='d': button(1,.08); button(1,.08)
