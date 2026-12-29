# sheetx.py OUT DIR NAME... - 3 across, pictures at 2/3 size
import sys
from PIL import Image,ImageDraw
out,d,names=sys.argv[1],sys.argv[2],sys.argv[3:]; W,H=427,320
o=Image.new('RGB',(3*(W+4),(H+4)*((len(names)+2)//3)),(255,0,255))
for k,n in enumerate(names): o.paste(Image.open(f'{d}/{n}.png').convert('RGB').crop((0,0,640,480)).resize((W,H),Image.BOX).point(lambda v:min(255,int(v*1.5))),((k%3)*(W+4),(k//3)*(H+4)))
o.save(out)
