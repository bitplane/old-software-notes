"""alts.py [ID...] - on brett: six takes of every line, alt/ID-N.K.wav"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
SAY=[('TurboCAD','Turbo Cad')]
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); os.makedirs('alt',exist_ok=True)
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[1:] and i not in sys.argv[1:]: continue
    for a,b in SAY: t=t.replace(a,b)
    T=t
    for n in range(int(os.environ.get("A",0)),int(os.environ.get("B",20))):
        t=T
        for k,z in enumerate(v.synthesize(t,SynthesisConfig(length_scale=1.0))):
            with wave.open(f'alt/{i}-{n}.{k}.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(z.sample_rate); o.writeframes(z.audio_int16_bytes)
print('spoken')
