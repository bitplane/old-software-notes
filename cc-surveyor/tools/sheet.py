"""sheet.py OUT.png COLUMNS PICTURE... - puts screen pictures side by side, 4 dots apart, 16 colours"""
import sys; from PIL import Image
o,c,*f=sys.argv[1:]; c=int(c); I=[Image.open(x).convert('RGB') for x in f]; w=max(i.width for i in I)+4; h=max(i.height for i in I)+4
S=Image.new('RGB',(w*c-4,h*-(-len(I)//c)-4),(90,90,90))
for k,i in enumerate(I): S.paste(i,(k%c*w,k//c*h))
S.quantize(32).save(o,optimize=True); print(o,S.size)
