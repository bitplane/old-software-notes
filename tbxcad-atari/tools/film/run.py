"""run.py CODE...: executes drive code with s = ST() (rehearsal)"""
import sys, time
from st import *
s = ST()
exec(open(__import__('os').path.join(str(W), 'scripts/lib.py')).read())
for a in sys.argv[1:]: exec(a)
print('pointer', s.pos())
