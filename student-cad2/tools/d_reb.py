from hallbase import *
LIST=[('CHAIR',3),('TABLE',3),('ROW',3)]
for n,f in LIST:
    hand(); do('k:Control_L+n','w:1.4','k:Escape','t:'+n+'.ZEI','k:Return','w:3'); settle(); cad.EMPTY=(606,143)
    if not f: do('i:Z,5','l:243,238','k:Return','w:1.2'); settle(); none()
    if f: factor(f); settle(); factor(f); settle(); none()
    shot('re_'+n.lower())
