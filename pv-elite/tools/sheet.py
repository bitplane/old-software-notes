# sheet.py OUT COLS NAME[:x0,y0,x1,y1]... - on EMU_HOST: puts pictures from shots/ side by side
import sys; from PIL import Image
o,c,*n=sys.argv[1:]; c=int(c); I=[]
for x in n:
    x,*r=x.split(':'); i=Image.open(f'shots/{x}.png').convert('RGB'); i=i.crop((0,0,640,480)) if i.width==720 and not i.crop((640,0,720,480)).getbbox() else i
    if r: i=i.crop(tuple(map(int,r[0].split(','))))
    I.append(i)
w=max(i.width for i in I)+4; h=max(i.height for i in I)+4; S=Image.new('RGB',(w*c,h*-(-len(I)//c)),(255,0,255))
for k,i in enumerate(I): S.paste(i,(k%c*w+2,k//c*h+2))
S.save(f'shots/{o}.png')
