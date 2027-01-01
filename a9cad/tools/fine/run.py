# python3 -B run.py NAME... : draw, save as dxf, dwg and emf, close; prints one line each
import sys,os,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gen import *
if not alive(): start(wait=10)
for n in sys.argv[1:]:
    t=time.time()
    new(); R[n](); k('Escape'); ext(); m(900,700); w(0.3); shot(W+'/shots/c_%s.png'%n,'739x572+52+79'); saveall(n); 
    ok=[e for e in ('dwg','dxf','emf') if os.path.exists(D+'/%s.%s'%(n,e))]
    close(); k('n',t=0.4)
    print(n,','.join(ok),int(time.time()-t),flush=True)
