#!/usr/bin/env python3
# Speaks every line into ../voice/ID.wav (outside the box: the voice lives in the workshop).
import subprocess, sys, os, wave, json
from lines import LINES
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dur={}
for k,t in LINES:
    f=f'{W}/voice/{k}.wav'
    subprocess.run(['timeout','120','~/oldcad-data/shared/voice/speak',f,t],check=True,capture_output=True)
    with wave.open(f) as w: dur[k]=w.getnframes()/w.getframerate()
json.dump(dur,open(f'{W}/voice/dur.json','w'))
print(len(dur), round(sum(dur.values()),1), ' '.join(f'{k}={v:.1f}' for k,v in dur.items()))
