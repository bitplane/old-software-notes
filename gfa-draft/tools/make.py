"""make.py NAME...: draw each recipe into NAME.000 (stub, Read image, draw, Save image), picture shots/made/NAME.png"""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from g import *
import recipes
(W/'shots/made').mkdir(exist_ok=True)
boot()
for n in sys.argv[1:]:
    t=time.time()
    try:
        name = recipes.NAMES.get(n, n)
        stub(name); read(name)
        recipes.R[n]()
        leave(); park(); shot('made/'+name, .8)
        save()
        d=(ST/(name+'.000')).read_bytes()
        print(name, len(d), d[:12].hex(), int(time.time()-t), flush=True)
    except Exception as e:
        print('FAIL', n, repr(e), flush=True); shot('fail_'+n); break
quit()
