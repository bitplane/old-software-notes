# split.py: after the take, gives long silent stretches lines of their own (marks put into takes/take.json)
import json, os, shutil
W = __file__.rsplit('/', 2)[0] + '/'
S, K = 71.47, .35
if not os.path.exists(W + 'takes/take.orig.json'): shutil.copy(W + 'takes/take.json', W + 'takes/take.orig.json')
d = json.load(open(W + 'takes/take.orig.json')); m = d['marks']
sk = [(a + int(S * K / 2), b - int(S * K / 2)) for a, b in d['skips'] if b - a > S * K * 1.5]
for new, old, t in (('37b', '37', 10.4), ('40b', '40', 9.0), ('40c', '40', 22.0)):
    a = dict(map(tuple, m))[old]; f = a + t * S
    for x, y in sk:
        if x >= a and f >= x: f += y - x
    m.append([new, int(f)]); m.sort(key=lambda p: p[1])
json.dump(d, open(W + 'takes/take.json', 'w'))
