# host: python -I idle.py JOBFOLDER TAKE -> adds stretches where nothing moves (beyond 0.7 s) to the take's cuts
import sys, json, subprocess, numpy as np
W, take = sys.argv[1], sys.argv[2]
m = json.load(open(W + '/out/%s.json' % take))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', W + '/out/%s.mkv' % take, '-vf', 'fps=10', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
prev = None; still = 0; idle = []; i = 0
while True:
    b = p.stdout.read(480000)
    if len(b) < 480000: break
    a = np.frombuffer(b, np.uint8).astype(np.int16)
    if prev is not None and np.count_nonzero(np.abs(a - prev) > 20) < 3:
        still += 1
    else:
        if still > 7: idle.append(((i - still + 7) / 10, i / 10))
        still = 0
    prev = a; i += 1
cuts = sorted([list(c) for c in m.get('cuts0', m['cuts'])] + [list(c) for c in idle])
merged = []
for a, b in cuts:
    if merged and a <= merged[-1][1]: merged[-1][1] = max(b, merged[-1][1])
    else: merged.append([a, b])
m.setdefault('cuts0', m['cuts']); m['cuts'] = merged
json.dump(m, open(W + '/out/%s.json' % take, 'w'))
dur = dict(l.split() for l in open(W + '/voice/dur.txt'))
s = m['scenes']
for k, (n, t) in enumerate(s[:-1]):
    e = s[k + 1][1]; A = e - t - sum(min(b, e) - max(a, t) for a, b in merged if b > t and a < e)
    print(n, round(A, 1), dur[n], end='; ')
