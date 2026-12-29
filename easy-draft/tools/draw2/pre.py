import sys,time,os; sys.path.insert(0,os.path.expanduser('~/work/easy-draft-data'))
from edlib import *
s=Easy(speed=3)
def shot(n): s.ready(); s.move(636,476); time.sleep(.5); grab(720).save(f'{D}/shots/{n}.png')
def done(n): s.save(n); shot(n); print('saved',n,flush=True)
def fail():
    grab(720).save(f'{D}/shots/problem.png'); print(say())
