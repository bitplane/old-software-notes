# cap.py names pid : takes one picture at each WAIT of the macro (names, comma separated; the last WAIT is the 'done' one), presses Return between
import sys,time,subprocess,io,os
from PIL import Image
names,pid=sys.argv[1].split(','),int(sys.argv[2])
env=dict(os.environ,DISPLAY=':544')
def x(*a): return subprocess.run(['xdotool']+list(a),env=env,capture_output=True,text=True).stdout
def grab():
    b=subprocess.run(['import','-window','root','-crop','1440x800+0+0','ppm:-'],env=env,capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB')
def place():
    for w in x('search','--onlyvisible','--name','.').split():
        x('windowmove',w,'0','0'); x('windowfocus',w)
last=None
flag=os.environ.get('FLAG')
if flag:   # making: wait until the macro has written its last file
    t=time.time(); time.sleep(3); place()
    while not (os.path.exists(flag) and os.path.getmtime(flag)>t):
        if time.time()-t>400: grab().save('shots/stuck.png'); print('no flag'); sys.exit(1)
        time.sleep(1)
    time.sleep(1); sys.exit(0)
from PIL import ImageChops
def rest(a,b,lim=80):   # the same but for a blinking text cursor
    d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v else 0)
    return d.histogram()[255]<lim
for k,nm in enumerate(names):
    prev=None; same=0; t=time.time()
    while time.time()-t<200:
        if time.time()-t<6 and k==0: place()
        im=grab(); h=im
        lab=lambda i:i.crop((0,0,200,30))
        if k<len(names)-1: new=lab(im).getbbox() is not None and (last is None or not rest(lab(im),lab(last),8)) and im.getpixel((1420,700))==(0,0,0)
        else: new=last is None or not rest(im,last)
        if prev and rest(h,prev) and new and im.getbbox(): same+=1
        else: same=0
        prev=h
        if same>=(3 if k<len(names)-1 else 8) and (k or time.time()-t>6): break
        time.sleep(.35)
    else: print('no picture for',nm); im.save('shots/stuck.png'); sys.exit(1)
    im.save(f'shots/{nm}.png'); last=h
    if k<len(names)-1: x('key','--delay','80','Return')
