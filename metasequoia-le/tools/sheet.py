# sheet.py OUT COLS SCALE shot[:x,y,w,h] ...  : several screenshots on one sheet
import sys
from PIL import Image, ImageDraw
out, cols, sc = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
ims = []
for a in sys.argv[4:]:
    p, _, box = a.partition(':')
    im = Image.open(p).convert('RGB')
    if box:
        x, y, w, h = map(int, box.split(',')); im = im.crop((x, y, x + w, y + h))
    ims.append(im.resize((int(im.width * sc), int(im.height * sc))))
W, H = max(i.width for i in ims), max(i.height for i in ims)
s = Image.new('RGB', (cols * (W + 4), ((len(ims) + cols - 1) // cols) * (H + 4)), 'red')
for n, i in enumerate(ims):
    s.paste(i, ((n % cols) * (W + 4), (n // cols) * (H + 4)))
    ImageDraw.Draw(s).text(((n % cols) * (W + 4) + 2, (n // cols) * (H + 4) + H - 12), str(n), fill='yellow')
s.save(out)
