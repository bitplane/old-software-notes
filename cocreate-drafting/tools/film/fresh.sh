# leave ME10 and start it again, wait till its window is up
cd $(dirname $0); export DISPLAY=:329
python3 try.py bye '!Escape' '!Escape' EXIT CONFIRM
sleep 4; timeout 50 bash ../tools/start.sh >/dev/null 2>&1
python3 - <<'P'
import time; from xd import *
t=time.time()
while time.time()-t<70:
    time.sleep(1); g=grab()
    if g[700,300].min()>200 and g[600,1200].min()>200: break
time.sleep(6); settle(1); print('up after',round(time.time()-t))
P
python3 try.py up END 'CURRENT_DIRECTORY "C:\bell"' 'ARC_RESOLUTION 240' 'CURRENT_DIM_TEXTS DIM_ALL ABSOLUTE 9' '!Escape'
