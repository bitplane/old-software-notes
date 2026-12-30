#!/usr/bin/env python3
# voice.py WORKSHOP OUTDIR: speak each cue's line with the narrator voice
import sys, os, subprocess, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film
shop, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
total = 0
for c in film.CUES:
    if len(sys.argv) > 3 and c['name'] not in sys.argv[3:]: continue
    wav = os.path.join(out, c['name'] + '.wav')
    subprocess.run([shop + '/shared/voice/speak', wav, c['words']], check=True, capture_output=True, timeout=600)
    w = wave.open(wav); d = w.getnframes() / w.getframerate(); total += d
    print(c['name'], round(d, 2), end='; ', flush=True)
print('total', round(total, 1))
