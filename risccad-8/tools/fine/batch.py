#!/usr/bin/env python3
"""batch.py FILE - make drawings from lines "name|steps" (steps of dr.py, spaces between, _ for a space in typed text).
Each starts from a blank drawing; "+name|steps" goes on from the one before. "-|steps" does something without saving."""
import sys,time,dr
dirty=True
for l in open(sys.argv[1]):
    l=l.strip()
    if not l or l[0]=='#': continue
    n,s=l.split('|',1); go=n[0]=='+'; n=n.lstrip('+'); print('##',n,flush=True)
    try:
        if not go and n!='-': dr.do('NEW' if dirty else 'NEW:c'); dirty=True
        for c in s.split(): dr.do(c.replace('_',' ') if c[:2] in('t:','u:') else c)
        if n!='-':
            if '!' not in s: dr.b.do('s:made-'+n)
            dr.do('SAVE:'+n); dirty=False
    except SystemExit as e: print('ERROR',n,e,flush=True)
print('DONE',flush=True)
