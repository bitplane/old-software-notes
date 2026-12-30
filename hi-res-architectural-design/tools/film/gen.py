# python3 -I gen.py : write steps1.txt steps2.txt from film.py and the voice lengths
import sys, os, wave, re
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W + '/tools')
from film import CUES
def vlen(i):
    w = wave.open(W + '/voice/%s.wav' % i); return w.getnframes() / w.getframerate()
for take in (1, 2):
    o = ['SKIP 1', 'W 22', 'SKIP 0']        # the boot
    for i, t, head, steps in CUES:
        if t == take: o += ['C %s %.2f' % (i, vlen(i) + .7)] + [('C %s %.2f' % (s.split()[1], vlen(s.split()[1]) + .7)) if s.startswith('C ') else s for s in steps]
    open(W + '/steps%d.txt' % take, 'w').write('\n'.join(o + ['W 1', 'M']) + '\n')
