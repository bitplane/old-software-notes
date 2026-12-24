# sheet.py COLS SCALE NAME... - puts pictures from shots/ side by side in shots/v.png
import sys,os; from PIL import Image
os.chdir(os.path.expanduser('~/tmp/protocad-learn/shots')); c,z,*n=sys.argv[1:]; c=int(c); z=float(z)
I=[Image.open(x).convert('RGB') for x in n]; I=[i.resize((round(i.width*z),round(i.height*z)),1 if z<1 else 0) for i in I]
c=min(c,len(I)); w=max(i.width for i in I)+6; h=max(i.height for i in I)+6; S=Image.new('RGB',(w*c,h*-(-len(I)//c)),(255,0,255))
for k,i in enumerate(I): S.paste(i,(k%c*w+3,k//c*h+3))
S.save('v.png')
