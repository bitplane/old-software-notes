# plt2png.py IN.PLT OUT.png - draws an HP-GL file with only PU, PD and PA on an A4 sheet, 40 units to the mm, 0,0 in the middle
import re,sys; from PIL import Image,ImageDraw
S=8; W,H=297*S*2,210*S*2; im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im); at=None; down=False
for c in open(sys.argv[1],'rb').read().decode('latin1').split(';'):
    if c in('PU','PD'): down=c=='PD'
    elif c[:2]=='PA':
        x,y=map(int,c[2:].split(',')); p=(W/2+x/40*S*2,H/2-y/40*S*2)
        if down and at: d.line([at,p],fill=0,width=4); d.ellipse([p[0]-1.5,p[1]-1.5,p[0]+1.5,p[1]+1.5],fill=0)
        at=p
im.resize((W//2,H//2),Image.LANCZOS).quantize(16).save(sys.argv[2],optimize=True)
