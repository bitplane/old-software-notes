import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from dwread import read
for o in read(sys.argv[1])['objects']:
    if o['kind']!='Group' and (len(sys.argv)<3 or o.get('Phase')==sys.argv[2]): print([tuple(round(c*12,2) for c in v[:3]) for v in o['verts'][4:]])
