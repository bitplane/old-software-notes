# python3 -I sheet.py OUT.png NAME... : the C64 screens of shots/NAME.png, three to a row, labelled
import sys
from PIL import Image, ImageDraw
names=sys.argv[2:]; w,h=600,400
S=Image.new('RGB',(w*min(3,len(names)),h*((len(names)+2)//3)),'white')
for i,n in enumerate(names):
    m=Image.open('shots/%s.png'%n).convert('RGB').crop((60,94,660,494)); ImageDraw.Draw(m).text((4,388),n,fill=(255,255,0))
    S.paste(m,(w*(i%3),h*(i//3)))
S.save(sys.argv[1])
