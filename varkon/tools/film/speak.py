"""speak.py N [ID...] - on the other machine: says the lines of the script (all, or those named) N times each into takes/ID-n.wav"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
SAY=[('M B S','em bee ess'),('v i.','vee eye.'),('d d','dee dee'),('one-by-twelves','one by twelves')]
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); os.makedirs('takes',exist_ok=True); N=int(sys.argv[1]); s=0
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[2:] and i not in sys.argv[2:]: continue
    for a,b in SAY: t=t.replace(a,b)
    for n in range(N):
        with wave.open(f'takes/{i}-{n}.wav','wb') as o: v.synthesize_wav(t,o,syn_config=SynthesisConfig(length_scale=1.0))
        with wave.open(f'takes/{i}-{n}.wav') as o: d=o.getnframes()/o.getframerate()


