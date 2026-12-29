import sys
from PIL import Image, ImageDraw
# sheet.py OUT COLS img...   (320x200 cells)
out,cols=sys.argv[1],int(sys.argv[2]); l=sys.argv[3:]
c=Image.new('L',(cols*324,((len(l)+cols-1)//cols)*204),128)
for i,f in enumerate(l):
    im=Image.open(f).convert('L')
    if im.size!=(320,200): im=im.resize((320,200))
    c.paste(im,((i%cols)*324,(i//cols)*204))
    ImageDraw.Draw(c).text(((i%cols)*324+2,(i//cols)*204+188),f.split('/')[-1][:-4],fill=200)
c.save(out)
