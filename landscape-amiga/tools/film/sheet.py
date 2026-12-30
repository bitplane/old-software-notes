import sys,json
from PIL import Image, ImageDraw
d=sys.argv[1]; ev=json.load(open(d+'/events.json')); last={}; order=[]
for e in ev:
    if e['cue'] not in last: order.append(e['cue'])
    last[e['cue']]=e['f']
cols=4; S=Image.new('RGB',(cols*480,((len(order)+cols-1)//cols)*384),(60,60,90))
for i,c in enumerate(order):
    im=Image.open(f"{d}/{last[c]}.png").convert('RGB').resize((480,384),0); x,y=i%cols*480,i//cols*384
    S.paste(im,(x,y)); ImageDraw.Draw(S).text((x+200,y+370),str(c),fill=(255,255,0))
S.save(sys.argv[2])
