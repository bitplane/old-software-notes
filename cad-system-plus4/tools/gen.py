# python3 -I gen.py NAME...  -> prints a bash script that types each body into the program and saves it
import sys, os
exec(open(os.path.join(os.path.dirname(__file__),'bodies.py')).read())
def num(v):
    s=repr(float(v)) if not float(v).is_integer() else str(int(v))
    return s.replace('0.','.',1) if s.lstrip('-').startswith('0.') else s
def datalines(start,items):
    out=[];cur=[];n=start
    for it in items:
        if cur and len(','.join(cur+[it]))>60: out.append(f'{n} data {",".join(cur)}'); n+=1; cur=[]
        cur.append(it)
    out.append(f'{n} data {",".join(cur)}'); return out
M=lambda k:"\\x11"*k+"\\x0d"
a=[]
for name in sys.argv[1:]:
    p,e=B[name]
    for l in datalines(8020,[num(v) for q in p for v in q]+['999'])+datalines(9020,[str(v) for v in e]+['999']):
        a+=[f'k:{l}\\x0d','s:1']
    a+=['k:run\\x0d','s:3','m:warp on',f'k:{M(2)}','s:2',f'k:{M(3)}','s:2',f'k:{M(5)}','s:2','k:2','s:1',f'k:{name}\\x0d','s:5','m:warp off','s:2',
        f'p:saved-{name}','k:\\x20','s:2',f'k:{M(6)}','s:2',f'p:ready-{name}']
print('#!/bin/bash')
print('bash $HOME/work/cad-system-plus4/scripts/d.sh \'m:warp off\' \'k:\\x20\' s:2 \'k:\\x11\\x11\\x11\\x11\\x11\\x11\\x0d\' s:2 '+' '.join("'"+x+"'" for x in a))
