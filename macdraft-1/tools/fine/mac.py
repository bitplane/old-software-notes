# Inside the box: drive the 640x480 Mac screen. Coordinates are the Mac's.
import subprocess, time, os, sys
from PIL import ImageGrab, Image
D=':271'; os.environ['DISPLAY']=D; W='~/work/macdraft-1'
def x(*a): return subprocess.run(['xdotool',*map(str,a)],capture_output=True,text=True,timeout=20).stdout
_l=[l for l in subprocess.run(['xwininfo','-root','-tree'],capture_output=True,text=True).stdout.splitlines() if '"Basilisk II"' in l][-1].split()
OX,OY=map(int,_l[-1].split('+')[1:3]); x('windowactivate',_l[0])
s=time.sleep
def grab(): return ImageGrab.grab(bbox=(OX,OY,OX+640,OY+480),xdisplay=D).convert('RGB')
def shot(n): os.makedirs(os.path.dirname(f'{W}/shots/{n}'),exist_ok=True); grab().save(f'{W}/shots/{n}.png')
def move(px,py,t=.08): x('mousemove',OX+round(px),OY+round(py)); s(t)
def down(): x('mousedown',1); s(.13)
def up(): x('mouseup',1); s(.13)
def click(px,py,t=.3): move(px,py); down(); up(); s(t)
def dbl(px,py,t=.4):
    move(px,py,.15)
    for i in 1,2: x('mousedown',1); s(.07); x('mouseup',1); s(.07)
    s(t)
def drag(x1,y1,x2,y2,t=.4):
    move(x1,y1,.12); down(); move((x1+x2)/2,(y1+y2)/2,.12); move(x2,y2,.2); up(); s(t)
def menu(tx,ix,iy,t=.6): move(tx,9); down(); move(tx,27); move(ix,iy,.2); up(); s(t)
def item(tx,n,t=.6): menu(tx,tx+10,28+16*(n-1),t)      # n from 1, separators count
def hold(tx,n=0): move(tx,9); down(); move(tx+5,28+16*(n-1) if n else 24,.5); im=grab(); x('mousemove',OX+5,OY+300); s(.2); up(); return im
def key(k,t=.15): x('key',k); s(t)
def cmd(k,t=.5): x('keydown','Alt_L'); s(.06); x('key',k); s(.06); x('keyup','Alt_L'); s(t)
def typ(a,t=.2): x('type','--delay',45,'--',a); s(t)
