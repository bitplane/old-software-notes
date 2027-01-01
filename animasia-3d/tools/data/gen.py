#!/usr/bin/env python3
"""gen.py NAME... : make drawings from specs.py (fresh emulator each, up to 6 at once). Files land in out/, shots in s/NAME/shots.
gen.py -o NAME... : boot again with the disk of NAME and open the file (picture s/NAME/shots/reopen.png)."""
import sys,os,subprocess,time,shutil,concurrent.futures as cf
import os.path; R=os.path.expanduser('~/work/animasia-3d'); sys.path.insert(0,R+'/scripts')
import importlib, specs
BOX=os.path.expanduser('~/oldcad-data/tools/box')
def Y(y): return round((y-16)*2.276+38)
def conv(s):
    a=s.split()
    if a[0] in ('m','c','dc','p','r'): a[2]=str(Y(float(a[2])))
    elif a[0]=='d': a[2]=str(Y(float(a[2]))); a[4]=str(Y(float(a[4])))
    return ' '.join(a)
def sh(*a): return subprocess.run([BOX,'timeout','115','bash',R+'/scripts/a.sh',*a],capture_output=True,text=True).stdout
def session(S,chunks):
    D=f'{R}/s/{S}'; out=[]
    sh('up',S)
    try:
        for i,ch in enumerate(chunks):
            open(D+'/cfg/steps','w').write('\n'.join(conv(x.strip()) for x in ch.split(';') if x.strip())+'\n')
            o=sh('q',S,D+'/cfg/steps','105'); out.append(o)
            if 'done' not in o or 'ERR' in o: raise RuntimeError(o)
    finally: sh('dn',S)
    return out
def fresh(S):
    D=f'{R}/s/{S}'
    if os.path.exists(D): os.rename(D, f'{R}/old/{S}-{time.time_ns()}')
    os.makedirs(D+'/run'); os.makedirs(D+'/cfg')
def make(n):
    fresh(n)
    session(n,[specs.BOOT]+specs.SPECS[n].split(' || '))
    d=f'{R}/s/{n}/ex'; os.makedirs(d,exist_ok=True)
    o=subprocess.run(['python3','-I',R+'/scripts/prodos.py',f'{R}/s/{n}/run/data5.po',d],capture_output=True,text=True).stdout
    fs=[f for f in os.listdir(d) if not f.startswith('.')]
    for f in fs: shutil.copy(f'{d}/{f}',f'{R}/out/{f}')
    return f'{n}: {" ".join(f"{f}({os.path.getsize(d+chr(47)+f)})" for f in fs)}'
def reopen(n):
    session(n,[specs.BOOT, specs.OPEN.get(n,specs.OPEN_FIRST)])
    return n+' opened'
os.makedirs(R+'/out',exist_ok=True); os.makedirs(R+'/old',exist_ok=True)
a=sys.argv[1:]; f=make
if a[0]=='-o': a=a[1:]; f=reopen
with cf.ThreadPoolExecutor(int(os.environ.get("N","4"))) as ex:
    fut={ex.submit(f,n):n for n in a}
    for x in cf.as_completed(fut):
        try: print(x.result(),flush=True)
        except Exception as e: print(fut[x],'FAILED',str(e)[:300])
