# menukeys.py Menu.Item[.Sub] - where to click, and the keys that walk down to the item
import re,sys,os
T=sys.argv[1].split('.')
for l in open(os.path.dirname(os.path.realpath(__file__))+'/menu.txt'):
    h,items=l.split(':'); n,x=h.split()
    if n!=T[0]: continue
    I=re.findall(r'(\w+)(?:\(([^)]*)\))?',items); k=[i[0] for i in I].index(T[1]); K=['Down']*(k+1)
    if len(T)>2: K+=['Right']+['Down']*I[k][1].split(',').index(T[2])
    print(x,*K)
