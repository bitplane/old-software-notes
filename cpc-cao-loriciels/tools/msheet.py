import sys
from PIL import Image, ImageDraw
# msheet.py out prefix i,j,k... : 4 per row
out,pref=sys.argv[1],sys.argv[2]; sel=sys.argv[3].split(',')
S=Image.new('RGB',(4*404,((len(sel)+3)//4)*264),(255,0,0));d=ImageDraw.Draw(S)
for i,n in enumerate(sel):
    try: im=Image.open(f'shots/{pref}-{n}.png').convert('RGB').crop((64,82,704,482)).resize((400,250))
    except Exception: continue
    x,y=i%4*404,i//4*264; S.paste(im,(x,y+14)); d.text((x+2,y+2),n,fill='white')
S.save(out)
