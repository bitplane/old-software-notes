"""takes.py N [ID...] - on the emulator machine: says the lines N times into takes/ID.N.wav. FIRST=n starts counting at n"""
import sys,wave,os
from piper import PiperVoice,SynthesisConfig
v=PiperVoice.load('VOICE.onnx'); os.makedirs('takes',exist_ok=True)
L={q.split('|')[1]:q.split('|')[2] for q in open('plan/script.txt') if q[0]!='#'}; N=int(sys.argv[1]); S=int(os.environ.get('FIRST','0'))
P=[('freeCAD','free CAD'),('FreeCAD','Free CAD'),('Tilt Rotate World','Tilt, Rotate World')]
for i in sys.argv[2:] or L:
    t=L[i]
    for a,b in P: t=t.replace(a,b)
    for n in range(S,S+N):
        with wave.open(f'takes/{i}.{n}.wav','wb') as o: v.synthesize_wav(t,o,syn_config=SynthesisConfig(length_scale=1.0))
