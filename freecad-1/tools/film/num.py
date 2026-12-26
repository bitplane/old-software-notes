# num.py - the two typed picture numbers again (54 in the first try, 99 in the second), with the pointer moved off the number afterwards
from win import *
def at(n): os.environ["STEP"]=n
for f,n in (("GARAGE1",54),("GARAGE2",99)):
    at("x"); fresh(); wide(); open_(f); zoom(); anim(); frame(1); fm("mv:1190,690","w:.5"); at("n%d"%n); fm(CUR,"w:.4","k:End shift+Home","t:%d"%n,"k:Return","w:.3","mv:1190,690","w:2.5"); shot("n%d"%n)
