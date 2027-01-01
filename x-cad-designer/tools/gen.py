# gen.py MODE [NAME...] > startup file.  MODE make: draw and save each.  MODE hpgl: open each saved file and plot it.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from drawings import D
mode=sys.argv[1]; want=sys.argv[2:]
out=['open menu name menus:tutorial']
for e in D:
    n=e['name']
    if want and n not in want: continue
    if mode=='make': out+=e['cmds']+[f'close drawing name drawings:{n}']
    else: out+=[f'open drawing name drawings:{n}',f'plot hpgl to drawings:{n}.hpgl',f'close drawing name drawings:v_{n}']
sys.stdout.buffer.write(('\n'.join(out)+'\n').encode('latin-1'))
