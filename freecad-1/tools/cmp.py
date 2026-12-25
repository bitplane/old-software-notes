#!/usr/bin/env python3
# cmp.py FILE.asm SCREEN.png [xy|xz|yz [NUMBER OF THE SAVED TIME]] - does the picture that freecad1.py works out lie on the program's own? Both ways, all ink, 2 pixels allowed. Needs Pillow
import sys,re,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import freecad1 as f
from PIL import Image,ImageDraw,ImageFilter,ImageChops
def compare(asm,png,view='xy',k=None,box=(114,166,720,576),origin=(415,367)):
    b=f.read(asm); shot=Image.open(png).convert('RGB').crop(box); W,H=shot.size; o=(origin[0]-box[0],origin[1]-box[1])
    ours=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(ours)
    for l in re.findall(r'<line x1="([-.\d]+)" y1="([-.\d]+)" x2="([-.\d]+)" y2="([-.\d]+)" stroke="(\w+)"',f.svg(b,view,k,origin=o)): d.line([round(float(v)) for v in l[:4]],fill=l[4])
    ink=lambda im: im.convert('L').point(lambda v:255 if v<250 else 0)
    a,c=ink(ours),ink(shot); fat=lambda im: im.filter(ImageFilter.MaxFilter(5))
    n=lambda im: im.histogram()[255]
    return n(a),n(ImageChops.subtract(a,fat(c))),n(c),n(ImageChops.subtract(c,fat(a)))
if __name__=='__main__': print(sys.argv[1],'ours %d, of them not on the screen %d; screen %d, of them not ours %d'%compare(*sys.argv[1:4],*[int(x) for x in sys.argv[4:5]]))
