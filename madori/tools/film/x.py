import subprocess, time, os, sys
from PIL import ImageGrab
D=':320'; W=os.environ['WORK']
os.environ['DISPLAY']=D
def xd(*a): subprocess.run(['xdotool',*map(str,a)],check=True,timeout=20)
def mv(x,y): xd('mousemove',x-3,y-3); time.sleep(.15); xd('mousemove',x,y); time.sleep(.3)
def c(x,y,b=1,s=1.0): mv(x,y); xd('mousedown',b); time.sleep(.15); xd('mouseup',b); time.sleep(s)
def shot(n): subprocess.run(['import','-window','root','-crop','800x600+0+0',f'{W}/shots/{n}.png'],check=True,timeout=60)
def wins():
    r=subprocess.run('for i in $(xdotool search --onlyvisible --name .); do echo "$(xdotool getwindowname $i) | $(xdotool getwindowgeometry $i | tail -2 | tr -s "\\n " " ")"; done',shell=True,capture_output=True,text=True,timeout=30); print(r.stdout)
def vis(n='セレクタ'): return bool(subprocess.run(['xdotool','search','--onlyvisible','--name',n],capture_output=True,text=True).stdout.strip())
CAT=dict(genkan=(91,72),wa=(91,102),yo=(91,134),roka=(91,166),kaidan=(211,72),mado=(211,103),shuno=(211,134),toire=(331,72),kitchin=(331,103),bath=(331,135),gaiko=(450,74),sonota=(450,134),photo=(450,164))
ROT=dict(up=(243,232),left=(219,253),right=(268,253),down=(243,274))
OK=(243,308); CANCEL=(243,342)
def item(i): return (350,213+18*i)
def opensel():
    mv(216,61); c(216,61,s=1)
    for i in range(40):
        if vis(): break
        time.sleep(.5)
    time.sleep(1); return vis()
def crop(n,box): shot('_t'); from PIL import Image; Image.open(f'{W}/shots/_t.png').crop(box).save(f'{W}/shots/{n}.png')
