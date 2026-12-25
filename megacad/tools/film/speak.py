"""speak.py N [ID...] - on the emulator machine: says the lines of the script (all, or those named) N times each into takes/ID-n.wav, as the voice says a line a little differently each time"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
SAY=[('MegaCAD L T','Mega cad, L T'),('MODUS','moe-dus'),('siatka','shaht-kah'),('Powrót','Pov-root'),("I'll ream","I'll reem"),('D X F','D X F')]
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); os.makedirs('takes',exist_ok=True); N=int(sys.argv[1])
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[2:] and i not in sys.argv[2:]: continue
    for a,b in SAY: t=t.replace(a,b)
    for n in range(N):
        with wave.open(f'takes/{i}-{n}.wav','wb') as o: v.synthesize_wav(t,o,syn_config=SynthesisConfig(length_scale=1.0))
