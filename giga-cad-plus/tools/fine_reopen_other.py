# pictures stay on the picture screen until the arrow-left key; matrices and axis are looked for in memory; parts with pictures of each step
import sys,time,subprocess; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/lib'); import vc; from vc import *
W=vc.W; F=W+'/files'   # the files to load
vc.start()
def disk(tag, src, cbm):
    d=fresh('s_'+tag); subprocess.run(['c1541',d,'-write',f'{F}/{src}',cbm],capture_output=True); return d
for tag,src in [(n,f'pi.{n}.prg') for n in ('wire','hidden','shaded')]+[(f'hvbox{i}',f'hv.box{i}.prg') for i in (1,2,3,4)]:
    undump('menu_empty'); menu('disk',0.5); wait(1.5); key('a'); wait(1.5); key('d'); wait(1.5); text(tag,0.5); shot('n-'+tag); attach(disk(tag,src,f'pi.{tag},p')); key('Return',0.5); wait(10); shot('re-'+tag); print('pic',tag,flush=True)
for n,kind,sub,vals in (('move','tm','c',[20]),('turn','tm','c',[.866025404,.5]),('axis','va','b',[.707106781,1500])):
    undump('menu_empty'); m0=ram(W+'/log/ram.bin'); menu('disk',0.5); wait(1.5); key('a'); wait(1.5); key(sub); wait(1.5); text(n,0.5)
    if kind=='tm': key('Return',0.5); wait(1.5); text('1',0.5)
    shot(f'n-{kind}.{n}'); attach(disk(n,f'{kind}.{n}.seq',f'{kind}.{n},s')); key('Return',0.5); wait(6); shot(f're-{kind}.{n}'); m=ram(W+'/log/ram.bin')
    print(kind,n,[(v, m0.count(fl(v)[:4]), m.count(fl(v)[:4])) for v in vals],flush=True)
for n in ('blatt','rolle'):
    undump('empty'); menu('edisk',0.5); wait(3); key('a'); wait(2); key('a'); wait(2); shot(f'm1-{n}'); text(n,0.5); key('Return',0.5); wait(2); shot(f'm2-{n}'); attach(disk('ma'+n,f'ma.{n}.seq',f'ma.{n},s')); key('Return',0.5); wait(10); shot(f'm3-{n}'); end(); wait(5); shot(f'm4-{n}'); end(); wait(5); shot(f'm5-{n}'); print('ma',n,flush=True)
