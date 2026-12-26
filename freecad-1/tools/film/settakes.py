"""settakes.py - the best take of each line into work/takes.json: the one that the recogniser heard right; of several, the one of middle length"""
import json,wave,choose
HAND=dict(a1='a1.18',b3='b3.13',j1='j1.11'); T={}
for i in choose.L:
    R=choose.O[i]; m=max(r[0] for r in R); g=[]
    for r in R:
        if r[0]==m:
            with wave.open(f'takes/{r[1]}.wav') as w: g.append((w.getnframes()/w.getframerate(),r[1]))
    T[i]=HAND.get(i) or sorted(g)[len(g)//2][1]
json.dump(T,open('work/takes.json','w'),indent=0)
