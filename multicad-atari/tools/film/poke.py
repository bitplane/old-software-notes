import sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from st import *
s=ST()
for a in sys.argv[1:]:
    p=a.split(' ',1); k=p[0]; v=p[1] if len(p)>1 else ''
    if k in 'mcr': x,y=map(int,v.split()); s.move(x,y)
    if k=='c': s.click()
    elif k=='r': s.click(3,14)
    elif k=='k': s.key(v); s.wait(0.4)
    elif k=='t': s.type(v,4)
    elif k=='s': s.wait(0.6); s.shot(v)
    elif k=='w': s.wait(float(v))
    elif k=='down': s.xdo('mousedown',1); s.waitv(10)
    elif k=='up': s.xdo('mouseup',1); s.waitv(10)
