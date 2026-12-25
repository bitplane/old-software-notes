#!/usr/bin/env python3
"""di.py A [B] - words of A that aren't zero (or that differ from B), as block.word: value"""
import sys,struct
def W(p): b=open(p,'rb').read(); return struct.unpack('<%di'%(len(b)//4),b[:len(b)//4*4]),len(b)
a,n=W(sys.argv[1]); print(sys.argv[1],n,'bytes',n/2000,'blocks')
b=None
if len(sys.argv)>2 and sys.argv[2]!='-': b,m=W(sys.argv[2]); print('against',sys.argv[2],m)
only=[int(x) for x in sys.argv[3:]]
for k in range(0,len(a),500):
    if only and k//500+1 not in only: continue
    r=[]
    for i in range(k,min(k+500,len(a))):
        o=b[i] if b and i<len(b) else 0
        if a[i]!=o: r.append(f'{i-k+1}:{a[i]}'+(f'<{o}' if b and o else ''))
    print('B%d'%(k//500+1),' '.join(r))
