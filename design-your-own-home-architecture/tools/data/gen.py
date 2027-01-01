#!/usr/bin/env python3
"""gen.py NAME... : step file that draws and saves each drawing (save() also takes the picture).
The first Save box after a start takes long to come up."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import draw
def save(n, first=False): return ['oa s','w %d' % (30 if first else 9),f't {n.title()}','w 1','k Return','w %d' % (30 if first else 16),f's {n}']
out=[]
for i,n in enumerate(sys.argv[1:]): out += ['oa n','w 8'] + draw.D[n] + ['w 3'] + save(n, i==0) + getattr(draw,'AFTER',{}).get(n,[])
print('\n'.join(out))
