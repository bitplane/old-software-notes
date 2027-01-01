import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pc3lib import *
s=PC(speed=4)
def shot(n='now'): grab().resize((640,480)).save(f'{D}/shots/{n}.png')
try: exec(open(sys.argv[1]).read())
except Problem as e: print('PROBLEM',e); shot('problem'); sys.exit(1)
finally: s.close()
