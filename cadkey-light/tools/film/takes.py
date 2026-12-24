"""takes.py FIRST LAST ID... - on brett: says these lines (all, if none is named), once for every number, into takes/ID.N.wav"""
import sys,wave,os
from piper import PiperVoice,SynthesisConfig
v=PiperVoice.load('engine/narrator.onnx'); os.makedirs('takes',exist_ok=True)
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[3:] and i not in sys.argv[3:]: continue
    for n in range(int(sys.argv[1]),int(sys.argv[2])):
        with wave.open(f'takes/{i}.{n}.wav','wb') as o: v.synthesize_wav(t.replace('CADKEY','Cad key'),o,syn_config=SynthesisConfig(length_scale=1.0))
