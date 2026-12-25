"""speak.py N [ID...] - on brett: says the lines of the script (all, or those named) N times each into takes/ID-n.wav, as the voice says a line a little differently each time"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
SAY=[('Jw_cad','J W cad'),('DOS','doss'),('A four','A-four'),('mall s, five, one, four','mall s; five; one; four'),('S, five, one, one','S; five; one; one'),('S, five, two, two','S; five; two; two'),('S, five, three, two','S; five; three; two'),('Seven, three, one','Seven; three; one'),('Q, one, one','Q; one; one'),('Q, one, six, one','Q; one; six; one')]
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); os.makedirs('takes',exist_ok=True); N=int(sys.argv[1])
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    c,i,t,x=q.rstrip('\n').split('|')
    if sys.argv[2:] and i not in sys.argv[2:]: continue
    for a,b in SAY: t=t.replace(a,b)
    for n in range(N):
        with wave.open(f'takes/{i}-{n}.wav','wb') as o: v.synthesize_wav(t,o,syn_config=SynthesisConfig(length_scale=1.0))
