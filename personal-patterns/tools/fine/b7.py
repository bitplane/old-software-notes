import sys
from piece import *
load('plain-a.mes'); click(350,278); time.sleep(2.5)
if has('Personal Patterns'): key('Return'); time.sleep(1.5)
click(561,459); time.sleep(0.8)
to_drawing(sys.argv[1], (664,428))
