import sys,os,time
sys.path.insert(0,os.path.expanduser('~/work/draftchoice'))
from studio import *
W=D
awake(1); s=Studio(speed=6)
def shot(n): grab().save(f'{W}/shots/{n}.png')
if os.environ.get("COLD"): s.start()
try: exec(open(sys.argv[1]).read())
except Problem as e: print('PROBLEM',str(e)[:300]); shot('problem')
finally: s.close(); awake(0)
