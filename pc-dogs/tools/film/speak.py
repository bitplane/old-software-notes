"""speak.py N [ID...] - on the machine with the emulator: says the lines of the script (all, or those named) N times each into takes/ID-n.wav"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
SAY=[('PC-DOGS','P C Dogs'),('L T is short','L, T, is short')]
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); os.makedirs('takes',exist_ok=True); a=int(os.environ.get('FROM',0)); N=int(sys.argv[1])
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[2:] and i not in sys.argv[2:]: continue
    for p,b in SAY: t=t.replace(p,b)
    for n in range(a,a+N):
        with wave.open(f'takes/{i}-{n}.wav','wb') as o: v.synthesize_wav(t,o,syn_config=SynthesisConfig(length_scale=1.0))
