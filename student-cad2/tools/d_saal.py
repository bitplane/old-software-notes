# test data from the film's hall: one row of long tables, and the chair, the table and the row as macro files. HALLROW.. are copies of the film's HALL.ZEI
from hallbase import *
def open_(n): hand(); do('k:Control_L+n','w:1.4','k:Escape','t:'+n+'.ZEI','k:Return','w:3'); cad.EMPTY=(606,143); settle(); factor(3); settle(); factor(3); settle(); none(); shot('t0')
open_('ONEROW')
pick(*I(3990,4200)); shot('t2'); do('i:E,6','w:.9','k:Return','w:1'); none()                       # the second row goes
pick(*I(510,6930)); shot('t3'); do('k:Control_L+w','w:1','k:Escape','t:4 x 8 = 32','k:Return','w:.8'); none()
do('k:Control_L+x','w:1.2'); factor(3); save(); none(); shot('t1')
