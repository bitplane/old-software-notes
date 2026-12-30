"""narrate.py SCRIPT FOLDER [CUE...]  - speaks the lines with the workshop's narrator (as shared/voice/speak, loaded once)"""
import json, sys, wave
from pathlib import Path
V=Path('~/oldcad-data/shared/voice'); sys.path.insert(0,str(V/'voicelib/python3.14/site-packages'))
import onnxruntime
from piper_tts.config import PiperConfig, SynthesisConfig
from piper_tts.voice import ESPEAK_DATA_DIR, PiperVoice
out=Path(sys.argv[2]); m=V/'engine/narrator.onnx'
o=onnxruntime.SessionOptions(); o.intra_op_num_threads=3
v=PiperVoice(config=PiperConfig.from_dict(json.loads(m.with_suffix('.onnx.json').read_text())),espeak_data_dir=Path(ESPEAK_DATA_DIR),download_dir=out,
  session=onnxruntime.InferenceSession(str(m),sess_options=o,providers=['CPUExecutionProvider']))
for l in open(sys.argv[1]):
    if '|' not in l: continue
    c,t=map(str.strip,l.split('|',1))
    if sys.argv[3:] and c not in sys.argv[3:]: continue
    with wave.open(str(out/(c+'.wav')),'wb') as w: v.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1.21))
    with wave.open(str(out/(c+'.wav'))) as w: print(c,round(w.getnframes()/w.getframerate(),2),flush=True)
