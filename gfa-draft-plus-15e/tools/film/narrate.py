#!/usr/bin/env python3
"""narrate.py WORK - speaks every line of script.txt with the workshop voice into WORK/voice/CUE.wav (skips those that exist)"""
import json, os, sys, wave
from pathlib import Path
S = Path(os.environ['OLDCAD']) / 'shared/voice'; sys.path.insert(0, str(S / 'voicelib/python3.14/site-packages'))
import onnxruntime
from piper_tts.config import PiperConfig, SynthesisConfig
from piper_tts.voice import ESPEAK_DATA_DIR, PiperVoice
W = Path(sys.argv[1]); out = W / 'voice'
m = S / 'engine/narrator.onnx'; o = onnxruntime.SessionOptions(); o.intra_op_num_threads = 2
v = PiperVoice(config=PiperConfig.from_dict(json.loads(m.with_suffix('.onnx.json').read_text())), espeak_data_dir=Path(ESPEAK_DATA_DIR),
               download_dir=out, session=onnxruntime.InferenceSession(str(m), sess_options=o, providers=['CPUExecutionProvider']))
tot = 0
for l in (Path(__file__).parent / 'script.txt').read_text().splitlines():
    c, t = l.split(' | '); p = out / (c + '.wav')
    if not p.exists():
        with wave.open(str(p), 'wb') as w: v.synthesize_wav(t, w, syn_config=SynthesisConfig(length_scale=1.21))
    with wave.open(str(p)) as w: d = w.getnframes() / w.getframerate()
    tot += d; print(c, '%.2f' % d, flush=True)
print('total', tot)
