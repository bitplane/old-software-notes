#!/usr/bin/env python3
"""voice.py - speaks every line of plan/script.txt with the narrator's voice, only what changed. Same model and speed as shared/voice/speak."""
import json,os,re,sys,wave
from pathlib import Path
S=Path(__file__).resolve().parents[5]; V=S/'shared/voice'; O=Path(os.path.expanduser('~/work/athena-ii/voice')); O.mkdir(exist_ok=True)
sys.path.insert(0,str(V/'voicelib/python3.14/site-packages'))
import onnxruntime
from piper_tts.config import PiperConfig,SynthesisConfig
from piper_tts.voice import ESPEAK_DATA_DIR,PiperVoice
m=V/'engine/narrator.onnx'; o=onnxruntime.SessionOptions(); o.intra_op_num_threads=3
v=PiperVoice(config=PiperConfig.from_dict(json.loads(m.with_suffix('.onnx.json').read_text())),espeak_data_dir=Path(ESPEAK_DATA_DIR),download_dir=O,
  session=onnxruntime.InferenceSession(str(m),sess_options=o,providers=['CPUExecutionProvider']))
tot=0
for l in (S/'programs/athena-ii/new/film/plan/script.txt').read_text().splitlines():
    if ' | ' not in l: continue
    c,t=l.split(' | ',1); f=O/f'{c}.wav'; k=O/f'{c}.txt'
    if not (f.exists() and k.exists() and k.read_text()==t):
        with wave.open(str(f),'wb') as w: v.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1.21))
        k.write_text(t)
    w=wave.open(str(f)); d=w.getnframes()/w.getframerate(); tot+=d; print(c,round(d,1),flush=True)
print('total',round(tot))
