import sys
from PIL import Image, ImageDraw
# sheet.py out cols files...  (crop to CPC screen, half size)
out,cols=sys.argv[1],int(sys.argv[2]); fs=sys.argv[3:]
ims=[Image.open(f).convert('RGB').crop((64,82,704,482)).resize((480,300),0) for f in fs]
rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*484,rows*314),(255,0,0)); d=ImageDraw.Draw(S)
for i,im in enumerate(ims):
    x,y=(i%cols)*484,(i//cols)*314; S.paste(im,(x,y+14)); d.text((x+2,y+2),fs[i].split('/')[-1],fill='white')
S.save(out)
