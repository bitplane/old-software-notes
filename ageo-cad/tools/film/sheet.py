import sys, glob, os
from PIL import Image, ImageDraw
out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
fs = sys.argv[4:]
ims = [Image.open(f).convert("RGB").crop((50,24,974,744)) for f in fs]
h = int(w*720/924); S = Image.new("RGB", (cols*w, ((len(fs)+cols-1)//cols)*h), "red")
for i,(f,im) in enumerate(zip(fs,ims)):
    t = im.resize((w-4,h-4), Image.LANCZOS); ImageDraw.Draw(t).text((w-200,h-20), os.path.basename(f), fill="yellow")
    S.paste(t, ((i%cols)*w, (i//cols)*h))
S.save(out)
