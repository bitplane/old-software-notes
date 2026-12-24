# sheet.py OUT COLS NAME... - puts pictures from work/ side by side in work/OUT.png
import sys; from PIL import Image
o,c,*n=sys.argv[1:]; c=int(c); I=[Image.open(f'work/{x}.png').convert('RGB') for x in n]; w=max(i.width for i in I)+6; h=max(i.height for i in I)+6
S=Image.new('RGB',(w*c,h*-(-len(I)//c)),(255,0,255))
for k,i in enumerate(I): S.paste(i,(k%c*w+3,k//c*h+3))
S.save(f'work/{o}.png')
