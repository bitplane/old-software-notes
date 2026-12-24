# sheet.py OUT COLS NAME... - puts pictures from shots/ side by side in shots/OUT.png
import sys,os; from PIL import Image
os.chdir(os.path.expanduser('~/tmp/northcad-3d-learn')); o,c,*n=sys.argv[1:]; c=min(int(c),len(n)); I=[Image.open(f'shots/{x}.png').convert('RGB') for x in n]
w=max(i.width for i in I)+6; h=max(i.height for i in I)+6; S=Image.new('RGB',(w*c,h*-(-len(I)//c)),(255,0,255))
for k,i in enumerate(I): S.paste(i,(k%c*w+3,k//c*h+3))
S.save(f'shots/{o}.png')
