#!/bin/bash
# run inside tools/box:  tools/box bash .../start.sh   (Xvfb :299 + DOSBox-X in the sandbox, no network)
W=$FILM_WORK
SHOP=$WORKSHOP
if ! DISPLAY=:299 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :299 -screen 0 1024x768x24 -nolisten tcp >/dev/null 2>&1 & echo "Xvfb $!" >> $W/pids; sleep 1.5
fi
sed "s#@HD@#$W/hd#; s#@CAP@#$W/cap#" $W/dosbox.conf > $W/dosbox.run.conf
cd $W
setsid timeout 3000 $SHOP/tools/sandbox --display 299 $W -- dosbox-x -conf $W/dosbox.run.conf -fastlaunch -nomenu > $W/dosbox.log 2>&1 &
echo "sandbox $!" >> $W/pids
sleep 6
