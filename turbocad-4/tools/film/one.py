"""one.py ID.K "TEXT" - on brett: forty takes of one sentence, spelled for the ear, alt/ID-N.K.wav with N from 100"""
import os,sys,wave
from piper import PiperVoice,SynthesisConfig
v=PiperVoice.load(os.path.expanduser('~/tmp/northcad-3d-film/engine/narrator.onnx')); l,k=sys.argv[1].split('.')
for n in range(40):
    for z in v.synthesize(sys.argv[2],SynthesisConfig(length_scale=1.0)):
        with wave.open(f'alt/{l}-{n+100}.{k}.wav','wb') as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(z.sample_rate); o.writeframes(z.audio_int16_bytes)
