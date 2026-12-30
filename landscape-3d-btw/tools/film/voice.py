import os, subprocess, wave, json
W = os.environ['FILM_WORK']; d = {}
old = {}
if os.path.exists(W + '/voice/text.json'): old = json.load(open(W + '/voice/text.json'))
new = {}
for l in open(W + '/tools/script.tsv'):
    k, t = l.rstrip('\n').split('\t', 1); new[k] = t
    if old.get(k) != t or not os.path.exists(f'{W}/voice/{k}.wav'):
        subprocess.run([os.environ['WORKSHOP'] + '/shared/voice/speak', f'{W}/voice/{k}.wav', t], check=True, capture_output=True, timeout=200)
    w = wave.open(f'{W}/voice/{k}.wav'); d[k] = w.getnframes() / w.getframerate()
json.dump(new, open(W + '/voice/text.json', 'w'))
json.dump(d, open(W + '/voice/dur.json', 'w'), indent=1)
print({k: round(v, 1) for k, v in d.items()}, 'total', round(sum(d.values()), 1))
