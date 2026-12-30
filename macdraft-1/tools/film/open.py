# Fresh boot: close the sticky note, fold the control strip, open the MacDraft folder.
from mac import *
dbl(600,48,3) if False else None
click(20,33,1); click(10,37,1.5)
click(145,468,1)
click(600,66,.5); cmd('o',2.5)
typ('MacDraft',.08); cmd('o',3)
shot('folder')
