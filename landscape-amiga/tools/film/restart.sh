# inside the workshop folder, run on the host: stop and start the emulator, wait for LandScape's title bar
A=$(cd "$(dirname "$0")" && pwd)   # run from the workshop folder
tools/box timeout 30 bash $A/stop.sh
tools/box timeout 90 bash $A/start.sh 295
tools/box timeout 200 python3 -c "
import sys,time; sys.path.insert(0,'$A'); import g
for i in range(180):
    time.sleep(1); a=g.grab()
    if tuple(a[5,300])==(119,119,119) or (abs(int(a[5,600][0])-119)<8 and a[200,300].sum()==0 and (a[2]==a[5,300]).mean()>.7): break
print('ready after',i)
g.x('mousemove',*g.disp(400,150)); time.sleep(1); g.x('mousemove',*g.disp(320,128))
"
echo '[320,128]' > $A/pos.json
