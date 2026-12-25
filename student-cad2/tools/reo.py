# opens drawings again after a restart, up to four, and takes their pictures at factor 1.0
from cad import *
def load(n,f=1):
    hand(); do('k:Control_L+n','w:1.4','k:Escape','t:'+n+'.ZEI','k:Return','w:2.5'); none()
    if f: do('i:Z,5','c:243,238','k:Return','w:1.2'); none()
    else: do('k:Control_L+x','w:1.2','c:616,200','w:.6','k:Control_L+x','w:1.2')
    shot('re_'+n.lower())
def go(*a):
    for n in a: load(n)
