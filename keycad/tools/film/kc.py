"""drive KeyCAD in DOSBox-X on :299. Program pixels 640x480 at +192+184 of the X screen."""
import subprocess, time, sys, os, math, json
W=os.environ['FILM_WORK']
ENV=dict(os.environ,DISPLAY=':299')
OX,OY=192,184
def x(*a): subprocess.run(['xdotool',*map(str,a)],env=ENV,check=True,timeout=20)
def sl(t): time.sleep(t)
def key(*ks, hold=.08, gap=.16):
    for k in ks:
        x('keydown',k); sl(hold); x('keyup',k); sl(gap)
def typ(s, gap=.09):
    for c in s:
        x('type','--delay','0','--',c); sl(gap)
pos=[320,240]
def move(px,py,dur=.7,fps=60):
    """glide at a human pace, eased"""
    x0,y0=pos; d=math.hypot(px-x0,py-y0)
    if d<1: x('mousemove',OX+px,OY+py); return
    t0=time.time()
    while True:
        u=min(1,(time.time()-t0)/dur); v=u*u*(3-2*u)
        x('mousemove',OX+round(x0+(px-x0)*v),OY+round(y0+(py-y0)*v))
        if u>=1: break
        time.sleep(1/fps)
    pos[0],pos[1]=px,py
def click(px=None,py=None,btn=1,dur=.7):
    if px is not None: move(px,py,dur)
    sl(.25); x('mousedown',btn); sl(.16); x('mouseup',btn); sl(.35)
def shot(name='s'):
    subprocess.run(f'import -window root png:- | convert png:- -crop 640x480+{OX}+{OY} +repage {W}/shots/{name}.png',shell=True,env=ENV,check=True,timeout=30)
def pt(s): typ(s); key('Return'); sl(.35)
def esc(n=1):
    for i in range(n): key('Escape'); sl(.12)

# ---- sheet geometry (inches -> program pixels)
def P(X,Y): return (round(11.5+52.1*X), round(269-47.4*(Y-3.95)))
CX,CY,R,RI=3.75,3.95,3.25,2.70
OXs,OYs=3.75,3.0
HOURS=[(90,3.95),(99.77,3.93),(110.36,3.87),(122.73,3.75),(138.07,3.52),(157.37,3.20),(180,2.85)]
def inner(a,r=RI):
    s=math.sin(math.radians(a)); h=CY-OYs
    return h*s+math.sqrt((h*s)**2+r*r-h*h)
def ray(a,d): return (OXs+d*math.cos(math.radians(a)), OYs+d*math.sin(math.radians(a)))
ANG=[99.771,110.362,122.732,138.074,157.368,180]
LEN={a:round(inner(a),3) for a in ANG+[90]}
def circles():
    key('d','c','p'); sl(.4); pt('3.75,3.95'); pt('R3.25,0'); esc(3)
    key('e','o'); sl(.8); typ('0.55'); key('Return'); sl(.8); pt('7,3.95'); pt('3.75,3.95'); esc(4)
def layer(n):
    key('p','a'); sl(1); click(372,90+14*(n-1),dur=.4); sl(.5); esc(3); move(300,250)
def hours(angs):
    key('d')
    for a in angs:
        key('l'); sl(.25); pt('3.75,3'); pt('B%s,%s'%(LEN[a],a)); key('Escape'); sl(.3)
    esc(3)
NUMS=[('VI',180),('VII',157.368),('VIII',138.074),('IX',122.732),('X',110.362),('XI',99.771),('XII',90),('I',80.229),('II',69.638),('III',57.268),('IV',41.926),('V',22.632),('VI',0)]
def numpt(a):
    X,Y=ray(a,inner(a,2.975)); return '%.3f,%.3f'%(X,Y-.125)
def imp(row,name,scroll=0):
    key('f','t'); sl(.6); key('i'); sl(.8)
    for i in range(scroll): click(214,180,dur=.15)
    click(285,row,dur=.3); sl(1); key('f'); typ(name); key('Return'); sl(.4); click(297,232,dur=.4); sl(1); esc(3); move(300,250)
