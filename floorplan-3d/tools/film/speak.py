"""speak.py N [ID...] - on the emulator machine: says the lines N times each into takes/ID-n.K.wav, one file for each sentence, as the voice says them a little differently each time"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
SAY=[]; SLOW={'k4':1.1}
if os.path.exists('film/say.txt'): SAY=[tuple(q.rstrip('\n').split('=')) for q in open('film/say.txt') if '=' in q]      # written=spoken
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); os.makedirs('takes',exist_ok=True); N=int(sys.argv[1]); first=int(os.environ.get('FIRST','0'))
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[2:] and i not in sys.argv[2:]: continue
    for a,b in SAY: t=t.replace(a,b)
    for n in range(first,first+N):
        for k,z in enumerate(v.synthesize(t,SynthesisConfig(length_scale=SLOW.get(i,1.0)))):
            with wave.open(f'takes/{i}-{n}.{k}.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(z.sample_rate); o.writeframes(z.audio_int16_bytes)
