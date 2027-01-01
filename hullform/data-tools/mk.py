from lib import *; from typed import T
for n in os.environ['N'].split():
    t0=time.time()
    r=s.hull(n,T[n]())
    print(n,[l for l in r.split('\n') if 'written' in l or 'Currently' in l or 'rror' in l or 'ERR' in l][:3],round(time.time()-t0),flush=True)
