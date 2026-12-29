import sys; sys.argv=['x',sys.argv[1],'/dev/null']
src=open(sys.argv[1]+'/tools/edit.py').read()
ns={}; exec(src.split("cache, lastgood")[0].split("ref = Image.open")[0]+src[src.index("def variants"):src.index("VARIANTS = variants()")], ns)
from PIL import Image
v=ns['variants']()
s=Image.new('RGB',(594,len(v)*20),'red')
for i,im in enumerate(v): s.paste(im,(0,i*20)); im.save(f"{sys.argv[1]}/pids/banner{i}.png")
s.save(sys.argv[1]+'/shots/banners.png'); print(len(v))
