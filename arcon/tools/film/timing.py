#!/usr/bin/python3
"""timing.py [-v] - adds up the rehearsal: seconds of steps for each line of the script, its voice, and the film's length at the speeds in plan/speeds.txt"""
import re,sys
V={l.split()[0]:float(l.split()[1].rstrip('s')) for l in open('voice.txt')}
S={}; 
try: S={l.split()[0]:float(l.split()[1]) for l in open('plan/speeds.txt') if l.strip()}
except FileNotFoundError: pass
T={}; cur=None; parts=[]
for l in open('run.log'):
    if l[0]=='#': cur=l[1:].split()[0]; parts.append([cur,l[1:].split(' ',1)[1].strip(),0.])
    elif cur:
        m=re.match(r' *([\d.]+) +([\d.]+)  (.*)',l)
        if m and not m[3].startswith(('shot','view')): T[cur]=T.get(cur,0)+float(m[2]); parts[-1][2]+=float(m[2])
if '-v' in sys.argv:
    for p in parts: print(f'{p[0]:4}{p[2]:6.1f}  {p[1]}')
t=0; ch=None
for i,v in V.items():
    s=T.get(i,0)/S.get(i,1); d=max(v,s)+.6; print(f'{i} start {int(t//60)}:{t%60:04.1f} voice {v:5.1f} steps {T.get(i,0):5.1f} x{S.get(i,1)} -> {s:5.1f}  quiet {max(0,s-v)+.6:4.1f}'); t+=d
print('voice',round(sum(V.values()),1),'steps',round(sum(T.values()),1),'end of speech',f'{int(t//60)}:{t%60:04.1f}')
