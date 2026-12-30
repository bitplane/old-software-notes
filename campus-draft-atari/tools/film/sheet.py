import sys
from PIL import Image, ImageDraw
out, paths = sys.argv[1], sys.argv[2:]
cols = 4
sheet = Image.new('RGB', (cols * 480, ((len(paths) + cols - 1) // cols) * 300), (200, 40, 40))
for i, p in enumerate(paths):
    im = Image.open(p).convert('RGB').resize((476, 297), Image.BOX)
    ImageDraw.Draw(im).rectangle((420, 0, 476, 14), fill=(0, 0, 160))
    ImageDraw.Draw(im).text((424, 1), p.split('/')[-1][:-4].replace('r_', ''), fill=(255, 255, 255))
    sheet.paste(im, (i % cols * 480, i // cols * 300))
sheet.save(out)
