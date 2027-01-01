# batch.py NAME... : from the first menu, make each spec; on trouble restart the program and go on
import sys, os, time, traceback, subprocess
sys.path.insert(0, os.path.expanduser('~/work/cpc-cobra-3d-studio/scr'))
import d
from specs import *
def boot():
    subprocess.run(['bash', d.W+'/scr/boot.sh'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); d.warped = False; d.focus()
d.focus()
if not is_first(): boot()
for n in sys.argv[1:]:
    for go in (1, 2):
        t = time.time()
        try:
            build(n, S[n]); print('made', n, int(time.time()-t), flush=True); break
        except (SystemExit, Exception) as e:
            print('FAIL', n, e, flush=True); boot()
print('end', flush=True)
