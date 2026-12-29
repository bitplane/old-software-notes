from lib import *
exec(open(W+'/my/08.py').read().split("make('BIGX00'")[0])
make('BIGX01',big('4.0')); make('BIGX02',big('4.0','1.5'))
def mixed():
    tool('line'); put(1000,1000,2000,1000); none(); tool('line'); put(1000,1500,2000,1500); none(); all_(); macro('AB'); none()
    tool('circle'); put(4000,1500,4500,1500); none()
make('MACR03',mixed)
# does "in Ablage" write a file?
open(W+'/mark','w').close(); time.sleep(1); all_(); do('i:E,10','w:2'); shot('ablage'); do('i:Z,1','w:1'); shot('zz'); do('k:Escape'); do('m:312,9','w:1'); shot('menuZ'); do('c:600,200','w:1')
subprocess.run('cd %s/work && find . -newer ../mark'%W,shell=True)
