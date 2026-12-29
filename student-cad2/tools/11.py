from lib import *
os.environ['PRN']=W+'/work/print.prn'
start(); new('FOTO01'); none(); shot('p0')
do('i:X,1','w:1','c:221,175','w:.3','k:Return','w:2'); shot('p1'); do('c:247,267','w:5')
last=-1
for i in range(20):
    time.sleep(5); s=os.path.getsize(W+'/work/print.prn') if os.path.exists(W+'/work/print.prn') else 0
    if s and s==last: break
    last=s
print('print',last)
del os.environ['PRN']
os.environ['MON']='rgb'
subprocess.run(['bash',W+'/my/start.sh'],stdout=subprocess.DEVNULL); shot('colour')
