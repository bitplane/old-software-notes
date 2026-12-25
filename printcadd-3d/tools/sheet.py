# sheet.py COLS - puts the pictures named in shots/new.txt side by side as shots/v.png
import os,sys
from PIL import Image
D=os.path.expanduser('~/tmp/printcadd-3d-learn/shots/'); L=open(D+'new.txt').read().split(); c=int(sys.argv[1]); I=[Image.open(D+n+'.png').convert('RGB') for n in L] or [Image.new('RGB',(9,9))]
w=max(i.width for i in I)+4; h=max(i.height for i in I)+4; o=Image.new('RGB',(w*min(c,len(I)),h*-(-len(I)//c)),(255,0,255))
for k,i in enumerate(I): o.paste(i,(k%c*w,k//c*h))
o.save(D+'v.png')
