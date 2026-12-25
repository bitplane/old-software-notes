"""alts.py [ID...] - on the emulator machine: six takes of every line, alt/ID-N.K.wav"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
SAY=[("FastCAD 32","Fast Cad thirty-two"),("BOX","Box"),("SPLINE","Spline"),("OFFSET","Offset"),("MPOLY2","M polly two"),("SPOLY","Ess-polly"),("E P T","ee pee tee"),("FRONT","Front"),("ATTRIBM","Attribb M"),("DEFSYM","deff simm"),("DIMH","Dimm H"),("DIMV","Dimm V"),("STRETCH","Stretch"),("EXTRACT","Extract"),("Three Winesap and","Three Winesap, and"),("Four Red and","Four Red, and")]
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); os.makedirs('alt',exist_ok=True)
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[1:] and i not in sys.argv[1:]: continue
    for a,b in SAY: t=t.replace(a,b)
    T=t
    for n in range(20):
        t=T
        for k,z in enumerate(v.synthesize(t,SynthesisConfig(length_scale=1.0))):
            with wave.open(f'alt/{i}-{n}.{k}.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(z.sample_rate); o.writeframes(z.audio_int16_bytes)
print('spoken')
