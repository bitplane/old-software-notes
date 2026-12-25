#!/usr/bin/python3 -I
# mk.py PLANS [NAME...] - make scr/NAME.scr from the plans; each loads the empty base, draws, saves NAME.FCW
import sys,os
W=os.path.expanduser('~/tmp/fastcad-32-learn/'); P={}; n=None
for l in open(W+sys.argv[1]):
    l=l.rstrip('\n')
    if l.startswith('== '): n=l[3:].split()[0]; P[n]=[]
    elif n and l and not l.startswith('//'): P[n].append(l)
for n in (sys.argv[2:] or P):
    o=['LOADM C:\\FCWORK\\BASE.FCW']+P[n]; ext=[x for x in o if x.startswith('NOSAVE')]; o=[x for x in o if not x.startswith('NOSAVE')]
    if not ext: o.append(f'SAVEASM C:\\FCWORK\\{n.upper()}.FCW')
    open(W+f'scr/{n}.scr','w',newline='').write(''.join(x+'\r\n' for x in o)); print(n,end=' ')
