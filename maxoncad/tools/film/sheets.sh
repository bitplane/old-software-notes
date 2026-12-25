#!/bin/bash
# sheets.sh ID... - on the emulator machine: one picture for each line, with the recording's frame at every mark
cd ~/tmp/maxoncad-film; mkdir -p sheets; for k in "$@"; do nice python3 - $k <<'P'
import json,subprocess,sys
from PIL import Image,ImageDraw
k=sys.argv[1]; m=[x for x in json.load(open(f'rec/{k}.json'))]; o=[]
for n,t in m:
    b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{t+.05:.3f}','-i',f'rec/{k}.mkv','-frames:v','1','-vf','scale=480:384:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    if len(b)<480*384*3: continue
    i=Image.frombytes('RGB',(480,384),b); ImageDraw.Draw(i).text((200,370),f'{k} {n} {t:.1f}',fill=(200,0,200)); o.append(i)
c=Image.new('RGB',(4*484,388*((len(o)+3)//4)),(255,0,255))
for j,i in enumerate(o): c.paste(i,(j%4*484,j//4*388))
c.save(f'sheets/{k}.png')
P
done
