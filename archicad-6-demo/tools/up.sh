#!/bin/bash
# tools/box timeout 60 bash up.sh  : hidden display :$DPY (178) with openbox
W=${WORK:-$HOME/tmp/oc-learn-archicad-6-demo}; DPY=${DPY:-178}
mkdir -p $W/scripts $W/shots
export DISPLAY=:$DPY
setsid Xvfb :$DPY -screen 0 1024x768x16 -nolisten tcp -extension MIT-SHM >$W/scripts/xvfb.log 2>&1 &
echo $! > $W/scripts/xvfb.pid
sleep 3
setsid openbox >$W/scripts/openbox.log 2>&1 &
echo $! > $W/scripts/openbox.pid
sleep 1
cat $W/scripts/xvfb.pid $W/scripts/openbox.pid
