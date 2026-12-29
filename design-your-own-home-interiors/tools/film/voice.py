"""voice.py : one wav per line of script.txt, only where the text changed; the intro is spoken over the last picture"""
import re, subprocess, json, os, wave
H = os.path.dirname(os.path.abspath(__file__)); SPEAK = '~/oldcad-data/shared/voice/speak'
INTRO = "The grange hall's closing, and its piano is coming to our front parlor. It takes four men to carry it. So I want to know where it goes before they've got hold of it."
L = [('intro', INTRO)] + [(m[1], m[2]) for m in re.finditer(r'^= (\S+) \| (.+)$', open(H+'/script.txt').read(), re.M)]
try: old = json.load(open(H+'/voice.json'))
except OSError: old = {}
new = {}
for k, t in L:
    f = f'{H}/voice/{k}.wav'
    if old.get(k, {}).get('text') != t: subprocess.run([SPEAK, f, t], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with wave.open(f) as w: new[k] = dict(text=t, sec=round(w.getnframes()/w.getframerate(), 2))
    print(k, new[k]['sec'])
json.dump(new, open(H+'/voice.json', 'w'), indent=1); print('total', sum(v['sec'] for v in new.values()))
