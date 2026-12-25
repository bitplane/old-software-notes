"""alts.py [ID...] - on EMU_HOST: six takes of every line, alt/ID-N.K.wav"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
SAY=[("CAD Draw","Cad Draw"),("M P I","em pee eye"),("F seven","Eff seven")]
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); os.makedirs('alt',exist_ok=True)
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[1:] and i not in sys.argv[1:]: continue
    for a,b in SAY: t=t.replace(a,b)
    T=t
    for n in range(12):
        t=T.replace("Bezier",["Bezzy-ay","Bezzier","Behziay","Bezi-ay"][n%4]).replace("Polyline",["Polly line","Poly line"][n%2]) if 1 else T
        for k,z in enumerate(v.synthesize(t,SynthesisConfig(length_scale=1.0))):
            with wave.open(f'alt/{i}-{n}.{k}.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(z.sample_rate); o.writeframes(z.audio_int16_bytes)
print('spoken')
