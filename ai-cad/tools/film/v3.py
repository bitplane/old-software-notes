from rec import *
for c in 'ai21': key(c)
key('Return', 3.0); wait(1); shot('v3a')
start('trav1'); wait(0.3)
typ('E', settle=0.8); typ('W', settle=1.0)
for s in (('S1','33.1100','17.09'),('S2','67.3300','13.27'),('S3','56.0400','23.96')):
    for q in s: typ(q, settle=0.7)
    wait(0.5)
save(); shot('v3b')
