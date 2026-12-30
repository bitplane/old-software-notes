import json
L=json.load(open('takes/A.json')); on=False
for e in L:
    if e[1]=='say': on=e[2]=='b3'
    elif on and e[1]=='cam' and e[4]==480: e[2:5]=[320,210,580]
json.dump(L,open('takes/A.json','w'))
L=json.load(open('takes/I3.json'))
for e in L:
    if e[1]=='cam' and e[4]==340: e[2:5]=[320,245,420]
json.dump(L,open('takes/I3.json','w'))
s=open('scripts/cut.py').read().replace("d=min(.08,d+.03/FPS) if quiet>FPS","d=min(.09,d+.045/FPS) if quiet>.8*FPS")
open('scripts/cut.py','w').write(s)
