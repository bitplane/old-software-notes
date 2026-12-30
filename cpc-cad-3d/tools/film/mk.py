#!/usr/bin/env python3
"""mk.py TAKE "tokens": short words -> TAKE/steps.txt.
KEY or KEY*N (r=Return u d l R=right, copy, tab, f0-f9, letters, digits); w:SEC wait; s:NAME snapshot; t:TEXT type (_ = space);
h:KEY:FRAMES hold (50 a second); g:X,Y steer the cross there, sideways first; G:X,Y the same, up/down first;
v:a,b,c,... type answers, each with Return (empty = 0)"""
import sys, os
K=dict(Ret='ret',U='up',Dn='down',Lf='left',R='right')
GAP=float(os.environ.get('GAP','.2'))
def conv(toks):
    out=[]
    for c in toks.split():
        if c[:2]=='w:': out.append('W '+c[2:])
        elif c[:2]=='s:': out.append('S '+c[2:])
        elif c[:2]=='t:': out.append('Y '+c[2:].replace('_',' '))
        elif c[:2]=='m:': out.append('M '+c[2:])
        elif c[:2]=='D:': out.append('D '+c[2:])
        elif c[:2]=='h:': k,n=c[2:].split(':'); out.append('H %s %s'%(K.get(k,k),n))
        elif c[:2] in('g:','G:'): out.append('G '+c[2:].replace(',',' ')+(' 0' if c[0]=='g' else ' 1'))
        elif c[:2]=='v:':
            for a in c[2:].split(','): out+=(['Y '+a] if a else [])+['W .3','H ret 6','W .5']
        else:
            k,_,n=c.partition('*')
            for _ in range(int(n or 1)): out+=['H %s 6'%K.get(k,k),'W %g'%GAP]
    return out
BOOT='w:3 t:run"dim Ret w:14 space w:2 2 w:27 s:boot '
if __name__=='__main__':
    t=os.path.join(os.environ.get('W','.'),sys.argv[1]); os.makedirs(t,exist_ok=True)
    open(t+'/steps.txt','w').write('\n'.join(conv(BOOT+sys.argv[2]))+'\n')
