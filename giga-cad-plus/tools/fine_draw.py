# draw.py NAME... : each drawing from the snapshot 'flat' (empty object, 2D editor grid open), saved as ob.NAME
import sys,time,os,traceback; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib'); sys.path.insert(0,__file__.rsplit('/',1)[0])
import vc; from vc import *
import recipes
vc.start()
for n in sys.argv[1:]:
    t0=time.time()
    try:
        vc.undump(recipes.START.get(n,'flat')); time.sleep(0.3)
        recipes.R[n](); 
        if n not in recipes.NOSAVE: vc.save(n)
    except Exception: print(n, 'FAIL', traceback.format_exc()[-600:])
    print(n, int(time.time()-t0), 's', flush=True)
