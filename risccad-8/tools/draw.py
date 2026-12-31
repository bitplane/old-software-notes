#!/usr/bin/env python3
"""draw.py STEP... - helpers over a.py. Steps are a.py commands, plus:
NEW (delete everything), SAVE:name (F3 to $.D.name, then print what the reader finds in the file)."""
import sys,os,subprocess,time,a
HERE=os.path.dirname(os.path.abspath(__file__))
def run(c):
    if c=='NEW':
        for x in ('c:23,325','w:2','m:600,450','w:1','k:Control_L+a','w:2','k:Control_L+k','w:3','c:630,502','w:2'): a.do(x)
    elif c.startswith('SAVE:'):
        n=c[5:]; f=f'{a.D}/rpc4/hostfs/D/{n},020'
        a.do('s:'+n); t0=time.time()
        for go in (1,2,3):
            for x in ('c:33,729','w:5','u:hostfs::hostfs.$.d.'+n,'w:2','k:Return','w:5'): a.do(x)
            if os.path.exists(f) and os.path.getmtime(f)>t0-1: break
            print('save of',n,'failed, try',go,flush=True); a.do('s:savefail-'+n); a.do('c:630,502'); a.do('w:2')
        sys.stdout.flush()
        if os.path.exists(f): subprocess.run(['python3','-I',HERE+'/riscad.py',f])
    else: a.do(c)
a.do('m:600,500'); time.sleep(3)
for c in sys.argv[1:]: run(c)
