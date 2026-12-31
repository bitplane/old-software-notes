# reopen.py NAME... : from the start menu with an empty object, load ob.NAME from a disk of its own, picture, check memory
import sys,time,subprocess,os,struct; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib'); import vc; from vc import *
W=vc.W
vc.start()
done=set(l.split()[0] for l in open(W+'/log/reopened.txt')) if os.path.exists(W+'/log/reopened.txt') else set()
for n in sys.argv[1:]:
    if n in done: continue
    t=time.time()
    d=fresh('r_'+n); subprocess.run(['c1541',d,'-write',f'{W}/files/ob.{n}.seq',f'ob.{n},s'],capture_output=True)
    undump('menu_empty'); load(n,d); shot(f're-{n}')
    b=open(f'{W}/files/ob.{n}.seq','rb').read(); p=0; h=[]
    for i in range(3): e=b.index(b'\r',p); h.append(int(b[p:e])); p=e+1
    pts=b[p+3*h[0]+6 : p+3*h[0]+6*(h[1]+1)]
    m=ram(W+'/log/ram.bin')
    line=f"{n} points {h[1]} in memory at {hex(m.find(pts)) if m.find(pts)>=0 else 'NOT FOUND'} {int(time.time()-t)} s"
    print(line, flush=True); open(W+'/log/reopened.txt','a').write(line+'\n')
