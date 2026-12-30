# one-off driving while exploring: do.py OUTNAME 'python statements using drv'
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
import drv; from drv import *
drv.REC = False
exec(sys.argv[2])
import time; time.sleep(1); grab(drv.W + '/shots/' + sys.argv[1] + '.png')
