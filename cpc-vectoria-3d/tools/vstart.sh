#!/bin/bash
# tools/box timeout 170 bash $PWD/vstart.sh   -- CP/M Plus from cpm.dsk, then b.dsk (copy of Vectoria) into drive A, run it.
W=$HOME/work/cpc-vectoria-3d; cd $W
[ -f cap32.pid ] && kill $(cat cap32.pid) 2>/dev/null; sleep 2
bash $W/kit/cpc-start.sh try-cpc-vectoria-3d 100 cpm.dsk; sleep 3
D=100; . $W/kit/cpc-drive.sh; cpc_focus; w=$(cpc_win)
click() { xdotool mousemove --window $w $1 $2 click 1; sleep 1.5; }
line '|cpm' 22
tap F1; sleep 2; click 385 224
xdotool mousemove --window $w 360 310; for i in $(seq 14); do xdotool click 5; sleep .15; done; sleep 1
click 320 295; click 513 376; click 385 342; sleep 2; cpc_focus
tap Return; sleep 3; line 'vectoria' 30; tap space; sleep 18; tap Return; sleep 8
shot $W/start.png
