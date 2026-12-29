import sys
from lib import *
keep=('MARK01','MACF01','BIGX01','BIGX02')
names=sys.argv[1:]
for i,n in enumerate(names):
    if i%4==0: start()
    hand(); do('k:Control_L+n','w:1.2','k:Escape','t:'+n+'.ZEI','k:Return','w:2.5','i:Z,5','c:243,238','k:Return','w:1')
    if n not in keep: none()
    shot('re_'+n)
    if n.startswith('BIGX'): none(); do('k:Control_L+x','w:2.5'); shot('re_'+n+'_page')
    print(n,flush=True)    # left open: after closing, the next Control+N gets lost
