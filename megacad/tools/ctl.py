#!/usr/bin/env python3
# ctl.py stop|cont|kill - acts on the processes that start.sh made (their ids in *.pid) and everything under the sandbox
import os,sys,signal
D=os.path.dirname(os.path.abspath(__file__))
def tree(root):
    kids={}
    for p in filter(str.isdigit,os.listdir('/proc')):
        try: s=open(f'/proc/{p}/stat').read().rsplit(')',1)[1].split(); kids.setdefault(int(s[1]),[]).append(int(p))
        except OSError: pass
    out=[root]
    for q in out: out+=kids.get(q,[])
    return out
def pid(n):
    try: return int(open(f'{D}/{n}.pid').read())
    except (OSError,ValueError): return None
a=sys.argv[1]
s=pid('sandbox')
if s and os.path.exists(f'/proc/{s}') and 'sandbox' in open(f'/proc/{s}/cmdline').read():
    t=tree(s)
    for p in t:
        try: os.kill(p,{'stop':signal.SIGSTOP,'cont':signal.SIGCONT,'kill':signal.SIGKILL}[a])
        except OSError: pass
    print(a,len(t),'processes')
if a=='kill':
    for n,name in (('wm','openbox'),('xvfb','Xvfb')):
        p=pid(n)
        if p and os.path.exists(f'/proc/{p}') and name in open(f'/proc/{p}/cmdline').read():
            os.kill(p,signal.SIGTERM); print('killed',name)
        open(f'{D}/{n}.pid','w').close()
    open(f'{D}/sandbox.pid','w').close()
