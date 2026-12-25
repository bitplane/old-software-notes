# screens.py NAMES... - opens each of our drawings, shows all of it and takes a picture of the drawing area
import sys,os; sys.path.insert(0,os.path.expanduser('~/tmp/megacad-learn/tools')); from mc import *
for n in sys.argv[1:]:
    home(); men('rys','load'); waitbox(); nap(.3); typ(f'C:\\D\\{n}.PRT'); key('Return'); nap(.9)
    if boxopen(): shot('lost'); print('box',n); key('Escape'); break
    move(500,300); key('a'); nap(.6); move(500,752); nap(.2); shot('scr_'+n.lower(),'932x672+91+61'); print(n,end=' ',flush=True)
