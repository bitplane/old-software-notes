import os,sys,time,subprocess
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); os.environ['DISPLAY']=':305'
import drive as d
from PIL import Image
def look():
    d.shot('ready'); return Image.open(os.path.dirname(H)+'/shots/ready.png').convert('RGB')
def green(im,box=(0,30,150,400)):
    px=[im.getpixel((x,y)) for x in range(box[0],box[2],3) for y in range(box[1],box[3],3)]; return sum(1 for r,g,b in px if g>180 and r<180)/len(px)
for i in range(40):
    im=look()
    if green(im)>.2 and min(im.getpixel((440,250)))>200:
        time.sleep(1.5); d.home(); d.move(271,240); time.sleep(.5); d.press(); time.sleep(5)
    elif max(im.getpixel((159,101)))<60 and max(im.getpixel((159,120)))<60 and min(im.getpixel((500,9)))>200:
        print('ready'); sys.exit(0)
    time.sleep(1.5)
sys.exit('not ready')
