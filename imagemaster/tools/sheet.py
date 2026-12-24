"""sheet.py OUT IN... - puts pictures in work/ side by side, 2 across"""
import sys
from PIL import Image
a=[Image.open(f'work/{n}.png').convert('RGB') for n in sys.argv[2:]]; w=max(i.width for i in a); h=max(i.height for i in a); c=2 if len(a)<7 else 3
o=Image.new('RGB',(w*c+8*(c-1),(h+8)*((len(a)+c-1)//c)),(255,0,255))
for k,i in enumerate(a): o.paste(i,((w+8)*(k%c),(h+8)*(k//c)))
o.save(f'work/{sys.argv[1]}.png')
