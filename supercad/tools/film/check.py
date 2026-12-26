#!/usr/bin/env python3
"""check.py FILE - reads the finished drawing and works out every gap from its own numbers, in units (4 = 1 mm)"""
import sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/supercad-learn/tools')); import supercad as s
bad=[]; o=s.read(open(sys.argv[1],'rb').read(),sys.argv[1],bad); L=o['layers']; f=o['files'].get(1,{})
print('complaints:',bad,'| symbols left:',{k:v['name'] for k,v in f.items()})
b=[(r['x1']/4,r['y1']/4,r['x2']/4,r['y2']/4) for r in L[1]['records'] if r['kind']=='fbox']; wl,wr,lid,floor=b[:4]; board=b[-1]
fr=sorted((r['x']/4-13.5,r['x']/4+13.5,r['y']/4-116,r['y']/4+116) for r in L[2]['records'] if r['kind']=='place' and r['symbol'] in f and f[r['symbol']]['name']=='FRAME')
n=[r for r in L[2]['records'] if r['kind']=='place' and r['symbol'] not in f]
print('inside',wr[0]-wl[2],'x',floor[1]-lid[3],'| frames',len(fr),'| copies of the block that nothing shows any more',len(n),'| board',board[2]-board[0])
e=[wl[2]]+[v for q in fr for v in q[:2]]+[board[0]]; print('gaps across:',[e[i+1]-e[i] for i in range(0,len(e),2)],'| board to wall',wr[0]-board[2])
print('over:',[q[2]-lid[3] for q in fr],'under:',[floor[1]-q[3] for q in fr])
pats=[r['pattern'] for r in L[1]['records'] if r['kind']=='fbox']; want=[25,25,31,31,8,8,26]
fp=[r['pattern'] for v in f.values() if v['name']=='FRAME' for r in v['records'] if r['kind']=='fbox']
print('hatches of the box',pats,'right' if pats==want else 'WRONG, want %s'%want,'| of the frame',fp,'right' if fp==[27,27] else 'WRONG, want [27, 27]')
t={r.get('text'):(r['x']/4,r['y']/4) for r in L[3]['records'] if 'text' in r}; print('texts',len(t),sorted(t,key=str))
print('lines on layer 3',[(r['x1']/4,r['y1']/4+18,r['x2']/4,r['y2']/4+18) for r in L[3]['records'] if r['kind']=='line'])
