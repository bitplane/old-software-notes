#!/usr/bin/env python3
"""narrate.py - speaks every line of script.txt into voice/ID.wav with the workshop narrator, the model loaded once"""
import json, os, sys, wave
from pathlib import Path
V = Path(os.environ['OLDCAD_DATA']) / 'shared/voice'
sys.path.insert(0, str(V / 'voicelib/python3.14/site-packages'))
from piper import PiperVoice, SynthesisConfig
W = Path(__file__).resolve().parents[1]
voice = PiperVoice.load(str(V / 'engine/narrator.onnx'))
total = 0
for line in (W / 'tools/script.txt').read_text().splitlines():
    cue, text = line.split(' | ', 1)
    out = W / 'voice' / (cue + '.wav')
    if not out.exists():                  # the takes were timed to the files that are there
        with wave.open(str(out), 'wb') as w:
            voice.synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=1.15))
    with wave.open(str(out)) as w:
        d = w.getnframes() / w.getframerate()
    total += d
    if any(k in text for k in ('Dah-tie', 'Schraffur', 'irrigation')):
        print(cue, ' | '.join(''.join(p) for p in voice.phonemize(text)))
    print(cue, round(d, 2), end='; ')
print('\ntotal', round(total, 1), 'lines', len(list((W / 'voice').glob('*.wav'))))
