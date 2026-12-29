# run.py SCRIPT : runs SCRIPT with h, the driver
import sys,time,math,os; sys.path.insert(0,os.path.expanduser('~/work/introcad-data'))
from amiga import *
from icad import *
h=Icad(speed=2.2)
def shot(n,full=False):
    im=grab(); (im if full else im.crop((OX,OY,OX+640,OY+400))).save(f'{D}/sh/{n}.png')
try: exec(open(sys.argv[1]).read())
except Problem as e: print('PROBLEM',e); shot('problem',True)
finally: h.close()
