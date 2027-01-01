"""ed.py: BASE with one thing changed, typed into the open hull. name: (section, {index: value})"""
from lib import *
E={'VC05':(3,{'2.4':.5}),'VC00':(3,{'2.4':0}),'VC01':(3,{'2.4':.1}),'VC2':(3,{'2.4':2}),'VCNEG':(3,{'2.4':-.2}),
 'SC02':(3,{'2.3':.2}),'SCNEG':(3,{'2.3':-.2}),'TOPCTL':(3,{'1.3':.3,'1.4':.7}),
 'OUTPT':(3,{'2.1':.45}),'UPPT':(3,{'2.2':-.15}),'SECTPOS':(3,{'0.0':2.5}),
 'KEELOUT':(3,{'3.1':.1}),'KEELNEG':(3,{'3.1':-.1}),'TUMBLE':(3,{'1.1':.3}),'STEMFWD':(1,{'1.1':.5})}
for n in os.environ['N'].split():
    t0=time.time(); sec,v=E[n]
    s.load('BASE'); s.change(sec,v); r=s.save(n)
    print(n,[l for l in r.split('\n') if 'written' in l],round(time.time()-t0),flush=True)
