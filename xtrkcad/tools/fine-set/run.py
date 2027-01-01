import sys
from drv import *
import sets
for n in sys.argv[1:]:
    new(); sets.D[n](); save(n+'.xtc'); shot('s_'+n,'1060x600+20+128'); print(body(n+'.xtc')[:int(os.environ.get('CUT','600'))])
