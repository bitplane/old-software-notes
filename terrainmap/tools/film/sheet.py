#!/usr/bin/env python3
# last still of every scene, labelled
import json,sys
from PIL import Image,ImageDraw,ImageFont
W=sys.argv[1]; S=json.load(open(W+'/scenes.json'))
def last(ev):
    l=None
    for e in ev:
        if e['k']=='move': l=e['frames'][-1][1]
        elif e['k']=='click': l=e['after'] or e['down'] or l
        elif e['k']=='type' and e['stills']: l=e['stills'][-1]
        elif e['k'] in ('still','show'): l=e['still'] or l
    return l
keys=sorted(S); ims=[]
for k in keys:
    im=Image.open(W+'/stills/'+last(S[k])).convert('RGB').resize((480,270))
    d=ImageDraw.Draw(im); d.rectangle((440,0,480,26),fill=(0,0,0)); d.text((446,5),k,fill=(255,255,0),font=ImageFont.load_default(16)); ims.append(im)
sheet=Image.new('RGB',(1920,270*((len(ims)+3)//4)),'black')
for i,im in enumerate(ims): sheet.paste(im,(480*(i%4),270*(i//4)))
sheet.save(W+'/shots/sheet.png')
