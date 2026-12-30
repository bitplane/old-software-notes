#!/usr/bin/env python3
# gen.py OUT: write the MAME step list from film.py (markers name each cue)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film
K = dict(ret='Return', esc='Esc', up='↑', down='↓', left='←', right='→')
out = ['W 4']
for c in film.CUES[:[c['name'] for c in film.CUES].index(sys.argv[2]) + 1 if len(sys.argv) > 2 else None]:
    out.append('M ' + c['name'])
    for s in c['steps']:
        if s in K: out.append('K ' + K[s])
        elif s.startswith('t:'): out.append('T ' + s[2:])
        elif s.startswith('w:'): out.append('W ' + s[2:])
        elif s.startswith('s:'): out.append('S ' + s[2:])
        elif s.startswith('disk:'): out.append('DISK ' + s[5:])
        else: raise SystemExit('bad step ' + s)
if len(sys.argv) < 3: out.append('M done')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
