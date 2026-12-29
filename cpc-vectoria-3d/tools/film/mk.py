#!/usr/bin/env python3
"""mk.py TAKE "tokens": short words -> TAKE/steps.txt.  KEY or KEY*N (r=Return u d l R=right, digits, i, k), w:SEC s:NAME t:TEXT q:KEY*N (fast)"""
import sys, os
K=dict(r='ret',u='up',d='down',l='left',R='right')
GAP=float(os.environ.get('GAP','.2'))
def conv(toks):
    out=[]
    for c in toks.split():
        if c[:2]=='w:': out.append('W '+c[2:])
        elif c[:2]=='s:': out.append('S '+c[2:])
        elif c[:2]=='t:': out.append('T '+c[2:])
        elif c[:5]=='disk:': out.append('DISK '+c[5:])
        elif c[:2]=='m:': out.append('M '+c[2:])
        else:
            op='K'
            if c[:2]=='q:': op='Q'; c=c[2:]
            k,_,n=c.partition('*')
            for _ in range(int(n or 1)): out+=[op+' '+K.get(k,k)]+(['W %g'%GAP] if op=='K' else [])
    return out
BOOT='w:3 t:|cpm r w:25 s:cpm disk:vec.dsk w:2 t:vectoria r w:20 s:title space w:25 s:main '
if __name__=='__main__':
    t=os.path.expanduser('~/work/cpc-vectoria-3d/')+sys.argv[1]; os.makedirs(t,exist_ok=True)
    open(t+'/steps.txt','w').write('\n'.join(conv(BOOT+sys.argv[2]))+'\n')
