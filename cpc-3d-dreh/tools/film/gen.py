#!/usr/bin/env python3
# gen.py OUT: write the MAME step list from film.py
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film
out = ['W 3']
for c in film.CUES:
    out.append('M ' + c['name']); out += c['steps']
out.append('M done')
open(sys.argv[1], 'w').write('\n'.join(out).replace('~', ';') + '\n')
