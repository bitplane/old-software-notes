"""sayall.py [ID...] - on brett: speaks the script and notes where each sentence ends, in voice/sent.json"""
import sys,wave,json,os
from piper import PiperVoice,SynthesisConfig
W=os.path.expanduser('~/tmp/surfcam-film/'); v=PiperVoice.load(os.path.expanduser('~/tmp/designworkshop-film/engine/narrator.onnx')); p=W+'voice/sent.json'; out=json.load(open(p)) if os.path.exists(p) else {}
for l in open(W+'plan/script.txt'):
    if l[0]=='#': continue
    _,i,t,_=l.split('|')
    if sys.argv[1:] and i not in sys.argv[1:]: continue
    b=[0]; n=0
    with wave.open(f'{W}voice/{i}.wav','wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050)
        for c in v.synthesize(t.replace('SURFCAM','Surfcam'),syn_config=SynthesisConfig(length_scale=1.0)): assert c.sample_rate==22050; w.writeframes(c.audio_int16_bytes); n+=len(c.audio_int16_bytes)//2; b.append(round(n/22050,3))
    out[i]=b; print(i,b,flush=True)
json.dump(out,open(p,'w'))
