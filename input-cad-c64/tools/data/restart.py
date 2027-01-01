import sys,os; sys.path.insert(0,os.path.expanduser('~/work/input-cad-c64/scripts'))
from c import *
try: mon('quit'); time.sleep(3)
except OSError as e: print(e)
exec(open('scripts/boot.py').read())
