import sys
from PIL import Image,ImageDraw
ims=[Image.open(f).convert('RGB') for f in sys.argv[2:]]
w,h=360,272; c=min(3,len(ims)); r=(len(ims)+c-1)//c
S=Image.new('RGB',(c*w,r*h),(128,0,128))
for i,(f,im) in enumerate(zip(sys.argv[2:],ims)):
    S.paste(im.resize((w-4,h-4)),(i%c*w,i//c*h))
    ImageDraw.Draw(S).text((i%c*w+2,i//c*h+2),f.split('/')[-1][:-4],fill=(255,0,0))
S.save(sys.argv[1])
