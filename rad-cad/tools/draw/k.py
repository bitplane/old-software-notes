import sys,time,os; sys.path.insert(0,os.path.expanduser('~/work/rad-cad-data'))
from radlib import *
s=Rad(speed=3)
def shot(n): s.move(625,440); time.sleep(.2); grab().save(f'{D}/shots/{n}.png')
L=((100,100),(200,100),(200,140),(140,140),(140,220),(100,220))     # the L
def base(): s.clear(); s.poly('Closed',*L)
def done(n): shot(n); s.save(n); print('saved',n,flush=True)
def run(f):
    try: f()
    except Problem as e: print('PROBLEM',e); grab().save(D+'/shots/problem.png')
    finally: s.close()
