"""reopen.py NAME...: restart, Read image each, picture shots/re/NAME.png and the selector's current name shots/re/NAME.sel.png"""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from g import *
(W/'shots/re').mkdir(exist_ok=True)
def settle(limit=30):
    last=None; t=time.time()
    while time.time()-t<limit:
        d=crop('548x358+72+40')
        if d==last: return
        last=d; time.sleep(.8)
boot()
for n in sys.argv[1:]:
    try:
        read(n, 1.5); settle(); park(); shot('re/'+n, .6)
        menu('File',61,1.5)
        if asking(): click(351,231,w=1.2)
        (W/'shots/re'/(n+'.sel.png')).unlink(missing_ok=True)
        subprocess.run(['import','-display',':518','-window','root','-crop','210x18+165+110',str(W/'shots/re'/(n+'.sel.png'))],check=True)
        click(323,360,w=1.0)
        print(n, flush=True)
    except Exception as e:
        print('FAIL', n, repr(e), flush=True); break
quit(); print('END', flush=True)
