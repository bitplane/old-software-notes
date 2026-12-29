#!/bin/bash
# inside box: hidden display and sandbox command server
W=${W:-$HOME/work/tigercad}; S=${SHOP:?set SHOP to the workshop folder}/tools/sandbox
setsid Xvfb :259 -screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM >$W/xvfb.log 2>&1 & echo $! > $W/xvfb.pid; sleep 1
setsid $S --display 259 $W -- bash $W/tools/server.sh > $W/server.log 2>&1 &
echo $! > $W/sandbox.pid; sleep 1; echo up $(cat $W/xvfb.pid) $(cat $W/sandbox.pid)
