# sheet.py OUT COLS NAME... - puts pictures from shots/ side by side in shots/OUT.png. NAME:x0,y0,x1,y1:z cuts out a part and enlarges it z times
import sys; from PIL import Image
o,c,*n=sys.argv[1:]; c=int(c); I=[]
for x in n:
    x,*r=x.split(':'); i=Image.open(f'shots/{x}.png').convert('RGB'); i=i.resize((i.width//2,i.height//2),0) if i.width>1000 else i
    if r and r[0]: i=i.crop(tuple(map(int,r[0].split(','))))
    if len(r)>1: i=i.resize((i.width*int(r[1]),i.height*int(r[1])),0)
    I.append(i)
w=max(i.width for i in I)+6; h=max(i.height for i in I)+6; S=Image.new('RGB',(w*c,h*-(-len(I)//c)),(255,0,255))
for k,i in enumerate(I): S.paste(i,(k%c*w+3,k//c*h+3))
S.save(f'shots/{o}.png')
