"""dxfpts.py FILE.dxf - the entities, one a line, with group codes"""
import sys
l=[x.strip() for x in open(sys.argv[1],encoding='cp1252')]; p=list(zip(l[::2],l[1::2])); on=0; o=[]
for i,(a,b) in enumerate(p):
    if a=='2' and p[i-1]==('0','SECTION'): on=b in ('ENTITIES','BLOCKS')
    elif on and a=='0': o.append(b)
    elif on and o: o[-1]+=' %s=%s'%(a,b)
print('\n'.join(o))
