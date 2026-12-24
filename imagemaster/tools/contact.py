# contact.py OUT COLUMNS FILE... - puts pictures on one sheet, at half size, with their names
import sys,os
from PIL import Image,ImageDraw
o,c,*f=sys.argv[1:]; c=int(c); w,h=320,190; im=Image.new('RGB',(c*(w+4),-(-len(f)//c)*(h+16)),(40,40,40)); d=ImageDraw.Draw(im)
f=[n for n in f if os.path.exists(n)]
for i,n in enumerate(f):
    p=Image.open(n).convert('RGB').resize((w,h),Image.LANCZOS); x,y=i%c*(w+4),i//c*(h+16); im.paste(p,(x,y+14)); d.text((x+3,y+1),os.path.basename(n)[:-4],fill=(255,255,255))
im.save(o)
