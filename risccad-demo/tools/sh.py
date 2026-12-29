import sys,os
from PIL import Image,ImageDraw
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'shots')
out,*n=sys.argv[1:]; cols=2
box=(0,20,940,750); s=.5
w=int((box[2]-box[0])*s); h=int((box[3]-box[1])*s); c=Image.new('RGB',(w*cols+8,(h+14)*((len(n)+cols-1)//cols)),(200,0,0)); d=ImageDraw.Draw(c)
for i,nm in enumerate(n):
    x=(i%cols)*(w+8); y=(i//cols)*(h+14); d.text((x+4,y+2),nm,fill='white'); c.paste(Image.open(f'{D}/{nm}.png').convert('RGB').crop(box).resize((w,h),Image.LANCZOS),(x,y+14))
c.save(f'{D}/{out}.png')
