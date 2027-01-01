import sys,os; sys.path.insert(0,os.path.expanduser('~/work/input-cad-c64/scripts'))
from c import *
subprocess.run(['bash','scripts/start.sh'])
for i in range(100):
    if os.path.exists('scripts/mon.sock'): break
    time.sleep(.2)
time.sleep(4); print(mon('warp on')[-100:])
for i in range(60):
    time.sleep(5)
    s=''
    try: shot('boot')
    except Exception as e: print(e)
    if i>=int(sys.argv[1]) : break
