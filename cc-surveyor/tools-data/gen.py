from d import *
from defs import DEFS
for name in sys.argv[1:]:
    try:
        fresh(); step,tog,what=DEFS[name]; s.toggles(tog); step(); save(name.upper())
        print('ok',name,[l.strip('~ ') for l in lines()[1:19] if l.strip('~ ')][-3:],flush=True)
    except Problem as e:
        print('PROBLEM',name,e); sh('problem-'+name); txt(); break
