import sys,wave,json,os
sys.path[:0]=["~/oldcad-data/shared/voice/voicelib/python3.14/site-packages",os.path.dirname(os.path.abspath(__file__))]
import numpy as np
from piper import PiperVoice, SynthesisConfig
from lines import LINES
v=PiperVoice.load("~/oldcad-data/shared/voice/engine/narrator.onnx"); d=os.path.dirname(os.path.abspath(__file__))+"/voice/"; o={}
for k,t in LINES.items():
    a=np.concatenate([c.audio_int16_array for c in v.synthesize(t,syn_config=SynthesisConfig(length_scale=1.10))])
    with wave.open(f"{d}{k}.wav","wb") as w: w.setparams((1,2,v.config.sample_rate,len(a),"NONE","")); w.writeframes(a.tobytes())
    o[str(k)]=len(a)/v.config.sample_rate
json.dump(o,open(d+"len.json","w")); print(o,sum(o.values()))
