"""length.py - works out how long the film will be from the rehearsal's marks (shots/s*.json) and the voice. MOST: the most that hand work is sped up"""
import json
MOST=dict(c4=2,c5=2,c7=2.2,c8=1.6,f2=1.9,f2b=2.6,e1=1.8,g1=1.3); STD=1.5; GAP=.38
V=json.load(open('voice/sent.json')); A={}
for s in ('s1','s2','s3','s4'):
    cur=None; skip=False
    m=json.load(open(f'shots/{s}.json'))
    for (n,a),(_,b) in zip(m,m[1:]):
        if n=='(': skip=True; continue
        if n==')': skip=False
        else: cur=n.split('.')[0]; skip=False
        A[cur]=A.get(cur,0)+b-a
T=0; rows=[]
for l in open('plan/script.txt'):
    if l[0]=='#': continue
    c,i,t,x=l.rstrip('\n').split('|'); v=V[i][-1]+GAP; a=A.get(i,0); k=MOST.get(i,STD); sp=max(1,min(k,a/v)); d=max(v,a/sp)
    if i=='k4': d+=3
    rows.append((i,T,a,sp,V[i][-1],d-V[i][-1])); T+=d
for r in rows: print('%-4s %d:%04.1f  hand %5.1f  x%.2f  voice %5.1f  quiet %4.1f'%(r[0],*divmod(r[1],60),*r[2:]))
print('film %d:%04.1f with a 3 s end card'%divmod(T+3,60))
