import sys,os,time
from hf import *; from v3 import *; from hulls import *
from lib import *
s=Q(speed=float(os.environ.get('SPEED','10'))); s.loose()
try: exec(open(sys.argv[1]).read())
except Problem as e: print('PROBLEM',str(e)[:1200]); shot('problem')
finally: s.close(); sheet(int(os.environ.get('COLS','2')))
