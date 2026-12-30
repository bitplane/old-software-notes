# keeps VICE stopped between jobs; runs cmd/*.py one after another (rehearsing and recording)
import os,sys,time,glob,traceback,contextlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from vice import *
v=Vice(); G=dict(globals()); G['v']=v
open(W+'/cmd/ready','w').close()
while True:
    fs=sorted(glob.glob(W+'/cmd/*.py'))
    if not fs: time.sleep(.2); continue
    f=fs[0]
    with open(f[:-3]+'.tmp','w') as o, contextlib.redirect_stdout(o), contextlib.redirect_stderr(o):
        try: exec(compile(open(f).read(),f,'exec'),G)
        except Exception: traceback.print_exc()
    os.rename(f,f+'.done'); os.rename(f[:-3]+'.tmp',f[:-3]+'.out')
    if G.get('STOP'): break
v.quit()
