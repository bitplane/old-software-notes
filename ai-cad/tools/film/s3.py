from rec import *
t=time.time()
for c in 'ai21': key(c)
key('Return',3.0); a=[grab()]
start('trav2')
def T(s, n=0.4): typ(s, settle=n); a.append(grab())
T('E'); T('W',0.8)
for s in (('S1','33.1100','17.09'),('S2','67.3300','13.27'),('S3','56.0400','23.96')):
    for q in s: typ(q, settle=0.6)
    a.append(grab())
save(); sheet('b3', a, 2); print(time.time()-t)
start('reg1'); press(*F(7), 1.0); a.append(grab()); wait(0.5); save(); sheet('b3', a, 2); print(time.time()-t)
