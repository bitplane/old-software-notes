import json,sys
from PIL import Image,ImageDraw
t=sys.argv[1]; L=json.load(open('takes/%s/take.json'%t)); out=[]
for l in L:
    if not l['steps']: continue
    want=[(l['id'],l['steps'][-1]['frames'][-1][1])]
    if l['id']=='s25': want=[('s25 l',l['steps'][0]['frames'][-1][1])]+want
    if l['id'] in('s16','s27','s29','s31'): want=[(l['id']+' 1st',l['steps'][0]['frames'][-1][1])]+want
    out+=want
W=Image.new('RGB',(320*5,240*((len(out)+4)//5)),(60,0,0))
for k,(n,f) in enumerate(out):
    im=Image.open('takes/%s/%05d.png'%(t,f)).copy(); ImageDraw.Draw(im).text((4,4),n,fill=(255,255,0))
    W.paste(im,(k%5*320+(k%5),k//5*240+(k//5)))
W.save('shots/%s.png'%t)
